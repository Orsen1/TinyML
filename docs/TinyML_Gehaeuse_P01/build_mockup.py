import bpy
import bmesh
import math
import os
import json
import struct
from mathutils import Vector
ROOT = os.path.dirname(os.path.abspath(__file__))
P = {'length': 112.0, 'width': 86.0, 'wall': 2.4, 'floor': 2.4, 'base_height': 26.0, 'lid': 2.4, 'esp_pcb': [28.5, 52.0, 1.6], 'battery': [54.0, 29.0, 11.0], 'imu_pcb': [22.0, 17.0, 1.6], 'tp_pcb': [17.0, 26.0, 1.6], 'strap_slot': [22.0, 3.4], 'switch_hole': 6.5}
M = {}
PARTS = {}
ELECTRONICS = []

def set_enum(owner, prop, value):
    choices = [v.identifier for v in owner.bl_rna.properties[prop].enum_items]
    if value not in choices:
        try:
            setattr(owner, prop, value)
            return
        except TypeError as error:
            raise ValueError((prop, value, choices, str(error)))
    setattr(owner, prop, value)

def material(name, rgb, metallic=0.0, roughness=0.45):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    shader = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'))
    shader.inputs['Base Color'].default_value = (*rgb, 1)
    shader.inputs['Metallic'].default_value = metallic
    shader.inputs['Roughness'].default_value = roughness
    M[name] = mat
    return mat

def move_to(obj, collection):
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    collection.objects.link(obj)

def finish(obj, name, collection, mat=None):
    obj.name = name
    move_to(obj, collection)
    if mat:
        obj.data.materials.append(M[mat])
    return obj

def cube(name, size, pos, coll, mat=None, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    obj = finish(bpy.context.object, name, coll, mat)
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = obj.modifiers.new('Edge radius', 'BEVEL')
        mod.width = bevel
        mod.segments = 3
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return obj

def cyl(name, radius, depth, pos, coll, mat=None, vertices=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=pos)
    return finish(bpy.context.object, name, coll, mat)

def boolean(obj, tool, operation):
    bpy.context.view_layer.objects.active = obj
    mod = obj.modifiers.new(operation, 'BOOLEAN')
    set_enum(mod, 'operation', operation)
    set_enum(mod, 'solver', 'EXACT')
    mod.object = tool
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(tool, do_unlink=True)

def union(obj, other):
    boolean(obj, other, 'UNION')

def hole(obj, radius, depth, pos, coll, vertices=64):
    boolean(obj, cyl('Tool', radius, depth, pos, coll, vertices=vertices), 'DIFFERENCE')

def text_obj(name, text, pos, size, coll, mat='Ink', rotation=None, align=None):
    data = bpy.data.curves.new(name, 'FONT')
    data.body = text
    data.size = size
    data.extrude = 0.005
    if align:
        set_enum(data, 'align_x', align)
    obj = bpy.data.objects.new(name, data)
    coll.objects.link(obj)
    obj.location = pos
    if rotation:
        obj.rotation_euler = rotation
    data.materials.append(M[mat])
    return obj

def wire(name, points, coll, mat, radius=0.65):
    data = bpy.data.curves.new(name, 'CURVE')
    set_enum(data, 'dimensions', '3D')
    data.bevel_depth = radius
    data.bevel_resolution = 3
    spline = data.splines.new('POLY')
    spline.points.add(len(points) - 1)
    for p, co in zip(spline.points, points):
        p.co = (*co, 1)
    obj = bpy.data.objects.new(name, data)
    coll.objects.link(obj)
    data.materials.append(M[mat])
    return obj

def ring_mesh(name, x, yz, width, thickness, coll, mat):
    verts = []
    for i, (y, z) in enumerate(yz):
        before = Vector(yz[(i - 1) % len(yz)])
        after = Vector(yz[(i + 1) % len(yz)])
        tangent = (after - before).normalized()
        normal = Vector((-tangent.y, tangent.x)) * thickness / 2
        for side in (-1, 1):
            for offset in (-1, 1):
                verts.append((x + side * width / 2, y + offset * normal.x, z + offset * normal.y))
    faces = []
    for i in range(len(yz)):
        j = (i + 1) % len(yz)
        for a, b in ((0, 1), (1, 3), (3, 2), (2, 0)):
            faces.append((4 * i + a, 4 * j + a, 4 * j + b, 4 * i + b))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    coll.objects.link(obj)
    obj.data.materials.append(M[mat])
    return obj

def new_scene(name):
    scene = bpy.data.scenes.get(name)
    if scene is None or len(scene.objects):
        scene = bpy.data.scenes.new(name)
    bpy.context.window.scene = scene
    set_enum(scene.unit_settings, 'system', 'METRIC')
    scene.unit_settings.scale_length = 0.001
    set_enum(scene.unit_settings, 'length_unit', 'MILLIMETERS')
    return scene

def collection(name, scene):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

def setup():
    global SCENE, CASE, BOARDS, WIRES, HARDWARE, LABELS, PRINTS
    SCENE = new_scene('01 | Baugruppe - Deckel offen')
    CASE = collection('01 | DRUCK - Gehaeuse und vier Klemmen', SCENE)
    BOARDS = collection('02 | Elektronik - Nennabmessungen', SCENE)
    WIRES = collection('03 | Verdrahtung - Leitungswege', SCENE)
    HARDWARE = collection('04 | Befestigung, Isolation und Gurte', SCENE)
    LABELS = collection('05 | Beschriftungen und Masse', SCENE)
    material('Case', (0.025, 0.31, 0.36))
    material('Lid', (0.035, 0.09, 0.15))
    material('BluePCB', (0.015, 0.17, 0.45))
    material('GreenPCB', (0.02, 0.3, 0.16))
    material('BlackPCB', (0.025, 0.035, 0.045))
    material('Metal', (0.56, 0.64, 0.68), 0.82, 0.26)
    material('Gold', (0.8, 0.53, 0.11), 0.75, 0.3)
    material('Battery', (0.88, 0.38, 0.055), 0.2)
    material('Ink', (0.8, 0.9, 0.94))
    material('DarkInk', (0.05, 0.12, 0.18))
    material('Black', (0.012, 0.015, 0.021))
    material('Red', (0.8, 0.035, 0.03))
    material('Orange', (0.95, 0.3, 0.035))
    material('Yellow', (0.98, 0.76, 0.055))
    material('Cyan', (0.02, 0.7, 0.85))
    material('Violet', (0.5, 0.16, 0.8))
    material('Foam', (0.055, 0.065, 0.07))
    material('White', (0.82, 0.85, 0.84))
    material('Kapton', (0.65, 0.34, 0.035), 0, 0.38)
    material('Floor', (0.045, 0.065, 0.09))
    SCENE['revision'] = 'P0.1 - Passungsprototyp; reale Hardware nicht vermessen'
    SCENE['units'] = '1 Blender-Einheit = 1 mm; STL-Koordinaten numerisch in mm'
    SCENE['parameters'] = json.dumps(P)
    print('Separate Szene erstellt; vorhandene Blender-Szene erhalten')

def make_case():
    base = cube('PRINT_01_Base_112x108x26_mm', (112, 86, 26), (0, 0, 13), CASE, 'Case', 2)
    cavity = cube('Cavity', (107.2, 81.2, 30), (0, 0, 17.4), CASE, bevel=1)
    boolean(base, cavity, 'DIFFERENCE')
    for x in (-32, 32):
        for y in (-48, 48):
            union(base, cube('Strap ear', (28, 12, 4.5), (x, y, 2.25), CASE, 'Case', 1.5))
            boolean(base, cube('22 x 3.4 strap slot', (22, 3.4, 9), (x, 49 if y > 0 else -49, 2.5), CASE, bevel=0.65), 'DIFFERENCE')
    for x in (-50.5, 50.5):
        for y in (-36.5, 36.5):
            union(base, cyl('M3 boss', 4.3, 24, (x, y, 14.0), CASE, 'Case'))
            hole(base, 5.85 / math.sqrt(3), 14, (x, y, 20), CASE, vertices=6)
            hole(base, 1.7, 10, (x, y, 12), CASE)
    for x in (-31, 1):
        width = 15 if x == -31 else 14
        z = 10.6 if x == -31 else 10.8
        boolean(base, cube('USB plug clearance', (width, 10, 9), (x, -43, z), CASE, bevel=0.8), 'DIFFERENCE')
    for x, y in ((-49.1, -22), (-12.9, -22), (9, 31), (41, 31)):
        union(base, cyl('Clamp post', 3.8, 6, (x, y, 5), CASE, 'Case'))
        hole(base, 5.3 / math.sqrt(3), 4.6, (x, y, 6.3), CASE, vertices=6)
        hole(base, 1.45, 5, (x, y, 4.2), CASE)
    for x, y, sx, sy in ((-46.975, -22, 4.25, 10), (-15.025, -22, 4.25, 10), (14.5, 31, 3, 12), (35.5, 31, 3, 12)):
        union(base, cube('PCB edge support', (sx, sy, 6), (x, y, 5), CASE, 'Case'))
    for x in (-6.6, 8.6):
        union(base, cube('Charger edge cradle', (1.7, 24, 5.8), (x, -27.4, 5.1), CASE, 'Case'))
    for x in (14.4, 25.6):
        union(base, cube('Regulator edge cradle', (0.8, 12, 6.0), (x, -28, 5.2), CASE, 'Case'))
    for x, y, sx in ((1, -24, 21), (20, -24.6, 16)):
        boolean(base, cube('Cradle tie channel', (sx, 1.8, 1.2), (x, y, 5.2), CASE), 'DIFFERENCE')
    for y in (-11.8, 19.8):
        union(base, cube('Battery bay edge', (55.8, 1.4, 4.1), (25, y, 4.25), CASE, 'Case', 0.3))
    for x in (-3.6, 53.3):
        union(base, cube('Battery bay end', (1.2, 31.6, 4.1), (x, 4, 4.25), CASE, 'Case', 0.3))
    for x, y in ((-8, -7), (5, -19), (26, -18), (44, -18), (4, 22)):
        foot = cube('Tie anchor', (5, 5, 3), (x, y, 3.6), CASE, 'Case', 0.5)
        boolean(foot, cube('Tie tunnel', (6, 2.2, 1.2), (x, y, 4.0), CASE), 'DIFFERENCE')
        union(base, foot)
    for x, y in ((-49.1, -22), (-12.9, -22), (9, 31), (41, 31)):
        hole(base, 5.3 / math.sqrt(3), 4.6, (x, y, 6.3), CASE, vertices=6)
        hole(base, 1.45, 5, (x, y, 4.2), CASE)
    PARTS['Base'] = base
    lid = cube('PRINT_02_Lid_112x86x2p4_mm', (112, 86, 2.4), (0, 0, 27.2), CASE, 'Lid', 0.7)
    for x in (-50.5, 50.5):
        for y in (-36.5, 36.5):
            hole(lid, 1.7, 6, (x, y, 27.2), CASE)
    hole(lid, 3.25, 6, (37, -28, 27.2), CASE)
    for y in (-30, -25, -20):
        boolean(lid, cube('Charger ventilation', (15, 1.8, 6), (0, y, 27.2), CASE, bevel=0.6), 'DIFFERENCE')
    PARTS['Lid'] = lid
    lid.hide_render = True
    lid.hide_set(True)
    for i, (x, y, direction) in enumerate(((-49.1, -22, 1), (-12.9, -22, -1), (9, 31, 1), (41, 31, -1))):
        foot = cyl('PRINT_03_EdgeClamp_%d' % (i + 1), 3.2, 3.85, (x, y, 9.925), CASE, 'Lid')
        tongue = cube('Clamp tongue', (6.8, 5.5, 2), (x + direction * 2.6, y, 10.85), CASE, 'Lid', 0.25)
        union(foot, tongue)
        hole(foot, 1.45, 7, (x, y, 10), CASE)
        if i == 0:
            PARTS['EdgeClamp'] = foot
    coupon = cube('PRINT_04_FitCoupon_42x28x4_mm', (42, 28, 4), (0, 0, 2), CASE, 'Case', 0.5)
    hole(coupon, 3.25, 6, (-13, 5, 2), CASE)
    hole(coupon, 1.7, 6, (-3, 5, 2), CASE)
    hole(coupon, 5.85 / math.sqrt(3), 3, (10, 5, 3), CASE, vertices=6)
    boolean(coupon, cube('Coupon strap slot', (22, 3.4, 8), (0, -7, 2), CASE, bevel=0.65), 'DIFFERENCE')
    coupon.location.x += 150
    coupon.hide_render = True
    coupon.hide_set(True)
    PARTS['FitCoupon'] = coupon
    print('Unterteil, Deckel, vier Randklemmen und Passungsprobe erstellt')

def pcb(name, size, pos, mat):
    obj = cube(name, size, pos, BOARDS, mat, 0.35)
    obj['dimensions_status'] = 'Nennabmessungen; gelieferte Version mit Messschieber pruefen'
    ELECTRONICS.append(obj)
    return obj

def socket(name, size, pos):
    outer = cube(name, size, pos, BOARDS, 'Metal', 0.3)
    inner = cube(name + ' dark port', (size[0] - 1, size[1] + 0.2, size[2] - 1), (pos[0], pos[1] - 0.2, pos[2]), BOARDS, 'Black', 0.2)
    return outer

def make_electronics():
    esp = pcb('B01_ESP32_30pin_PCB_52x28p5_nominal', (28.5, 52, 1.6), (-31, -14.4, 8.8), 'BlackPCB')
    esp['supplier'] = 'RBS12259; 30-polig; keine mechanische Zeichnung verfuegbar'
    for x in (-43.7, -18.3):
        cube('15 pin header insulator', (2.1, 38.1, 2.5), (x, -18.5, 6.5), BOARDS, 'Black')
        for n in range(15):
            cube('ESP pin_%s_%02d' % (x, n), (0.65, 0.65, 4.4), (x, -36.28 + n * 2.54, 5.1), BOARDS, 'Gold')
    cube('ESP-WROOM metal shield', (18, 18, 3), (-31, -4.5, 11.1), BOARDS, 'Metal', 0.5)
    cube('PCB antenna area', (18, 6, 0.15), (-31, 8.2, 9.68), BOARDS, 'Black')
    for i in range(5):
        cube('Antenna trace', (0.5, 4, 0.09), (-38 + 3 * i, 8.2, 9.8), BOARDS, 'Gold')
        if i < 4:
            cube('Antenna trace link', (3, 0.5, 0.09), (-36.5 + 3 * i, 9.95 if i % 2 else 6.45, 9.8), BOARDS, 'Gold')
    socket('ESP micro USB connector', (8, 5.5, 3), (-31, -40.5, 11.1))
    for x in (-39, -23):
        cube('BOOT' if x > -31 else 'EN', (4, 4, 2), (x, -34, 10.6), BOARDS, 'Metal', 0.2)
        cube('Button cap', (2.5, 2.5, 0.8), (x, -34, 12), BOARDS, 'Black')
    text_obj('ESP shield text', 'ESP32\nWROOM-32', (-37, -7, 12.65), 2.15, BOARDS, 'DarkInk')
    cube('3V3 LDO', (5, 6, 1.8), (-31, -26, 10.5), BOARDS, 'Black', 0.3)
    imu = pcb('B02_GY521_PCB_22x17_nominal', (22, 17, 1.6), (25, 31, 8.8), 'BluePCB')
    cube('MPU6050 sensor', (4, 4, 0.9), (25, 31, 10.05), BOARDS, 'Black', 0.15)
    for n in range(8):
        cyl('IMU solder pad', 0.85, 0.05, (16.1 + 2.54 * n, 24.6, 9.64), BOARDS, 'Gold', 32)
    text_obj('IMU board text', 'GY-521', (19, 34.2, 9.7), 1.55, BOARDS)
    text_obj('IMU axis mark', '+X >', (21, 29, 10.55), 1.5, BOARDS, 'Ink')
    tp = pcb('B03_TP4056_USB_C_PCB_26x17', (17, 26, 1.6), (1, -27.4, 8.8), 'BluePCB')
    tp['supplier_dimensions'] = 'makeroo: 26 x 17 mm; Hoehe und Buchsenlage vorlaeufig'
    socket('TP4056 USB-C connector', (9, 6.5, 3.3), (1, -40.4, 11.25))
    cube('TP4056 charger IC', (5, 6, 1.5), (1, -29, 10.35), BOARDS, 'Black', 0.2)
    cube('DW01 protection', (2.8, 3, 1), (-3, -19, 10.1), BOARDS, 'Black')
    cube('FS8205 protection FET', (4.2, 3, 1.2), (3, -18, 10.2), BOARDS, 'Black')
    for x in (-5, 7):
        for y in (-17, -21):
            cyl('Charger terminal', 0.75, 0.1, (x, y, 9.7), BOARDS, 'Gold', 24)
    text_obj('Charger text', 'TP4056', (-5, -25, 9.7), 1.5, BOARDS)
    for x in (-3, 4):
        cube('Charging LED', (1.8, 1.2, 0.6), (x, -34, 9.9), BOARDS, 'Red' if x < 0 else 'GreenPCB')
    reg = pcb('B04_Pololu_S13V10F5_12p1x8p9', (12.1, 8.9, 1.02), (20, -28, 8.8), 'GreenPCB')
    reg['dimensions_status'] = 'Herstellerzeichnung: gesamt 12,1 x 8,9 x 4,2 mm; im Grundriss gedreht'
    cube('Pololu inductor', (5.1, 5.1, 1.8), (21, -28, 10.21), BOARDS, 'Black', 0.3)
    cube('Pololu bottom components', (7, 5, 1.4), (21, -28, 7.59), BOARDS, 'Black', 0.2)
    for i in range(3):
        cyl('Regulator VIN GND VOUT pad', 0.75, 0.06, (15.8, -30.54 + 2.54 * i, 9.35), BOARDS, 'Gold', 24)
    battery = pcb('B05_LiPo_FliteZone_C9226_54x29x11', (54, 29, 11), (25, 4, 9.2), 'Battery')
    battery['dimensions_status'] = 'Pichler C9226: 54 x 29 x 11 mm; Kabel und BEC-Stecker ausserhalb des Huellmasses'
    cube('Battery foil inner', (51, 26, 10.9), (25, 4, 9.2), BOARDS, 'Metal', 1)
    cube('Battery label', (47, 24, 0.08), (25, 4, 14.71), BOARDS, 'Battery', 0.5)
    text_obj('Battery label text', 'FLITEZONE\n1S 3.7 V / 1000 mAh', (4, -2, 14.8), 2.4, BOARDS, 'DarkInk')
    cube('Battery soft bed', (52, 27, 1.2), (25, 4, 3.0), HARDWARE, 'Foam', 0.6)
    yz = [(-11.2, 3.7), (-11.2, 15.1), (19.2, 15.1), (19.2, 3.7)]
    ring_mesh('B06_Loose_Kapton_battery_retention', 25, yz, 8, 0.12, HARDWARE, 'Kapton')
    for y in (25, 31):
        cube('B07_BEC_RCY_mating_pair', (6, 7, 4), (5, y, 11), BOARDS, 'Red', 0.6)
    for x in (3.5, 6.5):
        cube('BEC contact', (0.8, 8, 0.8), (x, 28, 11), BOARDS, 'Gold')
    sw = cube('B08_DPDT_100DP1T1B1M1QEH_body', (12.7, 11.43, 8.89), (37, -28, 18.055), BOARDS, 'Black', 0.4)
    ELECTRONICS.append(sw)
    sw['source'] = 'E-Switch-Herstellerzeichnung ST121005; Koerper und Kontaktanordnung vereinfacht dargestellt'
    cyl('DPDT threaded bushing diameter 6p35', 3.175, 8.89, (37, -28, 26.945), BOARDS, 'Metal')
    for z in (25.15, 29.25):
        cyl('DPDT mounting nut', 4.2, 1.7, (37, -28, z), HARDWARE, 'Metal', 6)
    lever = cyl('DPDT toggle lever', 1.19, 10.41, (37, -28, 36.3), BOARDS, 'Metal', 32)
    lever.rotation_euler.x = math.radians(20)
    for row, x in enumerate((34.585, 39.415)):
        for j, y in enumerate((-32.7, -28, -23.3)):
            cube('SW_terminal_%d' % (1 + j + 3 * row), (2.03, 0.55, 3.96), (x, y, 11.63), BOARDS, 'Gold')
    cap = cyl('B09_220uF_10V_reservoir', 2.5, 11, (-31, -31.5, 18.5), BOARDS, 'Black', 48)
    ELECTRONICS.append(cap)
    cyl('Capacitor top', 2.2, 0.15, (-31, -31.5, 24.1), BOARDS, 'Metal', 48)
    fuse = cube('B10_RUEF110_PTC_7p4x3x14p2_envelope', (7.4, 3, 14.2), (5, 38, 10), BOARDS, 'Yellow', 0.8)
    ELECTRONICS.append(fuse)
    fuse['role'] = 'Zusaetzlicher PTC, Haltestrom 1,1 A, zwischen BEC-Plus und Ladeplatine B+; Temperaturabhaengigkeit und Stromimpulse pruefen'
    text_obj('Battery compartment note', '54 x 29 x 11', (5, 11, 14.85), 2.2, BOARDS, 'DarkInk')
    print('Elektronik und Schalterbefestigung erstellt')

def nut(name, x, y, z, af, thickness, hole_radius):
    n = cyl(name, af / math.sqrt(3), thickness, (x, y, z), HARDWARE, 'Metal', 6)
    hole(n, hole_radius, thickness + 2, (x, y, z), HARDWARE)
    return n

def make_hardware():
    for x in (-50.5, 50.5):
        for y in (-36.5, 36.5):
            nut('M3 nut - seat z13', x, y, 14.2, 5.5, 2.4, 1.5)
            screw = cyl('M3x16 lid screw', 1.5, 16, (x, y, 20.4), HARDWARE, 'Metal', 32)
            head = cyl('M3 button head', 2.8, 1.7, (x, y, 29.25), HARDWARE, 'Metal', 32)
            screw.hide_render = True
            head.hide_render = True
            screw.hide_set(True)
            head.hide_set(True)
    for x, y in ((-49.1, -22), (-12.9, -22), (9, 31), (41, 31)):
        nut('M2p5 clamp nut', x, y, 5, 5, 2, 1.25)
        cyl('M2p5x8 clamp screw', 1.25, 8, (x, y, 7.85), HARDWARE, 'Metal', 32)
        head = cyl('M2p5 screw head', 2.2, 1.5, (x, y, 12.6), HARDWARE, 'Metal', 32)
        hole(head, 0.8, 1, (x, y, 13.3), HARDWARE, 6)
    pad = cube('B11_2mm_neoprene_skin_pad', (104, 77, 2), (0, 0, -1), HARDWARE, 'Foam', 1)
    path = [(-49, 3), (-48, -4), (-34, -5), (0, -5), (34, -5), (48, -4), (49, 3), (54, -12), (43, -44), (0, -58), (-43, -44), (-54, -12)]
    for x in (-32, 32):
        ring_mesh('B12_20mm_hook_loop_forearm_strap', x, path, 20, 1.2, HARDWARE, 'Black')
    for x, y in ((1, -19), (20, -28)):
        cube('Polyimide insulation pad', (10, 4, 0.1), (x, y, 6), HARDWARE, 'Kapton', 0.1)
    for x, y in ((5, -19), (26, -18), (44, -18), (4, 22)):
        wire('B13_2mm_cable_tie', [(x - 2, y, 4), (x - 2, y, 7), (x + 2, y, 7), (x + 2, y, 4)], HARDWARE, 'Black', 0.55)
    for x, y, half in ((1, -24, 10), (20, -24.6, 7.7)):
        wire('B14_Power_board_retaining_tie', [(x - half, y, 5.2), (x - half, y, 11.8), (x + half, y, 11.8), (x + half, y, 5.2), (x - half, y, 5.2)], HARDWARE, 'Black', 0.55)
    print('M3/M2,5-Befestigung, Gurte und Isolation erstellt')

def make_wiring():
    paths = [('W01_Battery_positive_BEC', [(-2, 7, 10), (-1, 19, 17), (3.5, 24, 12)], 'Red'), ('W02_Battery_negative_BEC', [(-2, 10, 9), (-1, 19, 18), (6.5, 24, 12)], 'Black'), ('W03_BEC_positive_to_PTC', [(3.5, 34, 12), (3, 38, 12)], 'Red'), ('W04_BEC_negative_to_Bminus', [(6.5, 34, 12), (-4.5, 37, 18), (-4.5, -10, 19), (7, -17, 10)], 'Black'), ('W05_OUTplus_to_SW2', [(-5, -21, 10), (-4, -13, 18), (30, -13, 18), (34.585, -28, 13)], 'Red'), ('W06_PTC_to_Bplus', [(7, 38, 12), (-5.5, 36, 17), (-5.5, -10, 18), (-5, -17, 10)], 'Red'), ('W07_SW3_to_regVIN', [(34.585, -23.3, 13), (30, -22, 13), (15.8, -30.54, 10)], 'Orange'), ('W08_OUTminus_to_regGND', [(7, -21, 10), (10, -24, 13), (15.8, -28, 10)], 'Black'), ('W09_RegVOUT_to_SW6', [(15.8, -25.46, 10), (20, -21, 15), (39.415, -23.3, 13)], 'Orange'), ('W10_SW5_to_ESP_VIN', [(39.415, -28, 13), (43, -38, 16), (-43.7, -38, 16), (-43.7, -36.28, 6)], 'Red'), ('W11_GND_to_ESP', [(15.8, -28, 10), (12, -35, 14), (-13, -35, 14), (-18.3, -33.74, 6)], 'Black'), ('W12_ESP_3V3_to_IMU_VCC', [(-18.3, -36.28, 6), (-16, -30, 16), (-5.5, -12, 18), (-5.5, 28, 18), (16.1, 24.6, 10)], 'Violet'), ('W13_IMU_GND', [(-18.3, -33.74, 6), (-15, -29, 17), (-4.5, -12, 19), (-4.5, 28, 19), (18.64, 24.6, 10)], 'Black'), ('W14_GPIO22_to_IMU_SCL', [(-18.3, -3.26, 6), (-18.3, -13, 15), (-3.5, -13, 15), (-3.5, 28, 15), (21.18, 24.6, 10)], 'Yellow'), ('W15_GPIO21_to_IMU_SDA', [(-18.3, -10.88, 6), (-18.3, -14, 16), (-2.5, -14, 16), (-2.5, 28, 16), (23.72, 24.6, 10)], 'Cyan'), ('W16_reservoir_positive', [(-43.7, -36.28, 6), (-40, -31.5, 15), (-32, -31.5, 13)], 'Red'), ('W17_reservoir_negative', [(-18.3, -33.74, 6), (-24, -31.5, 15), (-30, -31.5, 13)], 'Black'), ('W18_AD0_to_GND', [(31.34, 24.6, 10), (31, 21, 12), (18.64, 24.6, 10)], 'Black')]
    for name, points, color in paths:
        obj = wire(name, points, WIRES, color, 0.6 if name < 'W12' else 0.38)
        obj['routing'] = 'Leitungswege beispielhaft; nach beschrifteter Netzliste verbinden, nicht nach unbestaetigten Pinpositionen von Platinenvarianten'
    for name, points, color in paths[4:11]:
        p = points[-1]
        cyl('Heatshrink at ' + name, 0.95, 3, (p[0], p[1], p[2] + 1.5), WIRES, 'Black', 16)
    print('18 beschriftete Leitungswege erstellt; physische ESP-Pinpositionen unbestaetigt')

def add_labels():
    labels = [('01', 'ESP32 / 30-polig', (-87, -20, 3), (-45, -10, 12)), ('02', 'MPU6050 / starr befestigt', (4, 57, 3), (25, 36, 11)), ('03', 'USB-C / Laden bei AUS', (-16, -63, 3), (1, -43, 11)), ('04', 'FESTE 5 V', (16, -57, 3), (20, -28, 12)), ('05', 'LiPo 1S / separates Fach', (62, 2, 3), (46, 5, 15)), ('06', 'DPDT / zweipolige Trennung', (53, -44, 3), (38, -28, 31))]
    for number, label, pos, end in labels:
        text_obj('Callout ' + number, number + '  ' + label, pos, 2.4, LABELS)
        wire('Leader ' + number, [(pos[0], pos[1] - 1, 2.8), (end[0], end[1], end[2])], LABELS, 'Ink', 0.16)
    text_obj('Title', 'TINYML  /  BEWEGUNGSSTEUERUNG', (-86, 78, 2), 5, LABELS)
    text_obj('Subtitle', 'P0.1   /   UNTERARM-PROTOTYP   /   ALLE MASSE IN mm', (-86, 70, 2), 2.3, LABELS)
    text_obj('Prototype label', 'PASSUNGSPROTOTYP - PLATINEN VOR DEM DRUCK MESSEN', (-86, -80, 2), 2.6, LABELS)
    for a, b, label, pos in [((-56, -69, 0), (56, -69, 0), '112 mm', (-7, -73, 0)), ((-65, -43, 0), (-65, 43, 0), '86 mm', (-81, 42, 0))]:
        wire('Dimension ' + label, [a, b], LABELS, 'Cyan', 0.2)
        for p in (a, b):
            wire('Dimension tick', [(p[0] - 1, p[1] - 1, 0), (p[0] + 1, p[1] + 1, 0)], LABELS, 'Cyan', 0.2)
        text_obj('Dimension text ' + label, label, pos, 3, LABELS, 'Cyan')
    text_obj('Axes', '+X  -> Ellbogen\n+Y  -> linker Rand\n+Z  -> nach aussen', (62, 25, 2), 2.3, LABELS)
    print('Baugruppenbeschriftungen und Masse erstellt')

def render_setup(scene, target=(0, 0, 8), ortho=245):
    bpy.context.window.scene = scene
    stage = collection('90 | Darstellung', scene)
    camdata = bpy.data.cameras.new(scene.name + ' Camera')
    cam = bpy.data.objects.new('Camera - ' + scene.name, camdata)
    stage.objects.link(cam)
    cam.location = (170, -225, 235)
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    set_enum(camdata, 'type', 'ORTHO')
    camdata.ortho_scale = ortho
    camdata.clip_start = 0.1
    camdata.clip_end = 3000
    scene.camera = cam
    for location, power, size in [((0, -100, 240), 1400000, 200), ((-180, 60, 160), 1000000, 160), ((160, 150, 120), 1600000, 160)]:
        data = bpy.data.lights.new('Studio area', 'AREA')
        data.energy = power
        data.shape = next((i.identifier for i in data.bl_rna.properties['shape'].enum_items if i.identifier == 'DISK'))
        data.size = size
        obj = bpy.data.objects.new('Studio area', data)
        stage.objects.link(obj)
        obj.location = location
        obj.rotation_euler = (Vector((0, 0, 0)) - obj.location).to_track_quat('-Z', 'Y').to_euler()
    scene.world = bpy.data.worlds.new(scene.name + ' World')
    scene.world.use_nodes = True
    node = next((n for n in scene.world.node_tree.nodes if n.type == 'BACKGROUND'))
    node.inputs['Color'].default_value = (0.09, 0.12, 0.17, 1)
    node.inputs['Strength'].default_value = 0.6
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1400
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = next((i.identifier for i in scene.render.image_settings.bl_rna.properties['file_format'].enum_items if i.identifier == 'PNG'))
    set_enum(scene.view_settings, 'view_transform', 'AgX')
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                space = area.spaces.active
                space.clip_start = 0.1
                space.clip_end = 3000
                set_enum(space.shading, 'type', 'MATERIAL')
                space.region_3d.view_distance = 210
                space.region_3d.view_location = target
                space.region_3d.view_rotation = cam.rotation_euler.to_quaternion()
    return cam

def export_stl(obj, path):
    deps = bpy.context.evaluated_depsgraph_get()
    evaluated = obj.evaluated_get(deps)
    mesh = evaluated.to_mesh()
    mesh.calc_loop_triangles()
    points = [obj.matrix_world @ v.co for v in mesh.vertices]
    if obj.name.startswith('PRINT_03'):
        points = [Vector((v.x, -v.y, -v.z)) for v in points]
    minv = Vector((min((v.x for v in points)), min((v.y for v in points)), min((v.z for v in points))))
    with open(path, 'wb') as f:
        f.write(b'TinyML P0.1 | millimetres | fit prototype'.ljust(80, b' '))
        f.write(struct.pack('<I', len(mesh.loop_triangles)))
        for triangle in mesh.loop_triangles:
            vs = [points[i] - minv for i in triangle.vertices]
            normal = (vs[1] - vs[0]).cross(vs[2] - vs[0]).normalized()
            f.write(struct.pack('<12fH', *normal, *vs[0], *vs[1], *vs[2], 0))
    evaluated.to_mesh_clear()

def verify_export():
    results = {}
    for name, obj in PARTS.items():
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.0001)
        bmesh.ops.dissolve_degenerate(bm, edges=list(bm.edges), dist=0.0001)
        bmesh.ops.triangulate(bm, faces=list(bm.faces))
        bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.0001)
        bmesh.ops.dissolve_degenerate(bm, edges=list(bm.edges), dist=0.0001)
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        bm.to_mesh(obj.data)
        edges = sum((not e.is_manifold for e in bm.edges))
        volume = bm.calc_volume(signed=True)
        pending = set(bm.verts)
        islands = 0
        while pending:
            islands += 1
            stack = [pending.pop()]
            while stack:
                v = stack.pop()
                for e in v.link_edges:
                    other = e.other_vert(v)
                    if other in pending:
                        pending.remove(other)
                        stack.append(other)
        bm.free()
        results[name] = {'non_manifold_edges': edges, 'connected_solids': islands, 'volume_mm3': round(volume, 2), 'dimensions_mm': [round(x, 3) for x in obj.dimensions]}
        if edges or islands != 1 or volume <= 0:
            raise ValueError((name, results[name]))
        export_stl(obj, os.path.join(ROOT, 'STL', name + '.stl'))
    with open(os.path.join(ROOT, 'geometry_checks.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    with open(os.path.join(ROOT, 'parameters.json'), 'w') as f:
        json.dump(P, f, indent=2)
    print(json.dumps(results))

def save():
    bpy.context.window.scene = SCENE
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, 'TinyML_Forearm_P0_1.blend'))
    print('Gespeichert: ' + os.path.join(ROOT, 'TinyML_Forearm_P0_1.blend'))
if __name__ == '__main__':
    bpy.app.driver_namespace['tinyml_builder'] = globals()
    setup()
    make_case()
    make_electronics()
    make_hardware()
    make_wiring()
    add_labels()
    render_setup(SCENE)
    verify_export()
    save()

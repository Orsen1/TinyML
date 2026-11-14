import bpy
import ast
import os
import json
import math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
ns = bpy.app.driver_namespace['tinyml_builder']
for old in list(bpy.data.scenes):
    if old.name.startswith(('02 |', '03 |', '04 |', '05 |')):
        for obj in list(old.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.scenes.remove(old)
p = ns['__file__']
tree = ast.parse(open(p, encoding='utf-8').read())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ['make_case', 'make_hardware', 'make_wiring', 'render_setup']], type_ignores=[]), p, 'exec'), ns)
for obj in list(ns['CASE'].objects):
    bpy.data.objects.remove(obj, do_unlink=True)
ns['make_case']()
for x, y, half in ((1, -24, 10), (20, -24.6, 7.7)):
    ns['wire']('B14_Power_board_retaining_tie', [(x - half, y, 5.2), (x - half, y, 11.8), (x + half, y, 11.8), (x + half, y, 5.2), (x - half, y, 5.2)], ns['HARDWARE'], 'Black', 0.55)
for obj in ns['BOARDS'].objects:
    if obj.name.startswith('B01_'):
        obj['installation'] = 'Stiftueberstand unter der Leiterplatte auf maximal 5,0 mm kuerzen oder Stiftleisten entfernen. Reales Teil vor der Montage pruefen.'
root = ns['ROOT']

def clone(obj, coll, z=0, dx=0, dy=0):
    copy = obj.copy()
    if obj.data:
        copy.data = obj.data.copy()
    coll.objects.link(copy)
    copy.location += Vector((dx, dy, z))
    copy.hide_render = False
    copy.hide_set(False)
    return copy

def clone_scene(name, exploded=False, closed=False):
    scene = ns['new_scene'](name)
    dest = ns['collection']('Baugruppengeometrie', scene)
    for collname in ('CASE', 'BOARDS', 'WIRES', 'HARDWARE'):
        coll = ns[collname]
        for obj in coll.objects:
            if obj.name.startswith('PRINT_04'):
                continue
            z = 0
            if exploded:
                if collname in ('BOARDS', 'WIRES'):
                    z = 38
                if obj.name.startswith('PRINT_03') or obj.name.startswith('M2p5'):
                    z = 38
                if obj.name.startswith('PRINT_02') or obj.name.startswith('M3x16') or obj.name.startswith('M3 button'):
                    z = 88
                if obj.name.startswith('DPDT') or obj.name.startswith('B08_') or obj.name.startswith('SW_terminal'):
                    z = 88
            copy = clone(obj, dest, z)
            if not closed and (not exploded) and obj.hide_render:
                copy.hide_render = True
    ns['render_setup'](scene, (0, 0, 45 if exploded else 0), 245 if exploded else 180)
    return (scene, dest)
closed, closed_coll = clone_scene('02 | Gehaeuse geschlossen', closed=True)
ns['text_obj']('Product mark', 'TINYML', (-40, 6, 28.46), 7, closed_coll, 'Ink')
ns['text_obj']('Product subtitle', 'GESTEN / ESP32', (-39, -2, 28.46), 2.6, closed_coll, 'Ink')
ns['text_obj']('Power mode', 'BETRIEB\nAUS / USB', (29, -17, 28.46), 2, closed_coll, 'Ink')
ns['text_obj']('USB labels', 'USB DATEN          USB-C LADEN', (-42, -36, 28.46), 2.2, closed_coll, 'Ink')
exploded, exploded_coll = clone_scene('03 | Explosionsdarstellung', exploded=True)
for x, y in ((-50.5, -36.5), (50.5, -36.5), (-50.5, 36.5), (50.5, 36.5)):
    ns['wire']('Exploded alignment', [(x, y, 26), (x, y, 112)], exploded_coll, 'Cyan', 0.15)
ns['text_obj']('Exploded title', 'DECKEL / SCHALTER / 4x M3', (-57, 51, 116), 3.5, exploded_coll, 'Ink')
ns['text_obj']('Exploded boards', 'ELEKTRONIK / WARTUNGSSCHLEIFEN', (-60, 59, 50), 3, exploded_coll, 'Ink')
ns['text_obj']('Exploded base', 'UNTERTEIL / GURTE / POLSTER', (-60, -64, 0), 3, exploded_coll, 'Ink')
bench = ns['new_scene']('04 | Pruefaufbau und Alternativen')
bc = ns['collection']('Pruefaufbau - ausserhalb des Gehaeuses', bench)
ns['cube']('Breadboard_400_83x55_nominal_thickness8p5', (83, 55, 8.5), (-28, 0, 4.25), bc, 'White', 1)
ns['cube']('Breadboard center trench', (77, 3.2, 0.15), (-28, 0, 8.55), bc, 'Black', 0.3)
for row in range(30):
    for side in (-1, 1):
        for col in range(5):
            ns['cube']('Breadboard contact', (0.8, 0.8, 0.12), (-64.83 + row * 2.54, side * (3.2 + col * 2.54), 8.56), bc, 'Black')
for y in (-22, 22):
    for x in range(-64, 10, 3):
        ns['cube']('Power rail contact', (0.6, 0.6, 0.1), (x, y, 8.56), bc, 'Black')
    ns['wire']('Rail colour', [(-66, y + 1.5, 8.6), (10, y + 1.5, 8.6)], bc, 'Red' if y < 0 else 'Cyan', 0.2)
ns['cube']('Original_MT3608_envelope_36x17x14', (36, 17, 1.6), (45, 18, 3), bc, 'BluePCB', 0.4)
ns['cube']('MT3608 trimmer', (7, 10, 12), (35, 18, 9.8), bc, 'BluePCB', 0.4)
ns['cyl']('MT3608 trimmer screw', 1.3, 0.3, (35, 18, 15.95), bc, 'Gold')
ns['cube']('MT3608 inductor', (8, 8, 4), (49, 18, 5.8), bc, 'Black', 0.6)
ns['cube']('Original_SPDT_switch_nominal', (13, 8, 10), (45, -15, 8), bc, 'Black', 0.4)
ns['cyl']('SPDT bushing', 3, 8, (45, -15, 17), bc, 'Metal')
ns['cyl']('SPDT lever', 1.2, 10, (45, -15, 26), bc, 'Metal')
for i in range(6):
    ns['wire']('Bench Dupont M-M and M-F', [(-62 + 4 * i, -42, 2), (-60 + 4 * i, -34, 9), (-31 + 4 * i, -31, 10), (-24 + 4 * i, -42, 2)], bc, ['Red', 'Black', 'Yellow', 'Cyan', 'Violet', 'Orange'][i], 0.5)
    for x, y, z in ((-62 + 4 * i, -42, 2), (-24 + 4 * i, -42, 2)):
        ns['cube']('Dupont housing', (2.3, 5, 2.3), (x, y, z), bc, 'Black', 0.2)
ns['text_obj']('Bench title', 'PRUEFAUFBAU / AUSSERHALB DES GEHAEUSES', (-78, 48, 1), 4, bc, 'Ink')
ns['text_obj']('Bench note', 'Steckbrett mit 400 Kontakten, 83 x 55 mm\nBreiter ESP32: Kontakte mit Jumperkabeln herausfuehren.\nMT3608 und SPDT sind urspruengliche Alternativen;\nsie werden nicht zusaetzlich in die Baugruppe eingebaut.', (-78, -61, 1), 2.4, bc, 'Ink')
ns['text_obj']('MT label', 'MT3608\n36 x 17 x 14*', (26, 34, 1), 2.5, bc, 'Ink')
ns['text_obj']('Switch label', 'Urspruenglicher SPDT\nGehaeusemass unbestaetigt', (26, -38, 1), 2.4, bc, 'Ink')
ns['render_setup'](bench, (0, -2, 2), 195)
plate = ns['new_scene']('05 | Druckteile - mm')
pc = ns['collection']('Druckteile - Klemmen viermal drucken', plate)
for key, dx, dy in (('Base', -67, 0), ('Lid', 65, 0), ('FitCoupon', 65, 65)):
    obj = clone(ns['PARTS'][key], pc)
    obj.location.x += dx - (150 if key == 'FitCoupon' else 0)
    obj.location.y += dy
    corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
    obj.location.z -= min((v.z for v in corners))
for i in range(4):
    obj = clone(ns['PARTS']['EdgeClamp'], pc)
    bpy.context.view_layer.update()
    center = obj.location.copy()
    obj.rotation_euler.x = math.pi
    obj.location.x = 25 + 15 * i
    obj.location.y = -62
    bpy.context.view_layer.update()
    corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
    obj.location.z -= min((v.z for v in corners))
ns['text_obj']('Plate title', 'PETG / mm / P0.1 PASSUNGSPROTOTYP', (-120, 93, 0), 4, pc, 'Ink')
ns['text_obj']('Plate note', 'UNTERTEIL x1   DECKEL x1   RANDKLEMME x4   PASSUNGSPROBE x1', (-120, -87, 0), 3, pc, 'Ink')
ns['render_setup'](plate, (0, 0, 0), 285)
bpy.context.window.scene = ns['SCENE']
base = ns['PARTS']['Base']

def bv(obj):
    mesh = obj.data
    return BVHTree.FromPolygons([obj.matrix_world @ v.co for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons], all_triangles=False, epsilon=1e-05)
base_bvh = bv(base)
collisions = []
contacts = []
for obj in ns['BOARDS'].objects:
    if obj.type == 'MESH' and obj.name.startswith(('B01_', 'B02_', 'B03_', 'B04_', 'B05_', 'B08_', 'B09_', 'B10_', 'Pololu bottom')):
        hit = len(base_bvh.overlap(bv(obj)))
        if hit:
            copy = clone(obj, ns['BOARDS'])
            tool = clone(base, ns['BOARDS'])
            ns['boolean'](copy, tool, 'INTERSECT')
            import bmesh
            bm = bmesh.new()
            bm.from_mesh(copy.data)
            volume = abs(bm.calc_volume(signed=True))
            bm.free()
            bpy.data.objects.remove(copy, do_unlink=True)
            result = {'object': obj.name, 'intersection_mm3': round(volume, 5)}
            if volume > 0.05:
                collisions.append(result)
            else:
                contacts.append(result)
ns['verify_export']()
print('Kollisionen zwischen Unterteil und Hauptkomponenten:', json.dumps(collisions))
print('Auflagekontakte mit Nullvolumen:', json.dumps(contacts))
with open(os.path.join(root, 'clearance_checks.json'), 'w') as f:
    json.dump({'method': 'BVH-Vorpruefung mit anschliessender exakter boolescher Volumenpruefung; Grenzwert 0,05 mm3 fuer numerische Auflagekontakte. Kein Test realer Hardware.', 'base_vs_electronics_collisions': collisions, 'zero_volume_support_contacts': contacts, 'battery_top_clearance_to_lid_mm': 11.3, 'trimmed_header_bottom_to_floor_mm': 0.5, 'antenna_to_battery_foil_lateral_mm': 20, 'case_envelope_mm': [112, 108, 28.4]}, f, indent=2)
if collisions:
    raise ValueError('Kollisionen zwischen Elektronik und Unterteil beheben')
for coll in (ns['LABELS'],):
    coll.hide_render = True
ns['SCENE'].camera.data.ortho_scale = 185
ns['save']()
print('Szenen erstellt:', [s.name for s in bpy.data.scenes])

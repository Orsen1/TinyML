import bpy
import json
import os
import re
import hashlib
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

ROOT=os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(ROOT,'localization_de.json'),encoding='utf-8') as stream:
    TRANSLATIONS=json.load(stream)

def translated(value):
    name=re.sub(r'\.\d{3}$','',value)
    return TRANSLATIONS.get(value,TRANSLATIONS.get(name,value))

def localize(scenes):
    objects={obj for scene in scenes for obj in scene.objects}
    collections=set()
    pending=[scene.collection for scene in scenes]
    while pending:
        coll=pending.pop()
        if coll not in collections:
            collections.add(coll)
            pending.extend(coll.children)
    for scene in scenes:
        scene.name=translated(scene.name)
        for key,value in list(scene.items()):
            if isinstance(value,str):
                scene[key]=translated(value)
    for coll in collections:
        if not coll.is_property_readonly('name'):
            coll.name=translated(coll.name)
    for obj in objects:
        if obj.type=='FONT':
            obj.data.body=translated(obj.data.body)
        for key,value in list(obj.items()):
            if isinstance(value,str):
                obj[key]=translated(value)
        if obj.type=='CAMERA':
            obj.name='Kamera - '+next(s.name for s in scenes if obj.name in s.objects)
        elif obj.type=='LIGHT':
            obj.name='Studiolicht'
    for scene in scenes:
        if scene.world:
            scene.world.name='Welt - '+scene.name

def load_translate_and_save():
    path=os.path.join(ROOT,'TinyML_Forearm_P0_1.blend')
    german_names={TRANSLATIONS[name] for name in TRANSLATIONS if name.startswith(('01 | Assembly','02 | Closed','03 | Exploded','04 | Bench','05 | Print plate'))}
    scenes=[scene for scene in bpy.data.scenes if scene.name in german_names]
    if len(scenes)!=5:
        with bpy.data.libraries.load(path,link=False) as (available,requested):
            requested.scenes=[name for name in available.scenes if name.startswith(('01 |','02 |','03 |','04 |','05 |'))]
        scenes=list(requested.scenes)
    if len(scenes)!=5:
        raise RuntimeError('Genau fuenf TinyML-Szenen erwartet')
    def mesh_fingerprint():
        digest=hashlib.sha256()
        for obj in sorted({o for s in scenes for o in s.objects if o.type=='MESH'},key=lambda o:o.name):
            digest.update(repr(([tuple(v.co) for v in obj.data.vertices],[tuple(p.vertices) for p in obj.data.polygons],list(obj.matrix_world))).encode())
        return digest.hexdigest()
    before=mesh_fingerprint()
    localize(scenes)
    if mesh_fingerprint()!=before:
        raise RuntimeError('Die Geometrie wurde unerwartet veraendert')
    previews=['assembly_open.png','assembly_closed.png','assembly_exploded.png','bench_alternatives.png','print_plate.png']
    scales=[215,220,300,260,365]
    for scene,filename,scale in zip(sorted(scenes,key=lambda item:item.name),previews,scales):
        bpy.context.window.scene=scene
        scene.render.filepath=os.path.join(ROOT,'previews',filename)
        scene.camera.data.ortho_scale=scale
        scene.render.resolution_x=1600
        scene.render.resolution_y=1200
        if scene.name.startswith('01 |'):
            for coll in scene.collection.children:
                if coll.name.startswith('05 |'):
                    coll.hide_render=True
                    coll.hide_viewport=True
            for obj in scene.objects:
                if obj.name.startswith(('PRINT_02','PRINT_04','M3x16','M3 button')):
                    obj.hide_set(True)
                    obj.hide_render=True
        if scene.name.startswith('04 |'):
            for obj in scene.objects:
                if obj.type=='FONT' and obj.data.body.startswith('MT3608'):
                    obj.location=(32,45,1)
        bpy.context.view_layer.update()
        visible=[obj for obj in scene.objects if obj.type in {'MESH','FONT','CURVE'} and not obj.hide_render and not all(coll.hide_render for coll in obj.users_collection)]
        for attempt in range(4):
            points=[world_to_camera_view(scene,scene.camera,obj.matrix_world @ Vector(vertex)) for obj in visible for vertex in obj.bound_box]
            factor=max(max(abs(point.x-0.5),abs(point.y-0.5))/0.48 for point in points)
            if factor<=1:
                break
            scene.camera.data.ortho_scale*=factor*1.03
        bpy.ops.render.render(write_still=True)
        print('Darstellung gespeichert: '+filename)
    bpy.context.window.scene=sorted(scenes,key=lambda item:item.name)[0]
    bpy.data.libraries.write(path,set(scenes),fake_user=True,compress=True)
    with open(os.path.join(ROOT,'translation_checks.json'),'w',encoding='utf-8') as stream:
        json.dump({'sprache':'Deutsch','szenen':[s.name for s in scenes],'geometrie_unveraendert':True,'mesh_sha256':before,'speicherumfang':'Ausschliesslich die fuenf TinyML-Szenen und ihre Abhaengigkeiten'},stream,ensure_ascii=False,indent=2)
    print('Deutsche Datei mit ausschliesslich fuenf TinyML-Szenen geschrieben: '+path)
    print('Andere vorhandene Blender-Szenen wurden nicht gespeichert oder entfernt.')

if __name__=='__main__':
    load_translate_and_save()

import ast
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
translations=json.loads((ROOT/'localization_de.json').read_text(encoding='utf-8'))
translations.update({
 'Created separate scene; pre-existing Blender scene preserved':'Separate Szene erstellt; vorhandene Blender-Szene erhalten',
 'Base, lid, four edge clamps and fit coupon created':'Unterteil, Deckel, vier Randklemmen und Passungsprobe erstellt',
 'Electronics and switch hardware created':'Elektronik und Schalterbefestigung erstellt',
 'M3/M2.5 hardware, straps and insulation created':'M3/M2,5-Befestigung, Gurte und Isolation erstellt',
 '18 labelled wiring paths created; unverified physical ESP pin locations flagged':'18 beschriftete Leitungswege erstellt; physische ESP-Pinpositionen unbestaetigt',
 'Assembly callouts and dimensions created':'Baugruppenbeschriftungen und Masse erstellt',
 'Saved ':'Gespeichert: ',
 'Scenes complete:':'Szenen erstellt:',
 'PRINTED BASE vs main electronics surface intersections:':'Kollisionen zwischen Unterteil und Hauptkomponenten:',
 'Zero-volume support contacts:':'Auflagekontakte mit Nullvolumen:',
 'Resolve electronic component / printed base intersections':'Kollisionen zwischen Elektronik und Unterteil beheben'
})

class TranslateStrings(ast.NodeTransformer):
    def visit_Constant(self,node):
        if isinstance(node.value,str) and node.value in translations:
            return ast.copy_location(ast.Constant(translations[node.value]),node)
        return node

for filename in ('build_mockup.py','finish_mockup.py'):
    path=ROOT/filename
    tree=TranslateStrings().visit(ast.parse(path.read_text(encoding='utf-8')))
    text=ast.unparse(ast.fix_missing_locations(tree))+'\n'
    compile(text,str(path),'exec')
    path.write_text(text,encoding='utf-8')

def translate_values(value):
    if isinstance(value,str):
        return translations.get(value,value)
    if isinstance(value,list):
        return [translate_values(item) for item in value]
    if isinstance(value,dict):
        return {key:translate_values(item) for key,item in value.items()}
    return value

path=ROOT/'clearance_checks.json'
path.write_text(json.dumps(translate_values(json.loads(path.read_text(encoding='utf-8'))),ensure_ascii=False,indent=2),encoding='utf-8')
print('Deutsche Erzeugertexte und Pruefhinweise vorbereitet.')

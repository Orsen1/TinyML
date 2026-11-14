from pathlib import Path
import hashlib
import json
import re
import struct
import zipfile
from collections import Counter
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parent
STL_CHECKS={}
for path in sorted((ROOT/'STL').glob('*.stl')):
    data=path.read_bytes()
    count=struct.unpack_from('<I',data,80)[0]
    if len(data)!=84+50*count:
        raise ValueError('Ungueltige STL-Dateilaenge: '+path.name)
    edges=Counter()
    points=[]
    degenerate=0
    for index in range(count):
        values=struct.unpack_from('<12fH',data,84+50*index)
        triangle=[tuple(values[3+3*j:6+3*j]) for j in range(3)]
        points.extend(triangle)
        degenerate+=len(set(triangle))!=3
        for a,b in ((0,1),(1,2),(2,0)):
            edges[tuple(sorted((triangle[a],triangle[b])))]+=1
    bad=sum(value!=2 for value in edges.values())
    if bad or degenerate:
        raise ValueError('Fehler im STL-Export: '+path.name)
    STL_CHECKS[path.name]={'dreiecke':count,'entartete_dreiecke':degenerate,'nicht_mannigfaltige_kanten':bad,'abmessungen_mm':[max(p[j] for p in points)-min(p[j] for p in points) for j in range(3)],'sha256':hashlib.sha256(data).hexdigest()}

pdf=PdfReader(ROOT/'output/pdf/TinyML_Technikdokumentation_DE.pdf')
if len(pdf.pages)!=8:
    raise ValueError('Acht PDF-Seiten erwartet')
if any(re.search('[\u0400-\u04ff]',page.extract_text()) for page in pdf.pages):
    raise ValueError('Nicht uebersetzter kyrillischer PDF-Text gefunden')
for path in ROOT.rglob('*'):
    if path.suffix in ('.md','.json','.py') and re.search('[\u0400-\u04ff]',path.read_text(encoding='utf-8')):
        raise ValueError('Kyrillischer Text in '+path.name)
print(json.dumps({'stl_pruefung':STL_CHECKS,'pdf_seiten':len(pdf.pages),'kyrillische_resttexte':False},ensure_ascii=False,indent=2))

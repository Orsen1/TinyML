import os
import json
import math
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph,Table,TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(ROOT,'content_de.json'),encoding='utf-8') as stream:
    DATA=json.load(stream)
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='ArialBold')
W,H=A4
NAVY=colors.HexColor('#153044')
TEAL=colors.HexColor('#087f8c')
GREY=colors.HexColor('#516572')
LIGHT=colors.HexColor('#edf4f5')
S=ParagraphStyle('Text',fontName='Arial',fontSize=9,leading=12.4,textColor=NAVY)
SM=ParagraphStyle('Klein',parent=S,fontSize=8.2,leading=11.1)
HEAD=ParagraphStyle('Titel',parent=S,fontName='ArialBold',fontSize=12,leading=16)

def para(c,text,x,y,width=515,style=S):
    p=Paragraph(text,style)
    _,height=p.wrap(width,900)
    p.drawOn(c,x,y-height)
    return y-height

def page(c,n,title,subtitle):
    c.setFillColor(NAVY)
    c.rect(0,H-91,W,91,fill=1,stroke=0)
    c.setFillColor(colors.white)
    c.setFont('ArialBold',20)
    c.drawString(39,H-43,title)
    c.setFont('Arial',9)
    c.drawString(40,H-66,subtitle)
    c.setFont('Arial',8)
    c.setFillColor(GREY)
    c.drawString(40,23,'14.11.2026  |  Maße in mm  |  P0.1: Passungsprototyp')
    c.drawRightString(W-40,23,str(n)+' / 8')

def note(c,text,y):
    p=Paragraph(text,SM)
    _,height=p.wrap(493,900)
    c.setFillColor(colors.HexColor('#fff0d4'))
    c.roundRect(40,y-height-22,515,height+16,5,fill=1,stroke=0)
    p.drawOn(c,51,y-height-11)
    return y-height-31

def table(c,rows,y,widths):
    data=[[Paragraph(str(cell),SM) for cell in row] for row in rows]
    t=Table(data,colWidths=widths)
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),LIGHT),('BOTTOMPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,-1),0.3,colors.HexColor('#cbdadd'))]))
    _,height=t.wrap(sum(widths),900)
    t.drawOn(c,40,y-height)
    return y-height

def pic(c,file,x,y,w,h):
    c.drawImage(os.path.join(ROOT,'previews',file),x,y,w,h,preserveAspectRatio=True,anchor='c',mask='auto')

def link(url,label):
    return '<a href="'+escape(url,{'"':'&quot;'})+'" color="#087f8c">'+escape(label)+'</a>'

def line(c,a,b,color=TEAL):
    c.setStrokeColor(color)
    c.setLineWidth(0.7)
    c.line(*a,*b)

def dimension(c,a,b,label,offset=(0,0)):
    line(c,a,b)
    for x,y in (a,b):
        line(c,(x-3,y-3),(x+3,y+3))
    c.setFillColor(TEAL)
    c.setFont('Arial',8)
    c.drawCentredString((a[0]+b[0])/2+offset[0],(a[1]+b[1])/2+offset[1],label)

def arrow(c,a,b):
    line(c,a,b)
    angle=math.atan2(b[1]-a[1],b[0]-a[0])
    for offset in (-0.45,0.45):
        line(c,b,(b[0]-6*math.cos(angle+offset),b[1]-6*math.sin(angle+offset)))

def draw_top(c):
    scale=3.05
    def point(x,y):
        return 294+x*scale,514+y*scale
    def rect(cx,cy,w,h,color):
        c.setStrokeColor(color)
        c.roundRect(*point(cx-w/2,cy-h/2),w*scale,h*scale,4,stroke=1,fill=0)
    rect(0,0,112,86,NAVY)
    rect(0,0,107.2,81.2,colors.HexColor('#a1c4c9'))
    for x in (-32,32):
        for y in (-48,48):
            rect(x,y,28,12,TEAL)
            rect(x,49 if y>0 else -49,22,3.4,TEAL)
    for x in (-50.5,50.5):
        for y in (-36.5,36.5):
            c.circle(*point(x,y),1.7*scale,stroke=1,fill=0)
    for x,y,w,h,label in [(-31,-14.4,28.5,52,'ESP32*'),(1,-27.4,17,26,'TP4056'),(20,-28,12.1,8.9,'5 V'),(25,4,54,29,'LiPo 54 x 29'),(25,31,22,17,'GY-521*')]:
        rect(x,y,w,h,GREY)
        c.setFillColor(GREY)
        c.setFont('Arial',7)
        c.drawCentredString(*point(x,y),label)
    c.setStrokeColor(TEAL)
    c.circle(*point(37,-28),3.25*scale,stroke=1,fill=0)
    for x,y in ((-49.1,-22),(-12.9,-22),(9,31),(41,31)):
        c.circle(*point(x,y),1.45*scale,stroke=1,fill=0)
    dimension(c,point(-56,-61),point(56,-61),'112',(0,-12))
    dimension(c,point(-64,-54),point(-64,54),'108',(-14,0))
    dimension(c,point(65,-43),point(65,43),'86',(12,0))
    para(c,'Draufsicht. Ursprung in der Mitte des Unterteils, +Z nach oben.',126,707,420,SM)

def box(c,x,y,w,h,title,detail):
    c.setStrokeColor(TEAL)
    c.setFillColor(LIGHT)
    c.roundRect(x,y,w,h,5,fill=1,stroke=1)
    para(c,'<b>'+title+'</b><br/>'+detail,x+8,y+h-7,w-16,SM)

def item_list(c,items,y=730,core=False):
    for item in items:
        title=(item.get('id','')+'  '+item['name']).strip()
        y=para(c,'<b>'+escape(title)+'</b> / '+escape(item['qty']),40,y,515,SM)
        detail=link(item['url'],item['decision'] if core else 'Bezugsquelle')+' | '+escape(item['price'])
        if core:
            detail+=' | '+escape(item['stock'])
        y=para(c,detail,40,y-3,515,SM)
        y=para(c,escape(item['note']),40,y-3,515,SM)-12
        line(c,(40,y+5),(555,y+5),colors.HexColor('#cbdadd'))
    return y

out=os.path.join(ROOT,'output','pdf','TinyML_Technikdokumentation_DE.pdf')
c=canvas.Canvas(out,pagesize=A4)
c.setTitle('TinyML ESP32 - Gehäuse, Verdrahtung und Beschaffung P0.1')
c.setAuthor('Universitätsprojekt ESP32 TinyML')
page(c,1,'TinyML: Gerätemodell','Blender-Baugruppe, FDM-Gehäuse und Beschaffungsliste')
pic(c,'assembly_open.png',39,445,252,252)
pic(c,'assembly_closed.png',303,445,252,252)
y=para(c,'<b>Tragbare Bewegungssteuerung am Unterarm</b>',40,437,515,HEAD)
y=para(c,'ESP32 und MPU6050 erkennen Bewegungen; Tetris läuft auf dem Computer. Im Gehäuse ist eine gelötete Baugruppe dargestellt. Steckbrett, MT3608 und ursprünglicher SPDT-Schalter sind als Prüfaufbau beziehungsweise Alternativen in einer separaten Szene enthalten.',40,y-8)
y=table(c,[['Abmessung / Lieferumfang','Wert'],['Gehäuse einschließlich Deckel','112 x 86 x 28,4 mm'],['Mit Gurtösen','112 x 108 x 28,4 mm; ohne Hebel und Gurte'],['Höhe mit ausgewähltem Schalterhebel','Etwa 42 mm über der Unterseite des Gehäuses'],['Druckteile','Unterteil x1, Deckel x1, Randklemme x4, Passungsprobe x1'],['Befestigung','Zwei 20-mm-Gurte und weiche Unterlage']],y-12,[205,310])
note(c,'<b>Status P0.1:</b> Digitaler Passungsprototyp, keine bestätigte Serienkonstruktion. Die STL-Dateien sind geschlossen; Hauptkomponenten und Unterteil wurden auf Kollisionen geprüft. Reale Platinen wurden nicht vermessen. Elektrische und thermische Prüfungen stehen aus. ESP32- und GY-521-Abmessungen sind teilweise nominal angenommen.',y-15)
c.showPage()
page(c,2,'Geometrie und Abmessungen','Projektmaße. Die Zeichnung nicht durch Abmessen auf dem Papier auswerten.')
draw_top(c)
para(c,'<b>Befestigungen und Passungen</b>',40,308,515,HEAD)
table(c,[['Bauteil','Maße und Mittelpunktkoordinaten in mm'],['Deckel / M3','4 x Ø3,4; X = ±50,5, Y = ±36,5; Mutter SW5,5; Tasche SW5,85; Taschenboden Z13'],['Randklemmen / M2,5','4 x Ø2,9; (-49,1;-22), (-12,9;-22), (9;31), (41;31); Tasche SW5,3; Boden Z4'],['Schalter','Ø6,5 im Deckel, Mittelpunkt (37;-28); Befestigung mit Muttern'],['Wand / Boden / Deckel','2,4 / 2,4 / 2,4; Oberkante Unterteil Z26; Oberkante Deckel Z28,4']],283,[127,388])
para(c,'USB-Öffnungen: 15 x 9 mm bei (X=-31; Z=10,6) und 14 x 9 mm bei (X=1; Z=10,8). Gurtschlitze: 22 x 3,4 mm bei X=±32 und Y=±49. Gesamtbreite über die vier Ösen: 108 mm.',40,133)
note(c,'* ESP32-Leiterplatte: 52 x 28,5 mm; GY-521: 22 x 17 mm. Vor dem endgültigen Druck Umriss, USB-Höhe, Stiftüberstand und freie Platinenränder messen. Die Halterungen passen zu den angenommenen Maßen, nicht automatisch zu jedem Modul gleichen Namens.',83)
c.showPage()
page(c,3,'Elektrische Verbindungen','Leitungsgeometrie beispielhaft: nach den tatsächlichen Kontaktbezeichnungen verdrahten.')
box(c,40,620,125,65,'LiPo 1S / BEC','+ über PTC 1,1 A<br/>- direkt an B-')
box(c,212,620,153,65,'TP4056 + Schutz','B+ / B-: Akku<br/>OUT+ / OUT-: Last')
box(c,414,620,140,65,'SW1 / DPDT','2 -> 3: Wandlereingang<br/>5 -> 6: Wandlerausgang')
box(c,40,507,153,64,'Pololu / 5 V','VIN <- SW1.3<br/>VOUT -> SW1.6<br/>GND <- OUT-')
box(c,235,507,130,64,'ESP32','VIN <- SW1.5<br/>GND <- OUT-<br/>3V3 -> MPU VCC')
box(c,414,507,140,64,'GY-521','VCC 3V3; GND<br/>SCL GPIO22<br/>SDA GPIO21')
for a,b in [((165,651),(212,651)),((365,651),(414,651)),((484,620),(117,571)),((193,539),(235,539)),((365,539),(414,539))]:
    arrow(c,a,b)
y=para(c,'<b>Schalteranschlüsse im Einzelnen</b>',40,481,515,HEAD)
y=para(c,'OUT+ an Kontakt 2; Kontakt 3 an Wandler-VIN. Wandler-VOUT an Kontakt 6; Kontakt 5 an ESP32-VIN. Kontakte 1 und 4 bleiben unbeschaltet und werden isoliert. In BETRIEB schließen 2-3 sowie 5-6. In AUS/USB sind beide Pluspfade unterbrochen. Kontaktnummern und Schaltstellung mit Durchgangsprüfung bestätigen; nicht vom Hebelwinkel ableiten.',40,y-7)
y=table(c,[['Weitere Verbindung','Anschluss'],['Arbeitsmasse','TP OUT- -> Wandler-GND -> ESP32-GND -> MPU-GND. B- nicht mit OUT- überbrücken.'],['IMU-Adresse','AD0 an GND: 0x68. XDA/XCL/INT bei Abfrage ohne Interrupt offen lassen.'],['Pufferkondensator','220 µF: Plus an ESP32-VIN, Minus an GND. Ergänzung, kein Ersatz für eine stabile Versorgung.']],y-13,[118,397])
y=table(c,[['Betriebsart','SW1','ESP32-USB','Lade-USB'],['Akkubetrieb / BLE','BETRIEB','getrennt','getrennt'],['Programmieren / Datenerfassung','AUS/USB','angeschlossen','getrennt'],['Laden','AUS/USB','getrennt','angeschlossen']],y-15,[190,83,121,121])
note(c,'Für die gewählte TP4056-Platine ist kein Lastversorgungsmanagement (Power-Path) bestätigt. Nur ausgeschaltet und vom Arm abgenommen laden. Beide USB-Anschlüsse nicht gleichzeitig benutzen: gemeinsame USB-Masse kann den Schutz im Akku-Minuspfad umgehen. Gleichzeitiger Betrieb und Ladung erfordern eine andere Versorgungsschaltung und erneute Prüfung.',y-13)
c.showPage()
page(c,4,'Hauptkomponenten und Alternativen','Produktseitenstand 14.11.2026; Preise inkl. MwSt., ohne Versand. Bestände können sich ändern.')
y=item_list(c,DATA['core'],core=True)
note(c,'Das CAD-Modell verwendet die makeroo-TP4056-Maße und den Pololu S13V10F5. Ersatz-Ladeplatinen haben abweichende oder unbekannte Maße. Erst Elektronik auswählen und erhalten, anschließend die mechanischen Aufnahmen abgleichen. Ein Ersatzkauf ist nicht automatisch mit diesen STL-Dateien kompatibel.',y-2)
c.showPage()
page(c,5,'Fehlende Teile: Elektrik','Zuerst FabLab-Bestände prüfen. Kleinteile müssen oft nicht neu gekauft werden.')
y=item_list(c,DATA['extras'][:7])
y=para(c,'<b>Weitere Grundausstattung</b>',40,y-6,515,HEAD)
para(c,'USB-A auf Micro-USB mit Datenübertragung für Programmierung und Messdaten; USB-A auf USB-C zum Laden; 5-V-USB-Quelle ab 1 A. Für den ersten Aufbau ein geeignetes USB-A-auf-USB-C-Kabel verwenden. Lötkolben, Lot, Flussmittel, Multimeter und Messschieber können gemeinsam im Labor genutzt werden.',40,y-9)
c.showPage()
page(c,6,'Fehlende Teile: Mechanik','Gurtlänge, Mutternhöhe und Leiterplattenränder am realen Aufbau prüfen.')
y=item_list(c,DATA['extras'][7:])
ties=DATA['cable_ties']
y=para(c,link(ties['url'],ties['name'])+' / '+ties['qty']+' / '+ties['price'],40,y-2,515,SM)
y=para(c,'Kanäle für das Kabelbinderband: 1,8 x 1,2 mm. Übliche 2,5-mm-Kabelbinder passen nicht. '+link('https://www.obi.de/p/6569826/lux-tools-sechskantmutter-m3-verzinkt-100-stueck','Bezugsquelle für M3-Muttern')+'.',40,y-5,515,SM)
note(c,'Benötigt werden außerdem elektrisch nichtleitendes PETG, Lot und Flussmittel. Kleine Restmengen von Litze, Isolierband, Polsterung und Schrauben reichen; ganze Industriepackungen sind nicht erforderlich.',y-15)
c.showPage()
page(c,7,'Montage und FDM-Druck','Nur die STL-Dateien drucken. Elektronik, Akku und Gurte sind Kaufteile.')
pic(c,'assembly_exploded.png',40,465,252,252)
pic(c,'print_plate.png',302,465,252,252)
y=para(c,'<b>Montagereihenfolge</b>',40,465,515,HEAD)
steps=[
 '1. Zuerst FitCoupon drucken. Ø6,5, Ø3,4, Gurtschlitz und M3-Mutter prüfen. Lochkompensation im Slicer an den tatsächlichen Drucker anpassen.',
 '2. Unterteil mit dem Boden auf dem Druckbett, Deckel flach drucken. EdgeClamp ist bereits mit der flachen Oberseite nach unten exportiert. Vier gleiche Klemmen drucken; zwei in der Ebene um 180° drehen.',
 '3. Vier M3- und vier M2,5-Muttern einsetzen. Platinen auflegen. Klemmen dürfen nur freie Leiterplattenränder belasten. ESP32-Stifte unter der Platine dürfen maximal 5 mm überstehen; gegebenenfalls im spannungsfreien Zustand kürzen.',
 '4. TP4056 und Pololu mit schmalen Kabelbindern durch die Halterungskanäle befestigen. Unterseitige Pololu-Bauteile freihalten, keinen Druck auf die Drossel ausüben. Verbindungen löten, isolieren und Leitungen zugentlasten.',
 '5. LiPo auf eine weiche, nichtleitende Unterlage in das separate Fach legen. Mit einem lockeren Band halten, den Beutel nicht verspannen. Schalter mit seinen Muttern im Deckel befestigen; Wartungsschleifen zum Öffnen vorsehen.',
 '6. Vor dem Einsetzen des LiPo und Schließen die Prüfungen auf der nächsten Seite durchführen. Deckel mit vier M3-x-16-Schrauben schließen. Außenpolster 104 x 77 x 2 mm anbringen und Gurte einfädeln.'
]
for text in steps:
    y=para(c,text,40,y-8)
note(c,'Startprofil für den Probedruck: PETG, 0,4-mm-Düse, 0,2-mm-Schicht, vier Wände, 25-35 % Füllung. Nicht praktisch erprobt. Brücken über USB-Öffnungen und Kabelbinderkanälen im Slicer prüfen und bei Bedarf örtliche Stützen vorsehen. Gurtösen zusammen mit dem Unterteil drucken.',y-13)
c.showPage()
page(c,8,'Prüfungen vor dem Tragen','Bewertung anhand von Unterlagen; reale Funktions- und Temperaturprüfungen stehen aus.')
y=para(c,'<b>Bereits digital geprüft</b>',40,731,515,HEAD)
y=para(c,'Alle vier STL-Dateien: geschlossen, ein zusammenhängender Körper, positives Volumen; Abmessungen des binären Exports geprüft. Keine Volumenkollision der wesentlichen Elektronik mit dem Unterteil über 0,05 mm³. Auflagekontakte haben Nullvolumen. Dies bestätigt nicht jede Leitung, reale Toleranzen, Festigkeit oder Wärmeverhalten.',40,y-8)
y=para(c,'<b>Prüfaufbau auf dem Tisch</b>',40,y-15,515,HEAD)
tests=[
 'Vor dem LiPo-Anschluss BEC-Polarität, Kurzschlussfreiheit und beide SW1-Pole prüfen. In AUS muss Wandler-VOUT von ESP32-VIN getrennt sein. Keinen absichtlichen Kurzschluss am LiPo erzeugen.',
 'Wandler mit strombegrenztem Labornetzteil bei 3,2-4,2 V Eingang prüfen: zunächst ohne ESP32, danach bis 0,5 A an 5 V sowie mit realen Einschaltimpulsen. 5 V und 3,3 V sowie Brownout-Meldungen überwachen. Die Angabe 1 A gilt nicht unter allen Bedingungen.',
 'Vor dem Laden den zulässigen Ladestrom des C9226 bei Pichler erfragen. Zielwert 0,5 A ist vorläufig, die voreingestellten 1 A sind nicht bestätigt. RPROG zum tatsächlichen IC passend wählen und den Strom messen. Bei deaktiviertem TEMP misst ein TP4056 üblicherweise nicht die Akkutemperatur.',
 'Erste Ladung und Lastprüfung unter Aufsicht auf dem Tisch durchführen. Platinen- und Akkutemperatur, Abschalten, Neustarts und Erwärmung von Gurten/Polster prüfen. Beschädigte oder aufgeblähte Akkus nicht verwenden.',
 'Sensor-VDD 2,375-3,46 V, I2C-Pull-ups höchstens 3,3 V und Adresse 0x68 prüfen. Tatsächliche Sensorachsen bestimmen. Orientierung, Abtastrate und Normalisierung müssen in Training und Firmware übereinstimmen.',
 'BLE-Verbindung mit geschlossenem Gehäuse und am Arm prüfen. Seitlicher Abstand der Antenne zur Akkufolie im Modell etwa 20 mm. Körpernähe und vorhandene Platinenanschlüsse erfordern einen realen Funkversuch. Falls der PC kein Bluetooth besitzt, ist ein geeigneter USB-Adapter nötig.'
]
for text in tests:
    y=para(c,'• '+text,40,y-7,515,SM)
y=para(c,'<b>Laufzeit: berechnete Szenarien</b>',40,y-15,515,HEAD)
y=para(c,'3,7 Wh x 0,8 nutzbare Energie x 0,85 Wirkungsgrad / (5 V x I). Bei mittlerem Systemstrom auf der 5-V-Seite: 0,10 A etwa 5 h; 0,20 A etwa 2,5 h; 0,30 A etwa 1,7 h. Abschätzung, keine Messung. Funkmodus und niedrige Akkuspannung ändern das Ergebnis.',40,y-7,515,SM)
y=para(c,'<b>Primärquellen</b>',40,y-15,515,HEAD)
for label,url in DATA['sources']:
    y=para(c,link(url,label),40,y-3,515,SM)
c.save()
with open(os.path.join(ROOT,'shopping_list.json'),'w',encoding='utf-8') as stream:
    json.dump(DATA,stream,ensure_ascii=False,indent=2)
with open(os.path.join(ROOT,'EINKAUFSLISTE_DE.md'),'w',encoding='utf-8') as stream:
    stream.write('# Beschaffung ESP32 TinyML P0.1\n\nProduktseitenstand: 14.11.2026. Preise inkl. MwSt., ohne Versand. Keine Bestellung ausgelöst. Angaben zur Lieferbarkeit können sich ändern.\n\n## Hauptkomponenten und Alternativen\n\n')
    for item in DATA['core']:
        stream.write('### '+item['id']+' '+item['name']+'\n\n['+item['decision']+']('+item['url']+') - '+item['qty']+'; '+item['price']+'. '+item['stock']+'.\n\n'+item['note']+'\n\n')
    stream.write('## Zusätzlich erforderliche Teile\n\n')
    for item in DATA['extras']:
        stream.write('- ['+item['name']+']('+item['url']+') - '+item['qty']+'; '+item['price']+'. '+item['note']+'\n')
    stream.write('\nZusätzlich '+ties['qty']+' ['+ties['name']+']('+ties['url']+') - '+ties['price']+'. Kanalquerschnitt 1,8 x 1,2 mm; übliche 2,5-mm-Kabelbinder passen nicht. [M3-Muttern](https://www.obi.de/p/6569826/lux-tools-sechskantmutter-m3-verzinkt-100-stueck).\n\nErforderlich: USB-A auf Micro-USB mit Datenübertragung, USB-A auf USB-C, 5-V-Quelle ab 1 A, nichtleitendes PETG, Lot, Flussmittel, Lötkolben, Multimeter und Messschieber. Zuerst Laborbestand prüfen.\n\nNicht für den gesamten Satz ist die Lieferbarkeit bestätigt: Pololu, die konkrete GY-521-Version, RPROG und einzelne Kleinteile vor dem Kauf abklären. Ersatz-Ladeplatinen erfordern einen mechanischen Abgleich.\n')
print(out)

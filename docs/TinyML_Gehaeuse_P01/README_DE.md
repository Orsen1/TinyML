# ESP32 TinyML: Gerätemodell P0.1

`TinyML_Forearm_P0_1.blend` öffnen. Über die Szenenauswahl stehen fünf Ansichten zur Verfügung:

1. `01 | Baugruppe - Deckel offen`: gelötete Baugruppe und Leitungsführung.
2. `02 | Gehaeuse geschlossen`: geschlossenes Gehäuse mit Schalter und zwei USB-Anschlüssen.
3. `03 | Explosionsdarstellung`: getrennte Bauteilebenen. Die Abstände sind schematisch; Kabellängen nicht aus dieser Ansicht ableiten.
4. `04 | Pruefaufbau und Alternativen`: 400-Kontakt-Steckbrett, Dupont-Kabel, ursprünglicher MT3608 und SPDT. Diese Teile werden nicht zusätzlich zu den empfohlenen Ersatzteilen in das tragbare Gehäuse eingebaut.
5. `05 | Druckteile - mm`: Druckteile, Stückzahlen und Druckorientierung.

Die deutsche Blender-Datei enthält ausschließlich die fünf TinyML-Szenen. Andere Szenen einer geöffneten Blender-Sitzung wurden nicht übernommen oder verändert. Einheiten: metrisch, `scale_length = 0.001`, Längenanzeige in Millimetern. Die numerischen STL-Koordinaten sind in mm. Manche externen Blender-Werkzeuge beschriften rohe Koordinaten fälschlich als Meter; maßgeblich sind die Einheiteneinstellungen und die folgenden Maße.

## Druckteile

| Datei | Anzahl | Außenmaße in mm |
| --- | --- | --- |
| `STL/Base.stl` | 1 | 112 x 108 x 26 einschließlich Gurtösen |
| `STL/Lid.stl` | 1 | 112 x 86 x 2,4 |
| `STL/EdgeClamp.stl` | 4 | 9,2 x 6,4 x 3,85 |
| `STL/FitCoupon.stl` | 1 Passungsprobe | 42 x 28 x 4 |

Gehäuse ohne Gurtösen, einschließlich Deckel: 112 x 86 x 28,4 mm. Mit dem ausgewählten Schalterhebel etwa 42 mm hoch. Gurte und Polster erhöhen die Gesamtabmessungen. Es handelt sich um einen Unterarmprototyp, nicht um ein kompaktes Uhrengehäuse.

Zuerst FitCoupon drucken und Bohrungen, Mutter und Gurt prüfen. Empfohlenes Startprofil: PETG, 0,4-mm-Düse, 0,2-mm-Schichthöhe, vier Wände, 25-35 % Füllung. Unterteil mit dem Boden auf dem Druckbett, Deckel flach, Klemmen entsprechend dem exportierten STL mit der flachen Oberseite nach unten drucken. Zwei der vier Klemmen in der Ebene um 180° drehen. Diese Einstellungen wurden nicht praktisch erprobt. Brücken über Öffnungen und Kanälen im Slicer prüfen; bei Bedarf lokale Stützen hinzufügen. Die Gurtösen sind nicht für ruckartige Belastung oder Sicherungsaufgaben ausgelegt.

## Enthaltene Unterlagen

- Für die Beschaffung zuerst `output/pdf/EINKAUFSLISTE_VISUELL_DE.pdf` öffnen: sechs Seiten mit Bildern, einfachen Erklärungen, Mengen und anklickbaren Bezugsquellen. Hauptteile, Labormaterial, offene Prüfpunkte und Alternativen sind getrennt; Alternativen stehen am Ende.
- `EINKAUFSLISTE_DE.md` enthält dieselbe verständliche Gliederung in Textform. Nur fehlende und technisch freigegebene Teile beschaffen; ein Hauptteil und seine Alternative sind kein gemeinsamer Kauf.
- Aktuelle Beschaffungsentscheidungen stehen in diesen beiden Einkaufsunterlagen: C9226 + geschützte TP4056 mit 1 A, RPROG nicht separat kaufen; Gurte 500 x 20 mm; PTC-Kauf zurückgestellt; 220-µF-Kondensator optional als Reserve mit Shoplink. Ältere Beschaffungsangaben in der Technikdokumentation oder JSON-Dateien sind kein zusätzlicher Einkaufsauftrag.
- `output/pdf/TinyML_Technikdokumentation_DE.pdf`: acht Seiten mit Abmessungen, Befestigungskoordinaten, Versorgungsschaltung, USB-Betriebsarten, Beschaffung, Montage und Prüfungen. Die längere deutsche Übersetzung wurde auf acht statt sieben Seiten verteilt.
- `content_de.json`: deutsche redaktionelle Quelldaten der ursprünglichen Technikdokumentation; für die Beschaffung die neue visuelle Einkaufsliste verwenden.
- `shopping_list.json`: Beschaffungsliste in strukturierter Form.
- `previews/`: fünf neu gerenderte Abbildungen mit deutschen Beschriftungen.
- `geometry_checks.json`: Zusammenhang, Geschlossenheit und Volumen der Drucknetze.
- `stl_export_checks.json`: unabhängige Prüfung der geschriebenen binären STL-Dateien. Jede Datei hat null entartete Dreiecke und null Kanten mit einer Nachbarflächenzahl ungleich zwei.
- `clearance_checks.json`: Hauptkomponenten gegen das gedruckte Unterteil geprüft. Auflagekontakte sind zulässig; keine Volumenkollision über 0,05 mm³ festgestellt. Keine vollständige Prüfung sämtlicher Leitungen, Scheiben oder realer Toleranzen.
- `translation_checks.json`: Szenenumfang und Nachweis unveränderter Netzgeometrie bei der Übersetzung.
- `parameters.json`: Maßübersicht, kein steuerndes Konfigurationsformat.
- `localization_de.json` und `localize_blender.py`: deutsche Beschriftungen und Übertragung der TinyML-Szenen.

Technische Kontaktbezeichnungen, Produktnummern, API-Bezeichner, Objekt-IDs, JSON-Schlüssel und die vorhandenen STL-Dateinamen bleiben stabil. Deutsche Texte stehen in Dokumenten, Szenennamen, Beschriftungen und erläuternden Metadaten. Die Geometrie und die STL-Dateien wurden bei der Übersetzung nicht geändert.

## Änderungen gegenüber der ursprünglichen Teileliste

- Pololu S13V10F5 statt MT3608: feste 5 V und kleinere Bauform. Der MT3608 ist separat dargestellt und passt nicht ohne Änderung des Unterteils in die Pololu-Aufnahme. Bei BerryBase war Pololu zum Prüfzeitpunkt nicht lieferbar; S13V15F5 ist als Beschaffungsalternative mit Hinweisen zu unterseitigen Bauteilen aufgeführt.
- DPDT E-Switch statt SPDT: ein Pol trennt den Wandlereingang, der zweite trennt den Wandlerausgang von ESP32-VIN. Kontakte 1 und 4 bleiben frei und isoliert; BETRIEB verbindet 2-3 und 5-6. Nummerierung und Schaltzustand mit Durchgangsmessung bestätigen.
- Ergänzt wurden BEC/JST-RCY-Gegenstück, PTC, Kondensator, Isolierung, schmale Kabelbinder, Befestigungsmittel, weiche Polster und zwei Gurte.
- Das Steckbrett bleibt außerhalb des Gehäuses. Ein breiter ESP32 kann seitliche Steckkontakte verdecken. Deshalb ist ein Satz mit M-F und F-F sinnvoll, nicht ausschließlich M-M.

## Vor Druck und Inbetriebnahme

P0.1 bestätigt nicht die reale Funktionsfähigkeit. Die Elektronik wurde nicht beschafft oder vermessen. ESP32-Leiterplatte 52 x 28,5 mm und GY-521-Leiterplatte 22 x 17 mm sind nominal angenommen. TP4056 mit 26 x 17 mm stammt aus der makeroo-Beschreibung; Buchsenhöhe und Buchsenposition müssen am gelieferten Teil gemessen werden. Ein anderes Lademodul kann neue Auflagen und einen anderen USB-Ausschnitt erfordern. Klemmen dürfen ausschließlich freie Platinenränder belasten. ESP32-Stifte unter der Leiterplatte dürfen höchstens 5 mm überstehen, sonst reicht der Abstand zum Boden nicht. Leitungen nicht über scharfe Stiftenden führen.

Pichler C9226: Akkubeutel 54 x 29 x 11 mm, ohne das Volumen des herausgeführten Steckers und der Leitungen. Das Akkufach hat keinen starren Niederhalter über dem Beutel; bis zum Deckel verbleiben etwa 11,3 mm. Eine weiche Unterlage und ein locker sitzendes Band halten den Akku ohne Verspannung. Ein aufgeblähter Akku ist kein zulässiger Betriebszustand. Der PTC ersetzt weder einen Batterieschutz noch eine sofort ansprechende Sicherung. Das kurze Akku-Leitungsstück vor dem PTC bleibt gegen äußeren Kurzschluss ungeschützt.

Die dargestellten Leitungen folgen benannten Netzen. Physische Kontaktpositionen sind vereinfacht. Beim Löten gelten die Beschriftungen der tatsächlich gelieferten Platinen und die Schaltung im PDF. B- und OUT- nicht überbrücken. GY-521 an ESP32-3V3 versorgen; SCL an GPIO22, SDA an GPIO21, AD0 an GND. Reale Sensorachsen prüfen; die Gehäuseachsen allein bestätigen nicht die Sensororientierung einer konkreten Platine.

| Betriebsart | SW1 | ESP32-USB | Lade-USB |
| --- | --- | --- | --- |
| Akkubetrieb | BETRIEB | getrennt | getrennt |
| Programmieren / Datenerfassung | AUS/USB | angeschlossen | getrennt |
| Laden | AUS/USB | getrennt | angeschlossen |

Beide USB-Anschlüsse nicht gleichzeitig verwenden. Gleichzeitiger Betrieb und Ladung erfordern eine andere Schaltung mit Lastversorgungsmanagement. Vor dem ersten Laden den zulässigen Ladestrom bei Pichler erfragen. Der Zielwert 0,5 A ist noch nicht vom Akkuhersteller bestätigt; die werksseitigen 1 A dürfen nicht ungeprüft übernommen werden. RPROG anhand der tatsächlichen IC-Kennzeichnung und des passenden Datenblatts auswählen; Baugröße prüfen und Ladestrom messen. Nur ausgeschaltet und vom Arm abgenommen auf dem Tisch laden. Temperatur, Versorgung unter Last, Verhalten bei niedrigem Ladezustand und Funkverbindung am Arm müssen praktisch geprüft werden.

## Erneute Erzeugung

In einer leeren Blender-Datei zuerst `build_mockup.py`, danach `finish_mockup.py` im Texteditor ausführen. Der erste Erzeuger entfernt keine bestehenden Benutzerszenen; der zweite aktualisiert die von ihm verwendeten Szenen mit den Präfixen `02 |` bis `05 |`. Den zweiten Erzeuger nicht in einer fremden Datei mit gleichnamigen Szenen ausführen. Die Python-Quellen enthalten die Maße; Änderungen müssen zwischen den betroffenen Aufnahmen abgestimmt werden. `parameters.json` wird nicht automatisch als Eingabe gelesen.

Für die deutsche Ausgabe der fertigen Datei anschließend `localize_blender.py` ausführen. Es lädt beziehungsweise verwendet ausschließlich die fünf TinyML-Szenen, übersetzt Texte, rendert die Ansichten neu und schreibt nur deren Datenabhängigkeiten. Andere geöffnete Projekte werden nicht in die deutsche Datei gespeichert. `build_report.py` läuft mit normalem Python, ReportLab und den Arial-Schriften von Windows. Die Datenquelle ist `content_de.json`.

Vorgeschlagene Commit-Nachricht für den Projekteigentümer: `Translate TinyML enclosure package into German and move it to docs`

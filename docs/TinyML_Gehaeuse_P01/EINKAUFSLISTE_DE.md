# Einkaufsliste TinyML - verständlich und nach Bedarf sortiert

Die bebilderte Version ist [EINKAUFSLISTE_VISUELL_DE.pdf](output/pdf/EINKAUFSLISTE_VISUELL_DE.pdf).

**Bestellregel:** Hauptteile 01-06 und fehlendes Material 07-13 beschaffen. Nr. 09 gehört zum Prüfaufbau. Vorhandene Teile nicht doppelt kaufen. Nr. 14 zunächst zu Hause ausmessen. Nr. 15 zurückstellen, Nr. 16 optional als Reserve, Nr. 17 nicht separat kaufen.

**Was bedeutete Laborbestand prüfen?** Die Sache wird gebraucht; falls sie zu Hause oder in der Uni-Werkstatt vorhanden ist, braucht ihr sie nicht nochmals zu kaufen. Wenn nichts vorhanden ist, die angegebene Menge beschaffen. Das war kein Hinweis auf eine technische Unverträglichkeit.

**Gurte:** Gewählt sind 500 mm Länge x 20 mm Breite, also 50 x 2 cm. Zwei Gurte werden verwendet; der Shopbeutel enthält fünf. Die Länge wird über Öse und Klettverschluss eingestellt, nicht durch Dehnen.

Ein Hauptteil und seine Alternative werden nicht gemeinsam benötigt. Preise und Bestand jeweils im Shop prüfen.

## 1. Hauptteile: Steuerung und Akku

Diese drei Bauteile gehören zur geplanten tragbaren Baugruppe.

### 01 - ESP32 - die Steuerplatine

**Status:** FÜR DIE HAUPTVARIANTE  
**Menge:** 1 Stück

Führt euer Programm und das TinyML-Modell aus.

Ausgewählt: NodeMCU ESP-WROOM-32 mit 30 Pins. Vorhandene Platine verwenden; 38 Pins passen nicht automatisch.

[Produkt / Bezugsquelle](https://www.roboter-bausatz.de/p/esp32-nodemcu-entwicklungsboard-esp-wroom-32)

### 02 - MPU6050 / GY-521 - der Bewegungssensor

**Status:** FÜR DIE HAUPTVARIANTE  
**Menge:** 1 Stück

Misst die Bewegungen eures Arms.

Ausgewählt: GY-521. Die tatsächlich gelieferte Platine vor dem Gehäusedruck vermessen.

[Produkt / Bezugsquelle](https://eckstein-shop.de/GY-521GyroskopAccelerometer6DOF3-AchsenIMUModulMPU-6050fC3BCrArduinoRaspberryPi)

### 03 - LiPo-Akku - die Batterie

**Status:** FÜR DIE HAUPTVARIANTE  
**Menge:** 1 Stück

Versorgt das Gerät ohne USB-Kabel.

Gewählt: FliteZone C9226, 3,7 V / 1000 mAh. Händler Shamrock nennt 1 A maximalen Ladestrom; kein modellspezifisches Herstellerdatenblatt gefunden.

[Produkt / Bezugsquelle](https://pichler.de/LiPo-Akku-FliteZone-1000-37V-BEC-JST)

## 2. Hauptteile: Laden und Einschalten

Je Funktion genau ein Bauteil wählen. Alternativen stehen erst am Ende.

### 04 - TP4056 mit Schutz - die Ladeplatine

**Status:** FÜR DIE HAUPTVARIANTE  
**Menge:** 1 Modul

Lädt den Akku über USB. Die gewählte Ausführung enthält zusätzlich Akkuschutz.

Gewählt: makeroo USB-C, B+/B-/OUT+/OUT-, Ladestrom 1 A. Kein zusätzlicher RPROG nötig. Strom und Erwärmung nach Erhalt prüfen; nur ausgeschaltet laden.

[Produkt / Bezugsquelle](https://makeroo.de/products/3er-set-tp4056-5v-1a-usb-c-lademodul-18650-lithium-akkuladeboard-mit-schutzschaltung)

### 05 - Pololu S13V10F5 - der 5-V-Wandler

**Status:** FÜR DIE HAUPTVARIANTE  
**Menge:** 1 Modul

Macht aus der Akkuspannung die für den Aufbau vorgesehenen 5 V.

Diese Version ist im Gehäuse eingeplant. Ersetzt den ursprünglichen MT3608; beide werden nicht zusammen benötigt. Lieferbarkeit prüfen.

[Produkt / Bezugsquelle](https://www.berrybase.de/pololu-s13v10f5-5v-1a-step-up-step-down-converter)

### 06 - DPDT-Kippschalter - Ein/Aus

**Status:** FÜR DIE HAUPTVARIANTE  
**Menge:** 1 Stück

Unterbricht gleichzeitig zwei Stromverbindungen.

Ausgewählt: E-Switch 100DP1T1B1M1QEH. Der ursprüngliche SPDT mit drei Anschlüssen ersetzt ihn in dieser Schaltung nicht direkt.

[Produkt / Bezugsquelle](https://www.digikey.de/de/products/detail/e-switch/100DP1T1B1M1QEH/378867)

## 3. Verbindungen und Isolierung

Diese Materialien werden gebraucht. Vorhandenes verwenden, Fehlendes kaufen.

### 07 - BEC/JST-RCY-Gegenstück

**Status:** BENÖTIGT: NUR FEHLENDES KAUFEN  
**Menge:** 1 passendes Kabel

Damit lässt sich der Akku an die restliche Schaltung anschließen.

Zur roten Akku-Steckverbindung passend auswählen. Nicht mit JST-PH verwechseln; Polarität prüfen.

[Produkt / Bezugsquelle](https://www.voltmaster.de/D-POWER-am9012b-bec-jst-steckerkabel)

### 08 - Flexible Litze - Kabel zum Löten

**Status:** BENÖTIGT: NUR FEHLENDES KAUFEN  
**Menge:** Rot + Schwarz, je ca. 0,5 m

Verbindet die Platinen in der tragbaren Baugruppe.

Für die Versorgung ist 0,25 mm² vorgesehen. Weitere dünne Litzen für den Sensor; nach der realen Anordnung ablängen.

[Produkt / Bezugsquelle](https://www.tubetown.net/ttstore/de/bauteile-10662/kabel-leitungen/silikon-leitungen/)

### 09 - Dupont-Jumperkabel

**Status:** NUR FÜR DEN PRÜFAUFBAU  
**Menge:** 1 kleiner gemischter Satz

Zum ersten Verbinden und Testen auf dem Tisch.

M-F und F-F mitnehmen, nicht nur M-M. Für den fertig getragenen Aufbau sind gelötete Verbindungen vorgesehen.

[Produkt / Bezugsquelle](https://www.berrybase.de/40pin-jumper-dupont-kabel-set-je-1x-f-f-m-m-f-m-20cm)

### 10 - Schrumpfschlauch und Isolierband

**Status:** BENÖTIGT: NUR FEHLENDES KAUFEN  
**Menge:** Kleine Restmengen reichen

Deckt offene Lötstellen und Anschlüsse ab.

Schrumpfschlauch für einzelne Anschlüsse; Polyimidband für flächige Isolation. Keine 100er-Packung oder vier neuen Rollen nötig.

[Produkt / Bezugsquelle](https://www.berrybase.de/schrumpfschlauch-set-100-teilig-schwarz)

## 4. Befestigung am Gehäuse und Arm

Die Mengen beziehen sich auf das vorhandene Gehäusemodell.

### 11 - Schrauben und Muttern

**Status:** BENÖTIGT: NUR FEHLENDES KAUFEN  
**Menge:** Je 4: M2,5 x 8 + Mutter; M3 x 16 + Mutter

Halten Platinenklemmen und Deckel fest.

M2,5-Mutter: SW5, Höhe 2 mm. M3-Mutter: SW5,5, Höhe 2,4 mm. M3-Schrauben ohne Senkkopf. Einzelteile aus dem Labor reichen.

[Produkt / Bezugsquelle](https://www.berrybase.de/en/screw-head-cylinder-m2.5x8)

### 12 - Klettgurte für den Unterarm

**Status:** KAUFEN: 500 x 20 MM  
**Menge:** 2 Gurte; Shop: 1 Packung mit 5 Stück

Je 500 mm lang x 20 mm breit = 50 x 2 cm.

Gewählt: ChiliTec 22936. Umfang über Öse und Klett einstellen; nicht als dehnbar einplanen. 20 mm ist die Breite. Endgültige Passung am Arm prüfen.

[Produkt / Bezugsquelle](https://www.pollin.de/p/chilitec-klettband-set-mit-oese-50x2-cm-schwarz-5-stueck-512500)

### 13 - Weiche, nichtleitende Polsterung

**Status:** BENÖTIGT: NUR FEHLENDES KAUFEN  
**Menge:** 104 x 77 x 2 mm + Akkupolster

Macht die Auflage am Arm weicher und polstert den Akku.

Ein kleines Reststück genügt. Akkupolster im Modell 1,2 mm dick. Kein Material verwenden, das elektrisch leitet.

[Produkt / Bezugsquelle](https://www.technirub.de/zellgummiplatte-2-mm-dick-selbstklebend-neopren.html)

### 14 - Sehr schmale Kabelbinder

**Status:** VORHANDENE BINDER AUSMESSEN  
**Menge:** 6-10 Stück; zuerst vorhandene verwenden

Halten Leitungen und die kleinen Stromversorgungsplatinen fest.

Aktuelles Modell: Kanäle 1,8 x 1,2 mm, vorgesehen sind Binder ca. 1,6 x 71 mm. Breitere vorhandene Binder brauchen geänderte Kanäle; noch keine Packung bestellen.

[Produkt / Bezugsquelle](https://www.bay-tec.de/bay-tec-shop20/Kabel-Stecker-Zubehoer/Befestigungen-Klettb-Velcro/Kabelbinder-Subminiatur-1-6-mm-x-71mm-schwarz-100-stk%3A%3A11916.html)

## 5. Zusatzteile: klare Kaufentscheidung

Nr. 15 zurückstellen. Nr. 16 nur als Reserve. Nr. 17 nicht zusätzlich kaufen.

### 15 - PTC - zusätzliche Schutzkomponente

**Status:** VORERST NICHT KAUFEN  
**Menge:** Vorerst 0 Stück bestellen

Zusätzliche Strombegrenzung; endgültige Auslegung noch offen.

RUEF110 (1,1 A Haltestrom / 2,2 A Auslösestrom) ist nur ein Entwurfskandidat. Nach Messung von Betriebsstrom und Erwärmung festlegen. Schutz und Schaltung bleiben vor Betrieb zu prüfen.

[Produkt / Bezugsquelle](https://www.reichelt.de/de/de/shop/produkt/rueckstellende_sicherungen_2_2_a-242408)

### 16 - Kondensator - zusätzlicher Strompuffer

**Status:** OPTIONAL: RESERVE FÜR DEN TEST  
**Menge:** Optional: 1 Stück; Shop verkauft 20 Stück

Reserve für den Versorgungstest; kein pauschal notwendiges Hauptteil.

Gewählt als Reserve: 220 µF / 10 V, 5 x 11 mm. Bei Bedarf mitbestellen oder 1 Stück aus dem Labor nehmen. Einbau und Wirkung beim Test prüfen; Polarität beachten.

[Produkt / Bezugsquelle](https://www.roboter-bausatz.de/p/20x-elko-elektrolytkondensator-10v-220uf-5x11mm-radial)

### 17 - RPROG - bereits auf der Ladeplatine

**Status:** NICHT ZUSÄTZLICH KAUFEN  
**Menge:** 0 zusätzliche Widerstände

Der vorhandene Widerstand stellt den Ladestrom ein.

Entscheidung: TP4056 mit werksseitig 1 A verwenden; RPROG bleibt unverändert. 2,4 kOhm nicht bestellen. Nur bei späterer Änderung des Ladestroms neu auswählen.

[Produkt / Bezugsquelle](https://makeroo.de/products/3er-set-tp4056-5v-1a-usb-c-lademodul-18650-lithium-akkuladeboard-mit-schutzschaltung)

## Aus dem FabLab / vorhandene Ausstattung

- Breadboard mit 400 Kontakten und Dupont-Kabel: Prüfaufbau auf dem Tisch, nicht zusätzlich im tragbaren Gehäuse. Ein vorhandenes Breadboard verwenden.
- USB-A-auf-Micro-USB-Datenkabel für den ESP32; USB-A-auf-USB-C-Kabel und 5-V-Quelle ab 1 A zum Laden. Falls vorhanden, nichts nachbestellen.
- Lötkolben, Lot, Flussmittel, Multimeter, Messschieber und PETG: gemeinsam im Labor nutzen.
- Gehäuse drucken: Base x1, Lid x1, EdgeClamp x4; zunächst FitCoupon x1.

## Weitere Links zu zusammengefassten Materialien

- [Polyimidband](https://www.berrybase.de/hochtemperatur-polyimid-klebeband-set-4er-pack) - Ergänzung zur Isolation, kleine Restmenge genügt.
- [M2,5-Muttern](https://www.normreich.de/1x-Sechskantmutter-M25-DIN-934-A2) - 4 Stück.
- [M3-x-16-Schrauben](https://www.reichelt.de/de/de/shop/produkt/pan_head_schrauben_edelstahl_a2_pzd_m3_16mm_100_stueck-72630) - 4 Stück.
- [M3-Muttern](https://www.obi.de/p/6569826/lux-tools-sechskantmutter-m3-verzinkt-100-stueck) - 4 Stück.

## Ursprüngliche Teile aus der ersten Liste

Der MT3608 bleibt eine mögliche spätere Wandlerlösung, ist aber kein direkter mechanischer Ersatz in diesem Gehäuse: Regelung auf 5 V, Versorgungstest und neue Halterung wären nötig. Der ursprüngliche SPDT-Schalter ist kein direkter Ersatz für den vorgesehenen DPDT. Deshalb stehen beide nicht als freigegebene Ersatzkäufe in der Liste.

Gewählte Ladeauslegung: C9226 + geschützte TP4056-Platine mit 1 A; kein separater RPROG-Kauf. [Shamrock nennt für C9226 maximal 1 A](https://shamrock-modelbouw.nl/FliteZone-3.7-Volt-1000mAh-LiPo-Accu-JST-BEC/C9226); dies ist eine Händlerangabe, kein modellspezifisches Herstellerdatenblatt. Ladestrom und Erwärmung am realen Modul prüfen. Nur ausgeschaltet laden. PTC-Auslegung noch offen. Gehäuse einschließlich Akkuhalterung erst nach Vermessung und Passungsprobe fertigstellen. Die Liste belegt keine praktisch getestete Funktion.

## 6. Alternativen - nur als Ersatz

Eine Alternative ersetzt den genannten Hauptartikel. Nicht zusätzlich bestellen.

### A1 - Andere TP4056-Bezugsquelle

**Status:** ERSATZ FÜR TEIL 04  
**Menge:** Ersetzt Teil 04

KP02011-C von komputer.de erfüllt dieselbe vorgesehene Ladefunktion.

Nur wählen, wenn das Hauptmodul nicht verwendet wird. Abmessungen, Schutzschaltung und Ladestrom prüfen; Halterung und USB-Ausschnitt gegebenenfalls ändern.

[Produkt / Bezugsquelle](https://www.komputer.de/zen/index.php?language=de&main_page=product_info&products_id=622)

### A2 - Pololu S13V15F5

**Status:** ERSATZ FÜR TEIL 05  
**Menge:** Ersetzt Teil 05

Alternative 5-V-Wandlerplatine zur Beschaffung.

Nicht beide Pololu-Module bestellen. Gleicher Leiterplattenumriss, aber höhere beziehungsweise andere Bauteile: Auflageflächen und Freiraum prüfen.

[Produkt / Bezugsquelle](https://botland.de/aufwarts-abwartswandler/21021-s13v15f5-aufwarts-abwartswandler-5-v-15-a-pololu-4084.html)

### A3 - Kürzere Klettgurte: 300 x 20 mm

**Status:** ERSATZ FÜR TEIL 12  
**Menge:** 2 Gurte statt der 500-mm-Gurte von Teil 12

Nur wählen, wenn die kürzere Länge nachweislich reicht.

300 mm = 30 cm Länge; Breite weiterhin 20 mm = 2 cm. Arm, Gehäuse und Klettüberlappung berücksichtigen. Nicht zusätzlich zu Teil 12 kaufen.

[Produkt / Bezugsquelle](https://www.reichelt.de/de/de/shop/produkt/klettband_mit_schlinge_300_x_20_mm_blau-43258)


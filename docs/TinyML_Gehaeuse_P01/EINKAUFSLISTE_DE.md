# Einkaufsliste TinyML - verständlich und nach Bedarf sortiert

Die bebilderte Version ist [EINKAUFSLISTE_VISUELL_DE.pdf](output/pdf/EINKAUFSLISTE_VISUELL_DE.pdf).

**Nicht alles auf einmal bestellen.** Bereits vorhandene Teile zählen mit. Ein Hauptteil und seine Alternative werden nicht gemeinsam benötigt. Preise und Bestand jeweils im Shop prüfen.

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

**Status:** VOR BESTELLUNG LADUNG KLÄREN  
**Menge:** 1 Stück

Versorgt das Gerät ohne USB-Kabel.

Ausgewählt: FliteZone C9226, 3,7 V / 1000 mAh. Zulässigen Ladestrom beim Hersteller bestätigen lassen.

[Produkt / Bezugsquelle](https://pichler.de/LiPo-Akku-FliteZone-1000-37V-BEC-JST)

## 2. Hauptteile: Laden und Einschalten

Je Funktion genau ein Bauteil wählen. Alternativen stehen erst am Ende.

### 04 - TP4056 mit Schutz - die Ladeplatine

**Status:** VOR BESTELLUNG LADUNG KLÄREN  
**Menge:** 1 Modul

Lädt den Akku über USB. Die gewählte Ausführung enthält zusätzlich Akkuschutz.

Ausgewählt: makeroo USB-C, mit B+/B-/OUT+/OUT-. Werkseinstellung 1 A nicht ungeprüft für diesen Akku übernehmen.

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

Zuerst im FabLab nachsehen. Nur fehlendes Material beschaffen.

### 07 - BEC/JST-RCY-Gegenstück

**Status:** LABORBESTAND PRÜFEN  
**Menge:** 1 passendes Kabel

Damit lässt sich der Akku an die restliche Schaltung anschließen.

Zur roten Akku-Steckverbindung passend auswählen. Nicht mit JST-PH verwechseln; Polarität prüfen.

[Produkt / Bezugsquelle](https://www.voltmaster.de/D-POWER-am9012b-bec-jst-steckerkabel)

### 08 - Flexible Litze - Kabel zum Löten

**Status:** LABORBESTAND PRÜFEN  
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

**Status:** LABORBESTAND PRÜFEN  
**Menge:** Kleine Restmengen reichen

Deckt offene Lötstellen und Anschlüsse ab.

Schrumpfschlauch für einzelne Anschlüsse; Polyimidband für flächige Isolation. Keine 100er-Packung oder vier neuen Rollen nötig.

[Produkt / Bezugsquelle](https://www.berrybase.de/schrumpfschlauch-set-100-teilig-schwarz)

## 4. Befestigung am Gehäuse und Arm

Die Mengen beziehen sich auf das vorhandene Gehäusemodell.

### 11 - Schrauben und Muttern

**Status:** LABORBESTAND PRÜFEN  
**Menge:** Je 4: M2,5 x 8 + Mutter; M3 x 16 + Mutter

Halten Platinenklemmen und Deckel fest.

M2,5-Mutter: SW5, Höhe 2 mm. M3-Mutter: SW5,5, Höhe 2,4 mm. M3-Schrauben ohne Senkkopf. Einzelteile aus dem Labor reichen.

[Produkt / Bezugsquelle](https://www.berrybase.de/en/screw-head-cylinder-m2.5x8)

### 12 - Klettgurte für den Unterarm

**Status:** LÄNGE VORHER MESSEN  
**Menge:** 2 Gurte, 20 mm breit

Befestigen das Gehäuse am Arm.

Die Länge erst nach dem Armumfang wählen: 300 oder 500 mm. Zwei passende Gurte insgesamt, nicht beide Längen kaufen.

[Produkt / Bezugsquelle](https://www.reichelt.de/de/de/shop/produkt/klettband_mit_schlinge_300_x_20_mm_blau-43258)

### 13 - Weiche, nichtleitende Polsterung

**Status:** LABORBESTAND PRÜFEN  
**Menge:** 104 x 77 x 2 mm + Akkupolster

Macht die Auflage am Arm weicher und polstert den Akku.

Ein kleines Reststück genügt. Akkupolster im Modell 1,2 mm dick. Kein Material verwenden, das elektrisch leitet.

[Produkt / Bezugsquelle](https://www.technirub.de/zellgummiplatte-2-mm-dick-selbstklebend-neopren.html)

### 14 - Sehr schmale Kabelbinder

**Status:** PASSENDE BREITE PRÜFEN  
**Menge:** 6-10 Stück, etwa 1,6 x 71 mm

Halten Leitungen und die kleinen Stromversorgungsplatinen fest.

Die Modellkanäle sind 1,8 x 1,2 mm. Übliche 2,5-mm-Kabelbinder passen nicht. Keine ganze 100er-Packung erforderlich.

[Produkt / Bezugsquelle](https://www.bay-tec.de/bay-tec-shop20/Kabel-Stecker-Zubehoer/Befestigungen-Klettb-Velcro/Kabelbinder-Subminiatur-1-6-mm-x-71mm-schwarz-100-stk%3A%3A11916.html)

## 5. Erst prüfen, dann festlegen

Im Entwurf vorgesehen oder bedingt erforderlich: kein ungeprüfter Einkaufsauftrag.

### 15 - PTC - zusätzliche Schutzkomponente

**Status:** VOR KAUF TECHNISCH PRÜFEN  
**Menge:** 1, nach Freigabe der Auslegung

Begrenzt bei starkem Überstrom durch Erwärmung den Strom.

Im Entwurf: RUEF110, 1,1 A Haltestrom. Der Hardware-Verantwortliche muss Einschaltstrom und Temperaturabhängigkeit prüfen. Kein Ersatz für den Akkuschutz.

[Produkt / Bezugsquelle](https://www.reichelt.de/de/de/shop/produkt/rueckstellende_sicherungen_2_2_a-242408)

### 16 - Kondensator - zusätzlicher Strompuffer

**Status:** VOR KAUF TECHNISCH PRÜFEN  
**Menge:** 1, nach Prüfung der Versorgung

Hilft, kurze Schwankungen der Versorgung abzufangen.

Im Entwurf: 220 µF / 10 V, 5 x 11 mm. Bedarf und Befestigung beim Lasttest prüfen. Die verlinkte Seite ist ein Datenblatt, kein bestätigtes Verkaufsangebot.

[Produkt / Bezugsquelle](https://www.roboter-bausatz.de/datasheet/RBS18435.pdf)

### 17 - RPROG - Widerstand auf der Ladeplatine

**Status:** NOCH NICHT FESTGELEGT  
**Menge:** Nur falls zur Anpassung erforderlich

Bestimmt den Ladestrom der Ladeplatine.

Noch keinen konkreten Wert bestellen. Erst Akku-Ladestrom und tatsächlich gelieferten Lade-IC klären. 2,4 kOhm aus der alten Liste war nur ein Beispiel, keine allgemeine Vorgabe.

[Produkt / Bezugsquelle](https://www.tme.eu/de/details/crcw06032k40fk/smd-widerstaende/vishay/crcw06032k40fkea/)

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

Vor der Bestellung klärt der Hardware-Verantwortliche insbesondere Akku-Ladestrom, Ladeplatinen-Ausführung und reale Platinenabmessungen. Die Liste ist eine verständliche Beschaffungsgrundlage, kein Nachweis eines getesteten Geräts.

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

### A3 - Klettgurte mit 500 mm Länge

**Status:** ERSATZ FÜR DIE KÜRZEREN GURTE  
**Menge:** Ersetzen die 300-mm-Ausführung von Teil 12

Längere Gurte, falls die kürzere Ausführung am Arm nicht reicht.

Im verlinkten Shop ausdrücklich 500 x 20 mm auswählen. Auch hier insgesamt nur zwei Gurte.

[Produkt / Bezugsquelle](https://www.gokarli.de/Klettband-mit-Oese-5er-Pack-Schwarz-Kabelbinder-Tragkraft-von-15-Kg-300-x-20-mm)


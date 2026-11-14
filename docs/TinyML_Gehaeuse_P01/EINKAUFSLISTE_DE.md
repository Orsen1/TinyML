# Beschaffung ESP32 TinyML P0.1

Produktseitenstand: 14.11.2026. Preise inkl. MwSt., ohne Versand. Keine Bestellung ausgelöst. Angaben zur Lieferbarkeit können sich ändern.

## Hauptkomponenten und Alternativen

### B01 ESP32 NodeMCU ESP-WROOM-32, 30-polig

[RBS12259 beibehalten](https://www.roboter-bausatz.de/p/esp32-nodemcu-entwicklungsboard-esp-wroom-32) - 1; 5,95 €. Als lieferbar in 1-3 Tagen angegeben.

Im Modell: Leiterplatte 52 x 28,5 mm. Annahme, da keine mechanische Zeichnung vorliegt. Die 38-polige Version ist kein direkter Ersatz für dieses Gehäuse.

### B02 GY-521 / MPU6050

[Ausgewähltes Modul beibehalten](https://eckstein-shop.de/GY-521GyroskopAccelerometer6DOF3-AchsenIMUModulMPU-6050fC3BCrArduinoRaspberryPi) - 1; 9,98 €. Lieferbarkeit für Deutschland nicht bestätigt.

Nennmaß im Modell: 22 x 17 mm. Modulversorgung 3,3 V; I2C-Pegel höchstens 3,3 V. Regler und Pull-up-Widerstände des tatsächlich gelieferten Moduls prüfen.

### B03 TP4056 USB-C mit DW01 und Schutz-MOSFETs

[Ursprüngliches makeroo-Modul verwenden, falls vorhanden](https://makeroo.de/products/3er-set-tp4056-5v-1a-usb-c-lademodul-18650-lithium-akkuladeboard-mit-schutzschaltung) - 1; 1,79 € / 3er-Set. makeroo: ausverkauft.

CAD-Modell für 26 x 17 mm laut makeroo. Der voreingestellte Ladestrom von 1 A ist für den ausgewählten Akku nicht als zulässig bestätigt.

### A03 TP4056 USB-C, KP02011-C

[Alternative Bezugsquelle in Deutschland](https://www.komputer.de/zen/index.php?language=de&main_page=product_info&products_id=622) - anstelle B03; 0,20 €. komputer.de: 63 Stück auf der Produktseite.

Funktionaler Ersatz mit B+/B-/OUT+/OUT-. Abmessungen nicht bestätigt: vor dem Kauf erfragen und anschließend Halterung sowie USB-Ausschnitt anpassen. Keine bestätigte mechanische Austauschbarkeit.

### B04 Pololu S13V10F5, feste Ausgangsspannung 5 V

[Als Ersatz für MT3608 empfohlen](https://www.berrybase.de/pololu-s13v10f5-5v-1a-step-up-step-down-converter) - 1; 9,95 € / 11,84 €. BerryBase nicht lieferbar; Eckstein-Lieferung klären.

12,1 x 8,9 x 4,2 mm, ohne Einstellpotentiometer. Erreichbarer Ausgangsstrom abhängig von Eingangsspannung und Kühlung. Kein Verpolungsschutz.

### A04 Pololu S13V15F5, Artikel 4084

[Beschaffungsalternative mit gleichem Leiterplattenumriss](https://botland.de/aufwarts-abwartswandler/21021-s13v15f5-aufwarts-abwartswandler-5-v-15-a-pololu-4084.html) - anstelle B04; 9,90 €. Botland.de: bestellbar, Versand 24 h angegeben.

12,1 x 8,9 mm; höhere Bauteile, Gesamthöhe bis etwa 5,5 mm. Unterseitige Bauteile und Auflagen prüfen. Botland ist ein polnischer Händler mit deutscher Shopversion.

### B05 FliteZone C9226, LiPo 1S 1000 mAh

[Ausgewählten Akku beibehalten](https://pichler.de/LiPo-Akku-FliteZone-1000-37V-BEC-JST) - 1; 8,95 €. Pichler: auf Lager.

54 x 29 x 11 mm, 26 g einschließlich Kabeln, BEC/JST-Anschluss. Zulässiger Ladestrom in der Produktbeschreibung nicht angegeben: vor dem ersten Laden beim Hersteller erfragen.

### B08 E-Switch 100DP1T1B1M1QEH, DPDT ON-ON

[Ursprünglichen SPDT-Schalter ersetzen](https://www.digikey.de/de/products/detail/e-switch/100DP1T1B1M1QEH/378867) - 1; 4,81 € inkl. MwSt.. DigiKey.de: 6725 Stück.

Zwei Pole unterbrechen die Plusleitung vor und nach dem Spannungswandler. 5 A bei 28 VDC. Einbaudurchmesser 6,35 mm; Druckbohrung 6,5 mm. DigiKey ist ein internationaler Distributor mit deutscher Shopversion.

## Zusätzlich erforderliche Teile

- [Passendes BEC/JST-RCY-Gegenstück mit Kabeln](https://www.voltmaster.de/D-POWER-am9012b-bec-jst-steckerkabel) - 1 Satz; 1,90 € je Kabel. Gegenstück anhand von Foto und Kontakten des Akkus auswählen; Händler verwenden Stecker/Buchse teilweise unterschiedlich. Nicht JST-PH. Polarität mit Multimeter prüfen.
- [Littelfuse RUEF110, rückstellender PTC](https://www.reichelt.de/de/de/shop/produkt/rueckstellende_sicherungen_2_2_a-242408) - 1; ca. 0,52 € inkl. MwSt.. Haltestrom 1,1 A, Auslösestrom 2,2 A; keine sofort auslösende Sicherung. In die Akku-Plusleitung direkt hinter das BEC-Gegenstück setzen. Wärme vom LiPo fernhalten und Einschaltimpulse prüfen.
- [220 µF / 10 V, radial, 5 x 11 mm](https://www.roboter-bausatz.de/datasheet/RBS18435.pdf) - 1; Preis erfragen. Zusätzlicher Puffer zwischen VIN und GND des ESP32; Anschlüsse isolieren und mechanisch entlasten. Link zur Spezifikation RBS18435. Preis und Bestand nicht bestätigt; ein passendes Laborteil genügt.
- [Silikonlitze 0,25 mm², rot und schwarz](https://www.tubetown.net/ttstore/de/bauteile-10662/kabel-leitungen/silikon-leitungen/) - je 0,5 m; 2,35 € / 5 m je Farbe. Für die Stromversorgung; kurze Leitungen mit Wartungsschleife vorsehen. Für I2C reicht flexible Litze mit 0,14 mm². Längen an der tatsächlichen Baugruppe bestimmen.
- [Dupont F-F / M-F / M-M, 20 cm](https://www.berrybase.de/40pin-jumper-dupont-kabel-set-je-1x-f-f-m-m-f-m-20cm) - 1 Satz für den Prüfaufbau; 4,90 €. Ersetzt die Beschaffung ausschließlich männlicher Jumperkabel. Im tragbaren Gerät gelötete und isolierte Verbindungen verwenden. Das 400-Kontakt-Steckbrett mit 83 x 55 mm bleibt außerhalb des Gehäuses.
- [Schrumpfschlauch-Set, 100-teilig](https://www.berrybase.de/schrumpfschlauch-set-100-teilig-schwarz) - 1 Satz; Produktseite prüfen. Alle einzelnen Leistungsanschlüsse, unbenutzten Schalterkontakte und Kondensatoranschlüsse isolieren.
- [Polyimid-Klebeband, 4 Rollen](https://www.berrybase.de/hochtemperatur-polyimid-klebeband-set-4er-pack) - 1 Satz oder Laborbestand; 9,90 €. Zur Isolation und als locker sitzendes Halteband für den Akku. Den LiPo nicht verspannen und die Wärmeabgabe der Ladeplatine nicht verdecken.
- [Klettgurte, 20 mm breit, mit Schlaufe](https://www.reichelt.de/de/de/shop/produkt/klettband_mit_schlinge_300_x_20_mm_blau-43258) - 2, Länge an den Arm anpassen; 0,99 € je 300-mm-Gurt. 300 mm reichen nicht für jeden Arm. Umfang messen und 50-70 mm Überlappung einplanen. Falls nötig 500 mm wählen. Gehäuseschlitze: 22 x 3,4 mm.
- [Klettgurte 500 x 20 mm, Alternative](https://www.gokarli.de/Klettband-mit-Oese-5er-Pack-Schwarz-Kabelbinder-Tragkraft-von-15-Kg-300-x-20-mm) - anstelle der 300-mm-Gurte; Variante wählen, Preis prüfen. Auf der Produktseite Ausführung 500 x 20 mm wählen und passend kürzen. Die Gurtform im Blender-Modell dient der Veranschaulichung.
- [Weiche, elektrisch nichtleitende Polsterung, 2 mm](https://www.technirub.de/zellgummiplatte-2-mm-dick-selbstklebend-neopren.html) - 104 x 77 mm und Akkupolster; Laborreststück; Preis prüfen. Nur ein kleines Reststück erforderlich; industrielle Meterware lohnt sich hierfür kaum. Auf der Haut möglichst mit Textilbezug. Elektrische Nichtleitfähigkeit prüfen. Akkupolster im Modell: 1,2 mm dick.
- [Zylinderkopfschrauben M2,5 x 8](https://www.berrybase.de/en/screw-head-cylinder-m2.5x8) - 4 und 2 als Reserve; 0,05 € je Stück. Für ESP32- und GY-521-Randklemmen. Passend zu M2,5-Muttern, SW5, Höhe 2 mm. Keine SMD-Bauteile unter den Klemmen belasten.
- [Sechskantmuttern M2,5 DIN 934, SW5, Höhe 2 mm](https://www.normreich.de/1x-Sechskantmutter-M25-DIN-934-A2) - 4 und Reserve; ca. 0,03 € je Stück. Vor dem Einsetzen der Platinen in die Taschen legen. Keine hohen selbstsichernden Muttern verwenden.
- [Linsen-/Rundkopfschrauben M3 x 16 und M3-Muttern](https://www.reichelt.de/de/de/shop/produkt/pan_head_schrauben_edelstahl_a2_pzd_m3_16mm_100_stueck-72630) - 4 und 4; Satzpreis prüfen. Keine Senkkopfschrauben: Deckelbohrungen sind nicht gesenkt. M3-Mutter: SW5,5, Höhe 2,4 mm; im örtlichen Schraubenhandel oder bei OBI erhältlich. Keine große Packung erforderlich.
- [RPROG zur Einstellung des Ladestroms](https://www.tme.eu/de/details/crcw06032k40fk/smd-widerstaende/vishay/crcw06032k40fkea/) - 1 nach Identifikation der Platine; Laborbestand oder Preis prüfen. 2,4 kOhm in 0603 ist nur ein Beispiel für eine passende TP4056-Version. Andere Varianten benötigen eventuell 2,2 kOhm oder eine andere Baugröße. IC identifizieren und Ladestrom messen; nicht ungeprüft austauschen.

Zusätzlich 6-10 [Subminiatur-Kabelbinder 1,6 x 71 mm](https://www.bay-tec.de/bay-tec-shop20/Kabel-Stecker-Zubehoer/Befestigungen-Klettb-Velcro/Kabelbinder-Subminiatur-1-6-mm-x-71mm-schwarz-100-stk%3A%3A11916.html) - 6,89 € / 100 Stück. Kanalquerschnitt 1,8 x 1,2 mm; übliche 2,5-mm-Kabelbinder passen nicht. [M3-Muttern](https://www.obi.de/p/6569826/lux-tools-sechskantmutter-m3-verzinkt-100-stueck).

Erforderlich: USB-A auf Micro-USB mit Datenübertragung, USB-A auf USB-C, 5-V-Quelle ab 1 A, nichtleitendes PETG, Lot, Flussmittel, Lötkolben, Multimeter und Messschieber. Zuerst Laborbestand prüfen.

Nicht für den gesamten Satz ist die Lieferbarkeit bestätigt: Pololu, die konkrete GY-521-Version, RPROG und einzelne Kleinteile vor dem Kauf abklären. Ersatz-Ladeplatinen erfordern einen mechanischen Abgleich.

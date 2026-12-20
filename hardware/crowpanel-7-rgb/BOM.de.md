# Stückliste für das CrowPanel 7″ mit RGB-Rand

**Ein Gerät · Elecrow DIS08070H V3.0 ohne Acrylgehäuse · Einkauf in Deutschland**

Die Mengen gelten pro Gerät. Bei vorhandener Displayversorgung reichen die Teile für Gehäuse und Beleuchtung. Die Händlersuchen verweisen auf Conrad. Die Links führen zu Beispielartikeln, Varianten oder gekennzeichneten Händlersuchen. Preise und Lieferbarkeit können sich ändern. Die Kombination ist ein Bauvorschlag. Die Passung am echten Panel und der elektrische Aufbau stehen als Praxistest aus.

## Gehäuse und Befestigung

| Menge | Bauteil | Auswahl und Bezugsquelle |
|---|---|---|
| 1 | CrowPanel 7″ Basic, 800 × 480, V3.0 | [Elecrow DIS08070H](https://www.elecrow.com/esp32-display-7-inch-hmi-display-rgb-tft-lcd-touch-screen-support-lvgl.html) · Revision vor Bestellung bestätigen |
| 1 | Displayversorgung, 5 V, mindestens 2 A, mit passendem USB-C-Stecker | [Händlersuche USB-C-Netzteil mit Kabel](https://www.conrad.de/de/search.html?search=USB-C%20Netzteil%205V%203A%20Kabel) · Stecker muss durch 18,6 × 9,3 mm passen |
| je 1 | Rückschale, Frontblende, Standfuß | Schwarzes PETG, vorzugsweise seidenmatt · [Ruhr3D, Farbauswahl](https://ruhr3d.shop/collections/petg-matt-filament) |
| 1 | Leuchtring | Milchig durchscheinendes PETG · [Ruhr3D, PETG Spezial Diffus Opal 1,75 mm](https://ruhr3d.shop/products/petg-spezial-diffus-1-75mm-transparent-1-0kg) |
| 4 | M2,5 × 6, Regelgewinde 0,45 mm | Platine · [DIN 7985 / ISO 7045, Größe auswählen](https://www.schrauben-express.de/8307-metallschrauben-edelstahl-a2-breiter-zylindrischer-flachkopf-pozi-din-7985-iso-7045) |
| 4 | M3 × 8, Regelgewinde 0,5 mm | Frontblende, sichtbare Köpfe auf Wunsch schwarz · [DIN 7985 / ISO 7045, Größe auswählen](https://www.schrauben-express.de/8307-metallschrauben-edelstahl-a2-breiter-zylindrischer-flachkopf-pozi-din-7985-iso-7045) |

Für den Druck je eine Datei aus dem Ordner STL verwenden. Zusätzlich pro Teil der Eckprobe je ein Exemplar aus Passprobe drucken. Den Filamentbedarf inklusive Brim und Stützmaterial im Slicer ablesen.

**Gewinde direkt ins PETG schneiden.** Die vier Platinendome haben Ø 2,1 mm Kernloch und 6 mm Bohrtiefe, die vier Blendendome Ø 2,5 mm und 8,5 mm Bohrtiefe. Die Schrauben greifen nominell 4,4 bzw. 6 mm ein. Linsenköpfe mit ebener Auflage verwenden. Erst an der Eckprobe die gedruckten Durchmesser prüfen und mit kurzem Anschnitt von Hand schneiden. Späne vor Einbau entfernen. Für Einschmelzeinsätze müssten Bohrungen und Wandstärken im CAD an den jeweiligen Einsatz angepasst werden.

## RGB-Band und Versorgung

Der Vorschlag nutzt einen eigenen 5-V-Zweig für die LEDs. Das Panel erhält seine Versorgung über USB-C. Beide Zweige teilen sich GND. Die beiden positiven Ausgänge bleiben getrennt.

| Menge | Bauteil | Auswahl und Bezugsquelle |
|---|---|---|
| 1 m | WS2812B RGB, 5 V, 60 Pixel/m, IP30 | [BTF-Lighting, Variante 3535 mit 4 mm Breite](https://www.btf-lighting.com/de/products/ultra-narrow-ws2812b-addressable-rgbic-led-strip) · Direktimport, Versand nach Deutschland im Shop prüfen |
| 1 | LED-Netzteil 5 V / 2,4 A, 5,5 × 2,1 mm | [BerryBase](https://www.berrybase.de/steckernetzteil-5v-dc-2-4a-12w-hohlstecker-5-5x2-1mm) |
| 1 | Passende DC-Kupplung, 5,5 × 2,1 mm, mindestens 3 A | [Händlersuche](https://www.conrad.de/de/search.html?search=DC%20Kupplung%205%2C5%202%2C1%203A) · Polarität am Netzteil prüfen |
| 1 | HY2.0-4P auf offene Enden, 20 cm | [Funduino](https://funduinoshop.com/bauelemente/kabel/kabeltypen/jst-system/steckkabel-hy2.0-4p-auf-offenes-ende-20cm-grove-kompatibel) · Stecker und Belegung am GPIO_D prüfen |
| 1 | Pegelwandler SN74HCT125N, DIP-14 | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/vierfach-bus-puffergate_3-status-ausgaengen_4_5_5_5_v_dil--3314) · [TI-Datenblatt](https://www.ti.com/product/de-de/SN74HCT125/part-details/SN74HCT125N) |
| 1 | 100 nF, Keramik, ≥ 16 V | [Händlersuche](https://www.conrad.de/de/search.html?search=100%20nF%20Keramik%20radial) · direkt zwischen Pin 14 und 7 |
| 1 | 330 Ω, 0,25 W | [Händlersuche](https://www.conrad.de/de/search.html?search=330%20Ohm%200%2C25%20W%20axial) · vor dem ersten DIN |
| 1 | 1.000 µF, ≥ 10 V, radial | [Händlersuche](https://www.conrad.de/de/search.html?search=Elko%201000%20%C2%B5F%2010V%20radial) · gepolt zwischen +5 V und GND am LED-Eingang |
| 1 kurzes Stück | Flexible Rundleitung, Außen-Ø 4–5 mm, vier Adern für +5 V, GND, GPIO38 zum externen Wandler und Daten zurück | [Händlersuche](https://www.conrad.de/de/search.html?search=LiYY%204x0%2C34) · Manteldurchmesser, Strombelastbarkeit und Spannungsfall am konkreten Kabel prüfen. Leitung kurz halten. |
| 4 | Schwarze Kabelbinder 2,5 × 100 mm, Band maximal 1 mm dick, Kopf maximal 5 × 5 × 5 mm | [BerryBase, Beispiel](https://www.berrybase.de/kabelbinder-uv-bestaendig-nylon-100-stueck/farbe-schwarz/masse-100x2-5mm) · 2 für die Probe, 2 für die Schale. Kopf und Band vorab messen. |
| je 1 m | Flexible Litze rot und schwarz, 0,5 mm² | [Händlersuche](https://www.conrad.de/de/search.html?search=Litze%200%2C5%20mm%C2%B2) · kurze Einspeisung und Strombrücken |
| 1 m | Signallitze, ca. 0,14 mm² | [Händlersuche](https://www.conrad.de/de/search.html?search=Litze%200%2C14%20mm%C2%B2) · Datenleitung, kurze Eckbrücken |
| je 1 | Kleine Lochrasterplatine RM 2,54 mm und isolierendes Elektronikgehäuse | [Platine](https://www.conrad.de/de/search.html?search=Lochrasterplatine%20RM%202%2C54) · [Gehäuse](https://www.conrad.de/de/search.html?search=Kleingeh%C3%A4use%20Kunststoff) · externe Unterbringung für Platine und DC-Kupplung vorsehen |
| nach Bedarf | Schrumpfschlauch, Zugentlastung am externen Elektronikgehäuse und dünnes Klebeband für unbeschichtete Streifen | [Schrumpfschlauch](https://www.conrad.de/de/search.html?search=Schrumpfschlauch%20Sortiment) · [Zugentlastung](https://www.conrad.de/de/search.html?search=Kabelzugentlastung) · [Klebeband](https://www.conrad.de/de/search.html?search=doppelseitiges%20Klebeband%20d%C3%BCnn) |

### Zuschnitt und Kabelführung

Die geraden Klebeflächen sind rechnerisch 182 und 106 mm lang. Bei 60 einzeln trennbaren Pixeln pro Meter passen als Startwert **2 × 10 und 2 × 6 Pixel** auf die vier Seiten. Das ergibt 32 Pixel auf rund 53,3 cm. An den kurzen Seiten bleiben nur 6 mm insgesamt für den Übergang. Vor dem Schneiden Lötpads und Leitungsradien anhalten. Nur an markierten Stellen trennen. Die vier Stücke über drei Eckbrücken verbinden, jeweils DOUT zum nächsten DIN. Den letzten DOUT offen lassen.

Über dem USB-C-Ausschnitt sind zwischen Ausschnitt und Diffusor nur 6,2 mm Höhe frei. Das 4-mm-Band dort oberhalb des Ausschnitts ausrichten. Den Durchlass für die Litzen an der unteren Innenwand vor dem Einkleben prüfen und freihalten. Rechts sitzt der 7 × 6 mm große Kabelauslass. Zwei versenkte Kabelbinder halten den Kabelmantel am Boden der Schale. Die Anleitung zur [Eckprobe](Montage.md) beschreibt das Einfädeln und die Zugprüfung.

Für die Auslegung mit 60 mA pro Pixel rechnen. 32 Pixel ergeben bei Vollweiß bis zu 1,92 A als konservativen Planwert. Nur die zugeschnittenen Abschnitte an diesem Netzteil betreiben. Bei anderer Pixelzahl die Versorgung neu auslegen.

### Signalanschluss

Am [Elecrow GPIO_D](https://media-cdn.elecrow.com/wiki/esp32-display-702727-intelligent-touch-screen-wi-fi26ble-800480-hmi-display.html) GPIO38 und Masse nach Pinbelegung identifizieren. GPIO38 mit Pin 2 des HCT125 verbinden, Pin 1 und 7 an GND, Pin 14 an LED-5-V. Von Pin 3 über 330 Ω zum ersten DIN. Die übrigen Freigabeeingänge 4, 10 und 13 an +5 V, die unbenutzten Dateneingänge 5, 9 und 12 an GND legen. Ausgänge 6, 8 und 11 offen lassen. Die gemeinsame Masse zuerst verbinden. Die LED-Versorgung vor dem Datensignal aktivieren. [Hinweise zur Beschaltung bei Adafruit](https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices/)

## Je nach Montageart

| Menge | Einsatz | Bezugsquelle |
|---|---|---|
| 2 | Wand, Schrauben mit flacher Kopfunterseite, Schaft Ø 4 mm, Kopf Ø 7–8 mm, Abstand 110 mm. Länge nach Untergrund und Dübel bestimmen. | [Händlersuche](https://www.conrad.de/de/search.html?search=Halbrundkopf%20Holzschraube%204%20mm) |
| 2 | Passende Dübel für den jeweiligen Wandbaustoff, falls erforderlich | [Beispiel fischer DuoPower 6 × 30](https://www.fischer.de/de-de/produkte/standardbefestigungen/kunststoffduebel/duopower/duopower-2-komponenten-universalduebel/570548-duopower-6-x-30) |
| 4 | Optional für den Standfuß, selbstklebende Gummipuffer | [Händlersuche](https://www.conrad.de/de/search.html?search=Gummif%C3%BC%C3%9Fe%20selbstklebend) |

## Werkzeuge und Verbrauchsmaterial

- 3D-Drucker mit mindestens 205 × 128 mm nutzbarer Fläche, passende PETG-Satinplatte und 0,4-mm-Düse oder Druckservice.
- [M2,5-](https://www.conrad.de/de/search.html?search=Gewindebohrer%20M2%2C5) und [M3-Gewindebohrer](https://www.conrad.de/de/search.html?search=Gewindebohrer%20M3) für Sacklöcher, Windeisen, Messschieber und zum Antrieb passender Schraubendreher.
- Feinlötkolben, Elektroniklot, Seitenschneider, Abisolierzange und Multimeter. Entgrater für Kabelauslass und Binderschlitze.
- Optional für die schwarzen Seitenflächen feines Schleifpapier, Abklebeband, PETG-verträglicher Füllprimer und seidenmatter Lack. Erst am Probestück prüfen.

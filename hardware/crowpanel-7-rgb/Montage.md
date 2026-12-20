# CrowPanel 7″ V3.0 • Gehäuse mit RGB-Rand
Für die nackte Elecrow-Platine DIS08070H V3.0 im Querformat. Alle Maße in mm. Konstruktionsstand 1.1, digital geprüft; Passung, Lichtbild und Standfestigkeit stehen als Druckversuch aus.

[Stückliste mit Bezugsquellen für Deutschland](BOM.de.md)

## So halten die drei Gehäuseteile zusammen

Vier Schrauben M3 × 8 verbinden die Frontblende von vorn mit der Rückschale. Die Blende hält den Leuchtring am inneren Rand fest. Der Ring braucht keine eigenen Schrauben. Die Platine wird vorher mit vier Schrauben M2,5 × 6 an den vier Domen der Rückschale befestigt. Der Standfuß nimmt das Gehäuse lose auf. Die Kernlöcher sind zum Gewindeschneiden direkt ins PETG vorgesehen. Einschmelzeinsätze erfordern eine Anpassung der Dome.

## Zuerst die Ecke drucken
Die drei Dateien in Passprobe bilden dieselbe obere rechte Ecke. Alle STL liegen bereits in Druckorientierung. Rückschale mit ihrem Boden auflegen, Ring und Blende nach dem Druck umdrehen. Prüfen, ob die Platinenbohrung mittig über dem Dom sitzt, die Blende das Glas freilässt und beide Randteile zusammenpassen. Eine LED auf jeder Seite des Eckstücks zeigt den Lichtübergang. Zwei gegenüberliegende Lochabstände der echten Platine vor dem Gesamtdruck messen.

### Kabelauslass und Zugentlastung an der Eckprobe testen

Von vorne gesehen liegt der gerundete Auslass rechts, 38 mm unter der Oberkante. Er führt mit 7 × 6 mm durch beide Wände unter dem LED-Band hindurch. Die vier Schlitze im Boden bilden zwei Paare. Die beiden rückseitigen Nuten sind 1,3 mm tief. Im Slicer prüfen, dass die kurzen Brücken über den Nuten frei bleiben.

1. Alle Durchlässe entgraten. Ein unkonfektioniertes, rundes Kabel mit **4–5 mm Manteldurchmesser** von rechts einschieben. Den Mantel mindestens 36 mm in die Schale schieben, sodass beide Binder auf dem Mantel sitzen. Bei der kurzen Probe das Kabel innen überstehen lassen.
2. Pro Schlitzpaar einen Kabelbinder 2,5 × 100 mm von innen nach außen führen, in die rückseitige Nut legen und durch den gegenüberliegenden Schlitz zurückführen. Den Binder innen über den Mantel schließen. Beide Köpfe seitlich neben das Kabel legen. Banddicke maximal 1 mm, Kopf höchstens 5 × 5 × 5 mm.
3. Binder anziehen, bis sich der Mantel bei leichtem Zug nicht verschiebt. Quetschungen vermeiden und Enden bündig abschneiden. Rückseite auf eine ebene Fläche legen und prüfen, ob beide Bänder versenkt sitzen. Die Platine muss spannungsfrei auf allen vier Domen ruhen. Bei der Probe den Freiraum mit einem Lineal über der Domoberkante prüfen.
4. An der fertigen Rückschale vor Einbau der Elektronik wiederholen. Hinter dem zweiten Binder etwas Leitung als Reserve lassen. Die Zugentlastung ist für den stationären Einsatz vorgesehen. Die Haltekraft am echten Druck prüfen.

## Maße und Herkunft
- Nackte Platine 181 × 104, vier Bohrungen Ø 3,2 im Raster 174 × 97. Platinenunterseite 10 über der Außenfläche der Rückwand. Die vier Kunststoffdome tragen die Platine.
- Im Hersteller-CAD misst die aktive Fläche 153,84 × 85,63. Ihre Mitte liegt relativ zur Platinenmitte bei X −1,49 und Y +2,24, von vorne gesehen. Das Fenster misst 157 × 89. Die Lichtblende endet nominell 0,9 über dem Glas.
- Außenmaß montiert 205 × 128 × 23 zuzüglich Schraubenköpfen. Leuchtrand vorne an den geraden Seiten 4–4,5 breit und seitlich 8 hoch. Seitlicher USB-C-Durchlass 18,6 × 9,3. Steckergehäuse auf Freigang prüfen.
- Quelle: [Elecrow, STEP-Baugruppe CrowPanel 7.0 ESP32 HMI V3.0](https://github.com/Elecrow-RD/CrowPanel-7.0-HMI-ESP32-Display-800x480/tree/master/3D%20file). Die Acrylteile der Herstellerbaugruppe sind im Entwurf weggelassen.

## Druckempfehlungen für eine seidenmatte Oberfläche

Die STL-Dateien liegen bereits in Druckrichtung. Für eine 0,4-mm-Düse sind 3 Wandlinien und 15–20 % Füllung ein guter Ausgangspunkt. Die folgenden Schichthöhen gelten ab der zweiten Schicht. Für die erste Schicht das PETG-Profil des Druckers verwenden.

| Bauteil | Material | Schichthöhe | Ausrichtung und Oberfläche |
| --- | --- | --- | --- |
| Frontblende | Schwarzes PETG | 0,20 mm | Sichtseite nach unten auf eine saubere, fein satinierte und für PETG freigegebene Druckplatte legen. Die Front übernimmt deren Struktur. |
| Rückschale und Standfuß | Schwarzes PETG | 0,15 mm | Rückwand bzw. Boden auf die Druckplatte legen. Die Z-Naht im Slicer auf eine hintere Kante oder eine im Betrieb verdeckte Stelle legen. |
| Leuchtring | Opales, milchig durchscheinendes PETG | 0,20 mm | Die vordere Leuchtfläche auf derselben Satinplatte drucken. Den Ring unlackiert lassen. |

**Eckprobe beurteilen.** Die drei Teile aus `Passprobe/` mit den Einstellungen des jeweiligen Bauteils drucken und zusammenstecken. Im seitlichen Tageslicht ohne Beleuchtung prüfen, ob die Front gleichmäßig seidenmatt wirkt. Bei sichtbaren Lücken oder aufgeworfenen Linien zuerst die erste Schicht überprüfen.

**Lichtverteilung prüfen.** Je ein Stück des vorgesehenen LED-Bands an beiden Seiten der Ecke einsetzen. Bei der geplanten Helligkeit Rot, Grün und Blau einzeln testen und von vorn sowie seitlich betrachten. Bleiben einzelne LEDs sichtbar, stärker streuendes opales PETG ausprobieren. Wirkt nur die Ecke dunkel, die Bandenden im Rahmen der Schnittmarken näher an die Ecke setzen. Platz für die Drahtbrücken lassen.

**Optional die schwarzen Seiten glätten.** Bei sichtbaren Schichtlinien die Außenflächen fein anschleifen, mit einem für PETG geeigneten Füllprimer grundieren, nach dem Aushärten fein schleifen und seidenmatt lackieren. Den Aufbau zuerst an der Eckprobe testen. Passflächen, Schraubenlöcher und LED-Klebeflächen abkleben.

## Druck und Montage

1. Für das größte Teil 205 × 128 mm nutzbare Druckfläche einplanen, mit Brim entsprechend mehr. Beim Druck der Rückschale auf die Brücke über dem USB-Durchlass achten.
2. Vier kurze, seitlich nach außen strahlende Abschnitte eines **4 mm breiten** RGB-Strips auf die Außenfläche der inneren Gehäusewand kleben. Die LEDs eines gewöhnlichen, nach vorn strahlenden Bands zeigen nach außen, wenn seine Rückseite auf der senkrechten Wand klebt. Bei adressierbaren LEDs die Datenpfeile in einer Richtung anordnen. Bänder nur an ihren Schnittmarken kürzen. Gerade Flächen am Druck ausmessen und an den Ecken Platz für kurze flexible Drahtbrücken lassen.
3. Die ummantelte Zuleitung rechts wie an der Eckprobe befestigen. Über USB-C bleiben für das Band 6,2 mm Höhe. Die einzelnen LED-Litzen im Inneren an den Bauteilen vorbeiführen und durch die 6 × 4 große Öffnung unten in der Innenwand führen. Für 5-V-LEDs gemeinsamen Massebezug mit dem Panel und eine für den gewählten Strip dimensionierte 5-V-Zuleitung vorsehen. Der mechanische Entwurf enthält Platz für Leitungen, jedoch keinen fest bemaßten Halter für einen bestimmten Pegelwandler.
4. Platine auflegen und mit vier M2,5 × 6 mit flachem Kopf in den gedruckten Kernlöchern befestigen. Ring über den umlaufenden Absatz legen, dann die Frontblende mit vier M3 × 8 mit flachem Kopf anschrauben. Beide Gewindearten vorsichtig vorschneiden oder in einem Reststück erproben. Schrauben von Hand anlegen. Die Frontblende sichert den Ring am inneren Rand. USB-Kabel links einstecken.
5. Wandmontage: zwei waagerechte Schrauben im Abstand **110 Mitte–Mitte** setzen. Die Schlüssellöcher sind für Schäfte bis etwa Ø 4 und flache Köpfe von etwa Ø 7–8 vorgesehen. Den Abstand unter dem Kopf auf die 3 mm starke Rückwand abstimmen. Einhängen und 8 mm absenken. Zum Abnehmen entsprechend Platz nach oben vorsehen.
6. Tischbetrieb: Gehäuse von oben lose in den Standfuß einsetzen. Die zwei kurzen Lippen liegen vorne, die hohen Stützen hinten. Die Anzeige steht **70° zur Arbeitsplatte**. Der Fuß benötigt 110 × 108 Stellfläche. Dünne rutschhemmende Pads unter der Grundplatte sind beim Tippen hilfreich. USB seitlich führen.

## Modell ändern
CrowPanel.scad in OpenSCAD öffnen. Unter part das gewünschte Bauteil auswählen und mit F6 rendern. Danach als STL exportieren. assembly zeigt das zusammengesetzte Gehäuse mit einer vereinfachten Displayfläche. Die STL sind geschlossen, einteilig, orientiert und in Millimetern exportiert.

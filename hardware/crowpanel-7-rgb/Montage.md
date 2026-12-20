# CrowPanel 7″ V3.0 • Gehäuse mit RGB-Rand
Für die nackte Elecrow-Platine DIS08070H V3.0 im Querformat. Alle Maße in mm. Konstruktionsstand 1.0, digital geprüft; Passung, Lichtbild und Standfestigkeit stehen als Druckversuch aus.

## Zuerst die Ecke drucken
Die drei Dateien in Passprobe bilden dieselbe obere rechte Ecke. Alle STL liegen bereits in Druckorientierung. Rückschale mit ihrem Boden auflegen, Ring und Blende nach dem Druck umdrehen. Prüfen, ob die Platinenbohrung mittig über dem Dom sitzt, die Blende das Glas freilässt und beide Randteile zusammenpassen. Eine LED auf jeder Seite des Eckstücks zeigt den Lichtübergang. Zwei gegenüberliegende Lochabstände der echten Platine vor dem Gesamtdruck messen.

## Maße und Herkunft
- Nackte Platine 181 × 104, vier Bohrungen Ø 3,2 im Raster 174 × 97. Platinenunterseite 10 über der Außenfläche der Rückwand. Die vier Kunststoffdome tragen die Platine.
- Im Hersteller-CAD misst die aktive Fläche 153,84 × 85,63. Ihre Mitte liegt relativ zur Platinenmitte bei X −1,49 und Y +2,24, von vorne gesehen. Das Fenster misst 157 × 89. Die Lichtblende endet nominell 0,9 über dem Glas.
- Außenmaß montiert 205 × 128 × 23 zuzüglich Schraubenköpfen. Leuchtrand vorne an den geraden Seiten 4–4,5 breit und seitlich 8 hoch. Seitlicher USB-C-Durchlass 18,6 × 9,3. Steckergehäuse auf Freigang prüfen.
- Quelle: [Elecrow, STEP-Baugruppe CrowPanel 7.0 ESP32 HMI V3.0](https://github.com/Elecrow-RD/CrowPanel-7.0-HMI-ESP32-Display-800x480/tree/master/3D%20file). Die Acrylteile der Herstellerbaugruppe sind im Entwurf weggelassen.

## Druck und Montage
1. Rückschale, Frontblende und Standfuß in schwarzem PETG drucken, den einteiligen Ring in milchig-transluzentem PETG. Startwerte bei 0,4-mm-Düse: 0,2-mm-Schichten, 3 Wandlinien, 15–20 % Füllung. Das größte Teil braucht 205 × 128 nutzbare Druckfläche, bei Brim entsprechend mehr. Auf Brückenbildung über dem USB-Durchlass achten. Frontsichtflächen liegen beim Druck unten.
2. Vier kurze, seitlich nach außen strahlende Abschnitte eines **bis 8 mm breiten** RGB-Strips auf die Außenfläche der inneren Gehäusewand kleben. Die LEDs eines gewöhnlichen, nach vorn strahlenden Bands zeigen nach außen, wenn seine Rückseite auf der senkrechten Wand klebt. Bei adressierbaren LEDs die Datenpfeile in einer Richtung anordnen. Bänder nur an ihren Schnittmarken kürzen. Gerade Flächen am Druck ausmessen und an den Ecken Platz für kurze flexible Drahtbrücken lassen.
3. LED-Zuleitung durch die 6 × 4 große Öffnung unten in der Innenwand führen. Für 5-V-LEDs gemeinsamen Massebezug mit dem Panel und eine für den gewählten Strip dimensionierte 5-V-Zuleitung vorsehen. Der mechanische Entwurf enthält Platz für Leitungen, jedoch keinen fest bemaßten Halter für einen bestimmten Pegelwandler.
4. Platine auflegen und mit vier M2,5 × 6 mit flachem Kopf in den gedruckten Kernlöchern befestigen. Ring über den umlaufenden Absatz legen, dann die Frontblende mit vier M3 × 8 mit flachem Kopf anschrauben. Beide Gewindearten vorsichtig vorschneiden oder in einem Reststück erproben. Schrauben von Hand anlegen. Die Frontblende sichert den Ring am inneren Rand. USB-Kabel links einstecken.
5. Wandmontage: zwei waagerechte Schrauben im Abstand **110 Mitte–Mitte** setzen. Die Schlüssellöcher sind für Schäfte bis etwa Ø 4 und flache Köpfe von etwa Ø 7–8 vorgesehen. Den Abstand unter dem Kopf auf die 3 mm starke Rückwand abstimmen. Einhängen und 8 mm absenken. Zum Abnehmen entsprechend Platz nach oben vorsehen.
6. Tischbetrieb: Gehäuse von oben lose in den Standfuß einsetzen. Die zwei kurzen Lippen liegen vorne, die hohen Stützen hinten. Die Anzeige steht **70° zur Arbeitsplatte**. Der Fuß benötigt 110 × 108 Stellfläche. Dünne rutschhemmende Pads unter der Grundplatte sind beim Tippen hilfreich. USB seitlich führen.

## Modell ändern
CrowPanel.scad in OpenSCAD öffnen. Unter part das gewünschte Bauteil auswählen und mit F6 rendern. Danach als STL exportieren. assembly zeigt das zusammengesetzte Gehäuse mit einer vereinfachten Displayfläche. Die STL sind geschlossen, einteilig, orientiert und in Millimetern exportiert.

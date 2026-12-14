# Beide Elecrow-Displays in 3D

[English](README.md) · [Zurück zur Projektübersicht](../../README.de.md) · [Touchbedienung](#touchbedienung) · [Drehregler](#drehregler) · [Manueller Betrieb](#manueller-betrieb) · [Home Assistant](#home-assistant)

[![Das 7-Zoll-Panel mit dem Livebild des Upgrade-Kits und das runde 2,1-Zoll-Display mit der Helligkeitseinstellung](crowpanels.webp)](crowpanels.webp)

Links zeigt das [Upgrade-Kit](../braumeister-upgrade-kit-de.png) **21,8 °C**. Rechts stehen die [75 %](../rotary-brightness-de.png) für die Helligkeit des Drehreglers. Die Aufnahmen stammen aus verschiedenen Tests. Ein Klick auf eine Illustration öffnet sie in voller Größe. Die Links im Text führen zu den Originalaufnahmen.

## Touchbedienung

[![CrowPanel 7″ mit der ausgewählten Quelle 20L Plus, vier gelben Menütasten und der unteren Leiste für Display, Rezept, Strom und Status](touch-de.webp)](touch-de.webp)

Wähle oben **20L Plus**. Im [Hauptmenü](../braumeister-sources-20l-de.png) siehst du die vier gelben Tasten des Kessels. Unten wechselst du zwischen **Display**, **Rezept**, **Strom** und **Status**. Beim **Upgrade-Kit** gehören die gelben Tasten zum Livebild. Hier reagieren nur die Quellenauswahl und **Haus**.

## Drehregler

[![Am 2,1-Zoll-Display den Ring drehen, kurz drücken oder die Temperatur antippen. Die Helligkeit steht bei 75 %.](rotary-de.webp)](rotary-de.webp)

Drehe den Ring, bis die gewünschte Taste gelb markiert ist. Mit einem kurzen Druck wählst du sie aus. Ein Tipp auf die Temperatur oder den Strich in der Mitte öffnet die [Helligkeit](../rotary-brightness-de.png). Drehe zum Einstellen und drücke kurz, um ins Menü zurückzukehren.

### Einstellungen öffnen

[![Zwei Ansichten desselben Drehreglers. Links ist Einstellungen markiert, rechts nach dem Drücken die Taste Zurück.](menu-de.webp)](menu-de.webp)

Wähle im [Hauptmenü](../rotary-main-de.png) **Einstellungen** und drücke einmal. Im [Untermenü](../rotary-settings-de.png) ist **Zurück** markiert. Ein weiterer Druck bringt dich ins Hauptmenü.

### Nur Anzeige

[![Markierungen am runden Display erklären den Testwert 2,0 °C, die ausgeschaltete Pumpe und Heizung und die graue Statustaste.](reading-de.webp)](reading-de.webp)

Für diese [Aufnahme mit 2,0 °C](../rotary-reading-de.png) war am Fühlereingang ein **1-kΩ-Widerstand** angeschlossen. Der Wert diente zum Test der Anzeige. Die graue Taste zeigt, dass in diesem Moment keine Menüaktion verfügbar war.

## Manueller Betrieb

[![Beide Displays zeigen 38,0 °C als Sollwert. Das 7-Zoll-Panel zeigt zusätzlich 15,5 °C, der Drehregler einen Strich.](manual-de.webp)](manual-de.webp)

Der **Sollwert beträgt in beiden Aufnahmen 38,0 °C**. Auf dem [7-Zoll-Panel](../braumeister-20l-manual-de.png) steht der **Istwert 15,5 °C** rechts vom Schrägstrich. Bei der Aufnahme des [Drehreglers](../rotary-manual-de.png) fehlte der Temperaturfühler. Deshalb steht dort ein Strich. Pumpe und Heizung waren aus.

### Rückfrage vor dem Heizen

[![Auf dem 7-Zoll-Panel fragt der Dialog „Heizung einschalten?“ nach einer Bestätigung. Sieben Sekunden bleiben bis zum automatischen Abbruch.](confirmation-de.webp)](confirmation-de.webp)

Die [Rückfrage](../braumeister-20l-confirm-de.png) zeigt den Sollwert und die verbleibende Zeit. Prüfe Wasserstand und Solltemperatur vor Ort. **Bestätigen** wird nach 0,6 Sekunden freigegeben. **Abbrechen** oder das Zeitlimit von 7,5 Sekunden verwerfen die Anfrage. Am [Drehregler](../rotary.de.md#bedienung) ist **Abbrechen** vorausgewählt.

## Rezeptansicht

[![Der Rezeptplan markiert Einmaischen bei 38 °C in Gelb. Die erste Rast folgt bei 62 °C und dauert drei Minuten.](recipe-de.webp)](recipe-de.webp)

Tippe unten auf **Rezept**. Im [Geräteplan](../braumeister-recipe-de.png) ist **Einmaischen** gelb markiert. Die Zeilen darunter zeigen die nächsten Rasten und die Hopfengaben. Die Aufnahmen von Rezept, manuellem Betrieb und Rückfrage zeigen noch die frühere Kopfzeile des 7-Zoll-Panels.

## Home Assistant

[![Touchscreen und Drehregler sind über ESPHome mit Home Assistant verbunden. Braumeister Local Menu und die Bridge vermitteln die Menübefehle an den 20L Plus.](system-de.webp)](system-de.webp)

Das [7-Zoll-Panel](../braumeister-sources-20l-de.png) und der [Drehregler](../rotary-main-de.png) starten mit **Nur Anzeige**. Nach der [Kopplung mit dem 20L Plus](../../README.de.md#vier-tasten-am-echten-20l-plus) leitet **Braumeister Local Menu** die Menübefehle über die lokale Bridge an den Kessel weiter. Der Drehregler bleibt dem 20L Plus zugeordnet, auch wenn am großen Panel eine andere Quelle ausgewählt ist.

## Lelit Mara X

[![Die Bezugsansicht der Mara X auf dem 7-Zoll-Panel zeigt 3,2 ml/s im Durchschnitt, 31 Sekunden Laufzeit und 99 ml Wasser.](mara-x-de.webp)](mara-x-de.webp)

Über **Haus → Mara X → Bezug** gelangst du zum [letzten Espresso](../mara-x-shot-de.png). Der obere Zeiger zeigt den aktuellen Durchfluss, der untere den Durchschnitt des Bezugs. Die **99 ml** geben die Wassermenge an.

## Bildnachweise

Die Geräte sind eigene 3D-Illustrationen für dieses Projekt. Die Bildschirmflächen verwenden die oben verlinkten deutschen Original-PNGs mit 800 × 480 bzw. 480 × 480 Pixeln. Die runde Blende verdeckt die Ecken. Die Perspektive und die Größe der Geräte sind auf die jeweilige Erklärung abgestimmt. Materialien, Beleuchtung und Umgebung sind illustrativ. Nur der Brauerei-Hintergrund des Titelbilds wurde mit KI erzeugt.

Die Gehäuse basieren auf den von Elecrow zur Visualisierung bereitgestellten STEP-Modellen. Die CAD-Dateien bleiben bei Elecrow.

- [CrowPanel 7″ V3.0 · DIS08070H](https://github.com/Elecrow-RD/CrowPanel-7.0-HMI-ESP32-Display-800x480/tree/master/3D%20file) · [Hinweis zur Visualisierung](https://github.com/Elecrow-RD/CrowPanel-7.0-HMI-ESP32-Display-800x480/blob/master/readme.md#L118)
- [Rotary 2,1″ · DHE03921D](https://github.com/Elecrow-RD/CrowPanel-2.1inch-HMI-ESP32-Rotary-Display-480-480-IPS-Round-Touch-Knob-Screen/tree/master/3D%20file) · [Hinweis zur Visualisierung](https://github.com/Elecrow-RD/CrowPanel-2.1inch-HMI-ESP32-Rotary-Display-480-480-IPS-Round-Touch-Knob-Screen/blob/master/readme.md#L76)

Die Serie ist eine unabhängige Projektdokumentation. Die Rechte an den Herstellermodellen, Marken und abgebildeten Bedienoberflächen verbleiben bei den jeweiligen Rechteinhabern.

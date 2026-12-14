# Braumeister Rund · Elecrow DHE03921D

[English](rotary.md) · [Zurück zur Übersicht](../README.de.md)

Das runde Display zeigt Ist- und Solltemperatur, Brauschritt, Rezept, Pumpe und Heizung des echten 20L Plus. Es startet mit **Nur Anzeige**. Für den Betrieb braucht es WLAN und Home Assistant.

## Screenshots

Die fünf PNGs zeigen den vollständigen Bildspeicher des Rotary-Displays mit jeweils 480 × 480 Pixeln. Die runde Blende des Geräts verdeckt im Betrieb die Ecken. Ein Klick öffnet die Originalaufnahme.

| Hauptmenü | Manuell |
| :---: | :---: |
| [![Hauptmenü des 20L Plus mit ausgewählter Taste Einstellungen](rotary-main-de.png)](rotary-main-de.png) | [![Manueller Betrieb mit 38,0 °C Solltemperatur, Pumpe und Heizung aus](rotary-manual-de.png)](rotary-manual-de.png) |
| **Einstellungen** | **Helligkeit** |
| [![Einstellungen mit der Taste Zurück](rotary-settings-de.png)](rotary-settings-de.png) | [![Helligkeit bei 75 Prozent mit verbundenem WLAN und Home Assistant](rotary-brightness-de.png)](rotary-brightness-de.png) |

Bei den ersten Aufnahmen war kein Temperaturfühler angeschlossen. Das Display zeigt deshalb einen Strich für den fehlenden Istwert. Die **38,0 °C** im manuellen Betrieb sind der Sollwert. Pumpe und Heizung waren aus. Die **75 %** zeigen die eingestellte Helligkeit der Hintergrundbeleuchtung.

### Temperaturanzeige mit Testwiderstand

[![Hauptmenü mit einem Testwert von 2,0 °C und dem Hinweis Nur Anzeige](rotary-reading-de.png)](rotary-reading-de.png)

Für diese Aufnahme war ein 1-kΩ-Widerstand am Fühlereingang angeschlossen. Der Braumeister bildet einen gleitenden Mittelwert. Bei dieser Aufnahme hatte sich die Anzeige auf **2,0 °C** eingependelt. Das Bild dient der Funktionsprüfung der Anzeige und erlaubt keine Aussage zur Messgenauigkeit. **Nur Anzeige** bedeutet, dass in diesem Moment keine Menütaste freigegeben war.

## Einrichtung

1. Prüfe die Platine **DHE03921D** mit 16 MB Flash und sichere vor der ersten Installation die Werksfirmware. Kopiere [braumeister-rund.yaml](../esphome/braumeister-rund.yaml) und den Ordner [crowpanel/](../esphome/crowpanel/) nach `esphome/`. Lege [crowpanel-wlan.yaml](../crowpanel-wlan.yaml) neben die zentrale `secrets.yaml` mit `wifi_ssid` und `wifi_password`. Behalte vorhandene private Zuordnungen bei.
2. Ordne in deiner Kopie von [entities.yaml](../esphome/crowpanel/braumeister/entities.yaml) die `bm_real_*`-Einträge demselben 20L Plus zu. Die Verbindung muss `online` und die Verbindungswarnung `off` melden. Der aktuelle Schritt liefert auch die Menü- und Tastenattribute. Der optionale Zwischenstecker `bm_plug_entity` wird nur ausgelesen.
3. Erzeuge für das neue Gerät mit zwei Aufrufen von `openssl rand -base64 32` je einen eigenen Wert für `esphome/crowpanel-privat/rund-api.key` und `esphome/crowpanel-privat/rund-ota.key`. Installiere **braumeister-rund** im ESPHome Device Builder per USB. Kopple das Gerät in Home Assistant mit dem Wert aus `rund-api.key`.
4. **Optional für die Bedienung** – Nutze die [Kopplung mit dem 20L Plus](../README.de.md#vier-tasten-am-echten-20l-plus). Ist das 7″-Panel schon mit diesem Kessel gekoppelt, behalte den Menüschlüssel und trage im privaten Rundprofil `brewer_pairing_key: !include crowpanel-privat/braumeister.key` ein. Installiere das angepasste Profil und erlaube dem Rundgerät Home-Assistant-Aktionen. Diese Freigabe gilt geräteweit. Das Profil ruft nur `braumeister_menu.crowpanel_key` auf.

## Bedienung

[![Braumeister Rund mit 75 % Helligkeit. Den Ring drehen, kurz drücken oder die Temperatur antippen.](3d/rotary-de.webp)](3d/README.de.md#drehregler)

[Menüwechsel in der 3D-Bildserie](3d/README.de.md#einstellungen-öffnen) · [Die Anzeige mit 2,0 °C verstehen](3d/README.de.md#nur-anzeige)

| Eingabe | Wirkung |
| --- | --- |
| Ring drehen oder auf die Pfeile tippen | Durch die freigegebenen Tasten blättern. Erst ein kurzer Druck oder ein Tipp auf die untere Taste fordert die Auswahl an. |
| Rückfrage beantworten | **Abbrechen** ist vorausgewählt. Zum Bestätigen nach rechts drehen und kurz drücken oder **Bestätigen** antippen. Die Bestätigung ist nach 0,6 Sekunden möglich. Nach 7,5 Sekunden schließt sich die Rückfrage. |
| Auf die Temperatur tippen oder den Knopf etwa eine Sekunde halten und loslassen | Helligkeit zwischen 10 und 100 % einstellen. Zum Zurückkehren drücken oder tippen. |

## Eigene Screenshots

Installiere das [Rundprofil](../esphome/braumeister-rund.yaml) mit dem [Aufnahmepaket](../esphome/crowpanel/rotary-capture.yaml). Öffne die gewünschte Ansicht am Display und führe im Repository die folgenden Befehle aus. Passe den Gerätenamen und den Pfad zum privaten API-Schlüssel an deine Installation an.

```sh
python -m pip install -r tools/requirements.txt
python tools/screenshot.py --host braumeister-rund.local --key-file esphome/crowpanel-privat/rund-api.key
```

Das [Werkzeug](../tools/screenshot.py) speichert die aktuelle Ansicht als PNG mit 480 × 480 Pixeln in `screenshots/`. Die Aktion `lcd_capture` liest den Bildspeicher des Displays über die verschlüsselte ESPHome-API aus. Sie sendet keinen Tastendruck an den Braumeister. Wer den API-Schlüssel besitzt, kann die Anzeige abrufen. Prüfe vor dem Teilen, ob zum Beispiel ein privater Rezeptname sichtbar ist.

## Geprüfter Stand

Am Rundgerät mit ESPHome 2026.11.3 und einem echten 20L Plus wurden Drehen, Drücken, Touch, Helligkeit und **Hauptmenü → Einstellungen → Zurück** geprüft. Die [Softwaretests](../tools/test_rotary.cpp) simulieren auch Bestätigungen und Verbindungsabbrüche.

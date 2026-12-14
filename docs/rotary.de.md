# Braumeister Rund · Elecrow DHE03921D

[English](rotary.md) · [Zurück zur Übersicht](../README.de.md)

Das runde Display zeigt Ist- und Solltemperatur, Brauschritt, Rezept, Pumpe und Heizung des echten 20L Plus. Es startet mit **Nur Anzeige**. Für den Betrieb braucht es WLAN und Home Assistant.

## Einrichtung

1. Prüfe die Platine **DHE03921D** mit 16 MB Flash und sichere vor der ersten Installation die Werksfirmware. Kopiere [braumeister-rund.yaml](../esphome/braumeister-rund.yaml) und den Ordner [crowpanel/](../esphome/crowpanel/) nach `esphome/`. Lege [crowpanel-wlan.yaml](../crowpanel-wlan.yaml) neben die zentrale `secrets.yaml` mit `wifi_ssid` und `wifi_password`. Behalte vorhandene private Zuordnungen bei.
2. Ordne in deiner Kopie von [entities.yaml](../esphome/crowpanel/braumeister/entities.yaml) die `bm_real_*`-Einträge demselben 20L Plus zu. Die Verbindung muss `online` und die Verbindungswarnung `off` melden. Der aktuelle Schritt liefert auch die Menü- und Tastenattribute. Der optionale Zwischenstecker `bm_plug_entity` wird nur ausgelesen.
3. Erzeuge für das neue Gerät mit zwei Aufrufen von `openssl rand -base64 32` je einen eigenen Wert für `esphome/crowpanel-privat/rund-api.key` und `esphome/crowpanel-privat/rund-ota.key`. Installiere **braumeister-rund** im ESPHome Device Builder per USB. Kopple das Gerät in Home Assistant mit dem Wert aus `rund-api.key`.
4. **Optional für die Bedienung** – Nutze die [Kopplung mit dem 20L Plus](../README.de.md#vier-tasten-am-echten-20l-plus). Ist das 7″-Panel schon mit diesem Kessel gekoppelt, behalte den Menüschlüssel und trage im privaten Rundprofil `brewer_pairing_key: !include crowpanel-privat/braumeister.key` ein. Installiere das angepasste Profil und erlaube dem Rundgerät Home-Assistant-Aktionen. Diese Freigabe gilt geräteweit. Das Profil ruft nur `braumeister_menu.crowpanel_key` auf.

## Bedienung

| Eingabe | Wirkung |
| --- | --- |
| Ring drehen oder auf die Pfeile tippen | Durch die freigegebenen Tasten blättern. Erst ein kurzer Druck oder ein Tipp auf die untere Taste fordert die Auswahl an. |
| Rückfrage beantworten | **Abbrechen** ist vorausgewählt. Zum Bestätigen nach rechts drehen und kurz drücken oder **Bestätigen** antippen. Die Bestätigung ist nach 0,6 Sekunden möglich. Nach 7,5 Sekunden schließt sich die Rückfrage. |
| Auf die Temperatur tippen oder den Knopf etwa eine Sekunde halten und loslassen | Helligkeit zwischen 10 und 100 % einstellen. Zum Zurückkehren drücken oder tippen. |

## Geprüfter Stand

Am Rundgerät mit ESPHome 2026.11.3 und einem echten 20L Plus wurden Drehen, Drücken, Touch, Helligkeit und **Hauptmenü → Einstellungen → Zurück** geprüft. Die [Softwaretests](../tools/test_rotary.cpp) simulieren auch Bestätigungen und Verbindungsabbrüche.

# CrowPanel für Home Assistant

[English (US)](README.md) · [Deutsch](README.de.md) · [MIT-Lizenz](LICENSE)

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/rotary-de.gif" title="GIF in Originalgröße öffnen (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/rotary-de.webp">
          <img width="100%" src="docs/3d/rotary-de.gif" alt="Am Ring Einstellungen wählen, kurz drücken, die Temperaturanzeige antippen, die Helligkeit am Ring ändern und zweimal kurz drücken, um ins Hauptmenü zurückzukehren.">
        </picture>
      </a><br>
      <a href="#rotary-21"><strong>Braumeister</strong> · Rotary 2,1″</a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/crowpanel-7-de.gif" title="GIF in Originalgröße öffnen (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/touch-de.webp">
          <img width="100%" src="docs/3d/crowpanel-7-de.gif" alt="Auf der Seite Brauen vom Upgrade-Kit zum 20L Plus wechseln, Manuell öffnen, die Rückfrage zu „Heizung ein“ abbrechen, mit „Abbruch“ ins Hauptmenü zurückkehren und das Upgrade-Kit wählen.">
        </picture>
      </a><br>
      <a href="#crowpanel-7"><strong>Braumeister</strong> · CrowPanel 7″</a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/dashboard-de.gif" title="GIF in Originalgröße öffnen (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/dashboard-de.webp">
          <img width="100%" src="docs/3d/dashboard-de.gif" alt="Raumklima ablesen, auf „Esszimmer“ tippen, mit „Hell“ die Ansicht wechseln und das Licht wieder ausschalten. Die Prozenttaste schaltet von 75 % über 42 %, 18 % und 100 % zurück auf 75 %. „Dunkel“ stellt die erste Ansicht wieder her.">
        </picture>
      </a><br>
      <a href="#hausübersicht"><strong>Hausübersicht</strong> · CrowPanel 7″</a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/mara-x-de.gif" title="GIF in Originalgröße öffnen (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/mara-x-de.webp">
          <img width="100%" src="docs/3d/mara-x-de.gif" alt="Auf dem 7-Zoll-CrowPanel von der Mara-X-Übersicht zu Bezug, Wasser und Strom wechseln, die Smartplug-Rückfrage öffnen, Abbrechen antippen und zur Übersicht zurückkehren.">
        </picture>
      </a><br>
      <a href="#lelit-mara-x-auf-seite-3"><strong>Lelit Mara X</strong> · CrowPanel 7″</a>
    </td>
  </tr>
</table>

Wähle das ESPHome-Profil passend zur Platine. Beide Elecrow-Displays können über Home Assistant denselben Braumeister 20L Plus anzeigen und nach der Kopplung bedienen.

[![3D-Ansicht beider Elecrow-Displays. Links zeigt das CrowPanel das Upgrade-Kit mit 21,8 °C, rechts zeigt der Drehregler 75 % Helligkeit.](docs/3d/crowpanels.webp)](docs/3d/README.de.md)

**[Zur 3D-Bildserie mit Originalaufnahmen](docs/3d/README.de.md)** · [Touchbedienung](docs/3d/README.de.md#touchbedienung) · [Drehregler](docs/3d/README.de.md#drehregler) · [Manueller Betrieb](docs/3d/README.de.md#manueller-betrieb)

| Elecrow-Display | Auflösung | ESPHome-Profil | Einrichtung |
| --- | --- | --- | --- |
| CrowPanel 7″ V3.0 · DIS08070H | 800 × 480 | [Deutsch](esphome/crowpanel-haus.yaml) · [Englisch](esphome/crowpanel-home.yaml) | [Haus, Braumeister und Mara X](#sprache-auswählen) |
| Rotary 2,1″ · DHE03921D | 480 × 480 | [Braumeister Rund](esphome/braumeister-rund.yaml) · Deutsch | [Drehregler und Touch](docs/rotary.de.md) |

## Rotary 2,1″

[GIF öffnen](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/rotary-de.gif) · [Anleitung mit Standbildern](docs/3d/README.de.md#drehregler)

Die Animation nutzt drei Originalaufnahmen. Die Auswahl „Manuell“ und die Helligkeitsstufen von 80 bis 90 % sind nach dem Verhalten der Firmware nachgebildet.

Am Ring eine Taste auswählen und kurz drücken. Ein Tipp auf die Temperatur öffnet die Helligkeitseinstellung. Die [Galerie mit fünf Originalaufnahmen](docs/rotary.de.md#screenshots) zeigt das runde Display am echten 20L Plus. Die 2,0 °C stammen aus einem Test mit einem 1-kΩ-Widerstand.

| Hauptmenü | Testwert | Manuell | Helligkeit |
| :---: | :---: | :---: | :---: |
| [![Hauptmenü des 20L Plus mit ausgewählter Taste Einstellungen](docs/rotary-main-de.png)](docs/rotary-main-de.png) | [![Hauptmenü mit 2,0 °C Testwert und dem Hinweis Nur Anzeige](docs/rotary-reading-de.png)](docs/rotary-reading-de.png) | [![Manueller Betrieb mit 38,0 °C Solltemperatur, Pumpe und Heizung aus](docs/rotary-manual-de.png)](docs/rotary-manual-de.png) | [![Helligkeit bei 75 Prozent mit verbundenem WLAN und Home Assistant](docs/rotary-brightness-de.png)](docs/rotary-brightness-de.png) |

## CrowPanel 7″

[GIF öffnen](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/crowpanel-7-de.gif) · [Anleitung mit Standbildern](docs/3d/README.de.md#touchbedienung) · [20L Plus koppeln](#vier-tasten-am-echten-20l-plus)

Mit **Abbrechen** schließt du die Rückfrage, und die Heizung bleibt aus. **Abbruch** führt dich aus dem manuellen Betrieb zurück ins Hauptmenü.

*Das GIF zeigt die Seite **Brauen** und kombiniert fünf Originalaufnahmen. Kopfzeile und Countdown sind der aktuellen Firmware nachempfunden.*

### Druckbares Gehäuse mit RGB-Leuchtrand

Das Gehäuse für das nackte DIS08070H V3.0 lässt sich an die Wand hängen oder in den abnehmbaren Standfuß stellen. Drucke zuerst die Eckprobe, um die Passung an deinem Panel zu prüfen.

[![Druckbares Gehäuse mit RGB-Leuchtrand](hardware/crowpanel-7-rgb/Vorschau.png)](hardware/crowpanel-7-rgb/Vorschau.png)

[STL](hardware/crowpanel-7-rgb/STL) · [OpenSCAD](hardware/crowpanel-7-rgb/CrowPanel.scad) · [Montageanleitung](hardware/crowpanel-7-rgb/Montage.md) · [Eckprobe](hardware/crowpanel-7-rgb/Passprobe)

## Hausübersicht

Diese Hausübersicht läuft mit ESPHome und LVGL auf dem **Elecrow CrowPanel 7″ V3.0 (DIS08070H)**. Wechsle per Fingertipp die Ansicht, lies Wetter und Raumklima ab und schalte das Licht in vier Räumen. Mit dem [WLAN-Schnellstart](#schnellerer-wlan-start) lagen im Test nach rund sieben Sekunden alle vier Lichtzustände vor.

[GIF öffnen](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/dashboard-de.gif) · [Bedienung im Standbild](docs/3d/dashboard-de.webp) · [Ansicht und Helligkeit einstellen](#zwischen-hell-und-dunkel-wechseln)

*Die Animation nutzt die Beispielwerte der beiden Vorschauen unten. Sie zeigt die aktuelle Kopfzeile und simuliert das Schalten des Esszimmerlichts und das Dimmen des Displays.*

| Dunkel · vier hohe Kacheln | Hell · zwei Reihen mit breiten Tasten |
| :---: | :---: |
| [![Dunkle Ansicht mit vier Raumkacheln nebeneinander](docs/dashboard-dark-de.png)](docs/dashboard-dark-de.png) | [![Helle Ansicht mit zwei Reihen à zwei Raumtasten](docs/dashboard-light-de.png)](docs/dashboard-light-de.png) |

*Frühere Vorschauen mit Beispielwerten. In der Kopfzeile gibt es jetzt eigene Tasten für **Brauen** und **Mara X**.*

Die [gemeinsame Konfiguration](esphome/crowpanel/dashboard.yaml) ist für das klassische ESP32-S3-Modell mit 800 × 480 Pixeln, 4 MB Flash, 8 MB Octal-PSRAM und GT911-Touchcontroller ausgelegt. Prüfe vor dem Installieren die Version der Platine.

## Lelit Mara X auf Seite 3

**Mara X** in der Kopfzeile öffnet die Kaffeemaschine. **Haus** oben rechts führt zurück. Die vier Aufnahmen stammen direkt aus dem Bildspeicher des deutschen Panels und lassen sich in voller Größe öffnen.

[GIF öffnen](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/mara-x-de.gif) · [Letzten Espresso im Standbild ansehen](docs/3d/README.de.md#lelit-mara-x)

*Die Animation nutzt die vier Originalaufnahmen unten. Die Rückfrage „Mara X wirklich ausschalten?“ ist der Firmware nachempfunden. Mit „Abbrechen“ bleibt die Steckdose eingeschaltet.*

| Übersicht | Bezug |
| :---: | :---: |
| [![Bereit, 92 °C, Tank halb voll](docs/mara-x-overview-de.png)](docs/mara-x-overview-de.png) | [![Doppelzeiger, letzter Espresso mit 99 ml in 31 Sekunden](docs/mara-x-shot-de.png)](docs/mara-x-shot-de.png) |
| **Wasser** | **Strom** |
| [![Halber Tank und 18 ppm TDS](docs/mara-x-water-de.png)](docs/mara-x-water-de.png) | [![Leistung und eingeschaltete Steckdose](docs/mara-x-power-de.png)](docs/mara-x-power-de.png) |

Die Übersicht zeigt Betriebszustand, Wärmetauscher, Wasserstand, Pumpe und Heizung. Beim Pumpenstart wechselt die Mara-X-Seite zu **Bezug**. Wer gerade das Haus oder den Braumeister betrachtet, bleibt auf dieser Seite. Der obere Zeiger zeigt den Durchfluss über die letzten zwei Sekunden, der untere den Durchschnitt seit Pumpenstart. Der grüne Bereich reicht von 1,0 bis 1,4 ml/s. Nach einem Espresso bleibt das Ergebnis acht Sekunden sichtbar. Eine manuelle Auswahl hat Vorrang.

Das Panel speichert einen vollständig beobachteten Espresso ab drei Sekunden mit Wasserfluss und gestiegenem Wasserzähler. Dampf, Heißwasser, kurze Spülungen und ein Zählerrücksprung überschreiben ihn nicht. **Wasser** zeigt Tankstand und TDS. Bei höchstens 25 % erscheint eine Warnung.

Passe [mara-x/entities.yaml](esphome/crowpanel/mara-x/entities.yaml) in deiner privaten Kopie an. [Die englische Anleitung](README.md#connect-the-mara-x-sensors) erklärt die Sensoren, Einheiten und den optionalen Import des letzten Espressos. **Strom** zeigt die Leistung und den Zustand der Mara-X-Steckdose. Prüfe die Zuordnung vor dem ersten Schalten. Nur **Einschalten** oder **Ausschalten** in der Rückfrage sendet den Befehl. **Abbrechen**, ein Seitenwechsel, Verbindungsverlust oder zwölf Sekunden Wartezeit verwerfen die Anfrage.

## Braumeister auf Seite 2

Tippe auf **Brauen** und wähle oben **20L Plus**, **Emulator** oder **Upgrade-Kit**. Die farbige Taste zeigt die aktuelle Quelle. Mit **Haus** kommst du zurück. Das Panel merkt sich die Auswahl bis zum Neustart. Dann öffnet es die Hausübersicht mit **20L Plus** als Vorauswahl.

[![Livebild des Upgrade-Kits mit 21,8 °C in der Kopfzeile und auf der Steuerung](docs/braumeister-upgrade-kit-de.png)](docs/braumeister-upgrade-kit-de.png)

**Das Upgrade-Kit ist eine reine Anzeige.** Home Assistant liefert das Bild der Steuerung und die Temperatur getrennt. Die gelben Tasten im Bild gehören zur Aufnahme. Nur die drei Quellen und **Haus** reagieren auf Berührung. [Upgrade-Kit einrichten](#upgrade-kit-einrichten).

| 20L Plus · ohne Temperaturfühler | Emulator · Simulation gestoppt |
| :---: | :---: |
| [![Hauptmenü des 20L Plus mit aktiven Tasten und ohne Temperaturwert](docs/braumeister-sources-20l-de.png)](docs/braumeister-sources-20l-de.png) | [![Emulator ohne Live-Daten mit inaktiven Tasten](docs/braumeister-emulator-offline-de.png)](docs/braumeister-emulator-offline-de.png) |

In Home Assistant wechselst du über **Braumeister Quelle** das Gerät. Der bisherige Schalter **Braumeister Emulator** wählt beim Einschalten den Emulator und beim Ausschalten den 20L Plus. Ein Quellenwechsel verwirft ausstehende Tastendrücke und offene Rückfragen.

Alle drei Aufnahmen stammen direkt vom 800 × 480 Pixel großen Display. Die älteren Menübeispiele unten zeigen noch die vorherige Kopfzeile.

### Upgrade-Kit einrichten

Diese Ansicht gehört zum 7-Zoll-Panel. Der Drehregler bleibt beim 20L Plus.

1. Richte den lokalen Zugriff für das Kit in der Integration **Speidel Braumeister** ein. Prüfe, ob sich Bild und Temperatur in Home Assistant aktualisieren. Für diese Ansicht brauchst du auf dem Panel weder das Kit-Passwort noch einen Kopplungsschlüssel für den Companion.
2. Ersetze in deiner privaten [entities.yaml](esphome/crowpanel/braumeister/entities.yaml) die Beispielwerte in der Tabelle. Beide Entitäten müssen zum selben Kit gehören.
3. Installiere das aktualisierte ESPHome-Paket und öffne **Brauen → Upgrade-Kit**. Vergleiche die Temperatur oben mit Home Assistant und das Bild mit der Steuerung.

| Einstellung | Wert |
| --- | --- |
| `kit_ha` | Vom Panel erreichbare Home-Assistant-Adresse mit Protokoll und Port, ohne abschließenden Schrägstrich. Ersetze die Beispieladresse `192.0.2.10`. |
| `kit_bild` | Die `image.*`-Entität des Kit-Displays. Der wechselnde Bildpfad aus `entity_picture` kommt über die verschlüsselte ESPHome-API. |
| `kit_temp` | Temperatursensor des Upgrade-Kits. |
| `kit_temperature_unit` | `C` oder `F` passend zum Sensor. Die Kopfzeile zeigt den gelieferten Wert an. Im Originalbild bleiben Sprache und Einheit der Steuerung erhalten. |

Der Bildabruf geht an die eingetragene HA-Adresse und enthält ein temporäres Bild-Token. Verwende möglichst HTTPS mit geprüftem Zertifikat. Bei HTTP können andere im Netz Bild und Token mitlesen. Nutze HTTP daher nur im vertrauenswürdigen Heimnetz. Das Panel lehnt Weiterleitungen und unerwartete Bildpfade ab. Trage hier keine Passwörter oder dauerhaften Zugriffstoken ein.

Solange das Kit sichtbar ist, ruft das Panel alle fünf Sekunden ein Bild für die Fläche von 680 × 408 Pixeln ab. Nach einem Fehler wartet es zehn Sekunden bis zum nächsten Versuch. Nach 15 Sekunden ohne frisches Bild blendet es die letzte Aufnahme aus. Geht das Kit offline, verschwindet das Bild sofort.

### 20L Plus und Emulator

| Hauptmenü des Emulators | Rezept auf dem 20L Plus |
| :---: | :---: |
| [![Gelbe Tasten im Hauptmenü](docs/braumeister-emulator-de.png)](docs/braumeister-emulator-de.png) | [![Rezeptansicht mit hervorgehobenem Einmaischen](docs/braumeister-recipe-de.png)](docs/braumeister-recipe-de.png) |

Ein Klick öffnet die Aufnahmen in voller Auflösung.

Beim 20L Plus und beim Emulator öffnen die vier runden Tasten **Display**, **Rezept**, **Strom** und **Status**. Die gelben Tasten darüber bedienen die ausgewählte Quelle. Warnungen sind optisch.

Trage deine Braumeister-Entitäten in der privaten Kopie von [entities.yaml](esphome/crowpanel/braumeister/entities.yaml) ein. Für Live-Daten muss der Verbindungsstatus `online` und die Verbindungswarnung `off` melden. Die Geräteuhr, der aktuelle Schritt, Temperatur, Sollwert und die Zustände von Pumpe und Heizung kommen aus Home Assistant. Die Ansicht zeigt den passenden Geräteplan, sofern er vorliegt.

### Vier Tasten am echten 20L Plus

| Hauptmenü des 20L Plus | Manueller Betrieb |
| :---: | :---: |
| [![Hauptmenü des echten 20L Plus mit vier aktiven Tasten](docs/braumeister-20l-main-de.png)](docs/braumeister-20l-main-de.png) | [![Manueller Betrieb mit ausgeschalteter Pumpe und Heizung](docs/braumeister-20l-manual-de.png)](docs/braumeister-20l-manual-de.png) |

Beide Profile starten beim 20L Plus mit **Nur Anzeige**. Für die Bedienung brauchst du eine Bridge mit lokaler Steuerung und [Braumeister Local Menu v1.0.0](https://github.com/DanielP-1337/braumeister-menu-companion/releases/tag/v1.0.0). Ordne die Sensoren und die Bridge-Gerätekennung demselben Braumeister zu.

**Schon gekoppelt?** Sichere die vorhandene Konfiguration. Wähle im Home Assistant Marketplace **Braumeister Local Menu v1.0.0** oder installiere den vollständigen Ordner `custom_components/braumeister_menu/` aus diesem Release. Behalte Gerätekennung, Schlüsseldatei, YAML-Einträge und eine eventuelle SwitchBot-Zuordnung. Prüfe die Konfiguration und starte Home Assistant Core neu. Die mitgelieferte Sonderversion der Beta 25 kannst du überspringen.

**Erste Kopplung**

Erzeuge mit `openssl rand -base64 32` einen eigenen Schlüssel und speichere die einzelne Zeile im HA-Konfigurationsordner unter `esphome/crowpanel-privat/braumeister.key`. Ergänze im vorhandenen Abschnitt `braumeister_menu` in `configuration.yaml` die Zeile `crowpanel_key: !include esphome/crowpanel-privat/braumeister.key`. Prüfe die Konfiguration, starte Core neu und suche in den Entwicklerwerkzeugen nach `braumeister_menu.crowpanel_key`. Ersetze in der privaten ESPHome-Konfiguration unter `substitutions` den leeren Wert durch `brewer_pairing_key: !include crowpanel-privat/braumeister.key` und installiere das Profil mit dem vollständigen Paket.

Bei **Tasten aktiv** folgt die Belegung dem aktuellen Gerätemenü. Graue Felder sind gesperrt. **Braustart** öffnet die Rezeptauswahl. Im manuellen Betrieb schalten die mittleren Tasten Pumpe und Heizung nach Bestätigung. Einstellungen und Rezepte bearbeitest du direkt am Gerät. Die linke Taste führt zurück.

[![Rückfrage vor dem Einschalten der Heizung mit Solltemperatur und Countdown](docs/braumeister-20l-confirm-de.png)](docs/braumeister-20l-confirm-de.png)

Pumpe, Heizung, Sollwertübernahme, Rezeptauswahl und Programmschritte erfordern eine zweite Berührung. Prüfe das Gerät vor Ort. **Abbrechen**, ein Seiten- oder Quellenwechsel und das Zeitlimit von rund 7,5 Sekunden verwerfen die offene Rückfrage. Bei **Nicht bestätigt** zuerst am Braumeister prüfen, ob der Befehl ausgeführt wurde. Der Zwischenstecker bleibt eine reine Anzeige.

Die Tastenbelegung wurde für den 20L Plus mit Firmware `1.1.27` entwickelt. Für den [PLUS 50 L mit `2.0.4-rc.0`](https://github.com/omphteliba/ha-speidel-braumeister/issues/7#issuecomment-7652699954) bestätigt [PR #44](https://github.com/omphteliba/ha-speidel-braumeister/pull/44) das lokale V2-Displaybild und die daraus gelesene Temperatur in Home Assistant. Die Bedienung dieses Modells über das CrowPanel ist noch ungeprüft.

### Emulator und Screenshots

Im [Chrome-Emulator](https://danielp-1337.github.io/virtual-braumeister-atxmega256a3-emulator/?board=braumeister) **Mit HA-Bridge verbinden** und Port **4173** auswählen. Eigene HEX-Datei laden und starten. Im Projektordner in einer Python-3.12-Umgebung die folgenden Befehle mit dem Gerätenamen, dem Pfad zur privaten Schlüsseldatei und der virtuellen ID des Emulators ausführen.

```sh
python -m pip install -r tools/requirements.txt
python tools/emulator.py --host crowpanel-haus.local --key-file esphome/crowpanel-privat/api.key --device-id 0200000000000001 --language de
```

Die Beispiel-ID durch die 16-stellige virtuelle ID aus Chrome ersetzen. Das Programm lauscht lokal auf `127.0.0.1:4173`. Es verbindet die Simulation direkt mit der verschlüsselten Panel-API und leitet keine Daten an MySpeidel oder die HA-Bridge weiter. Bei **Tasten aktiv** öffnen die vier gelben Felder **Einstellungen**, **Manuell**, **Braustart** und **Rezept**. Im manuellen Betrieb geht es links mit **Abbruch** zurück. Die Belegung folgt dem Menü. Für die vollständigen Untermenüs hilft ein Blick auf das virtuelle LCD in Chrome.

Mit **Strg+C** beenden. Ohne neue Daten sperren sich die Tasten nach fünf Sekunden. Nach 20 Sekunden nutzt das Panel wieder die HA-Entitäten des Emulators. Das Programm endet nach 90 Sekunden ohne Statusmeldung, bei Verbindungsabbruch zum Panel oder nach einer Stunde.

Das [Aufnahmewerkzeug](tools/screenshot.py) erkennt die Auflösung automatisch. Für das [runde Display](docs/rotary.de.md#eigene-screenshots) verwende den eigenen Gerätenamen und `rund-api.key`. Für das 7″-Panel führe das folgende Kommando in einem eigenen Terminal aus. Die PNG-Datei liegt anschließend im Ordner `screenshots/`. Aufnahmen des Kits tragen `upgrade-kit` im Dateinamen. Wer Zugriff auf die Panel-API hat, kann den sichtbaren Inhalt auslesen. Prüfe Bilder vor dem Teilen auf persönliche Angaben.

```sh
python tools/screenshot.py --host crowpanel-haus.local --key-file esphome/crowpanel-privat/api.key
```

## Schnellerer WLAN-Start

**Mit Schnellstart und DHCP empfing das Panel alle vier Lichtzustände nach 6,80–6,89 Sekunden.** Zuvor dauerte das im selben Netz 11,61–13,23 Sekunden. Beide Profile aktivieren [ESPHome Fast Connect](https://esphome.io/components/wifi/). Das Panel speichert den letzten Zugangspunkt und Kanal im Flash und versucht nach dem Einschalten zuerst diese Verbindung. Schlägt sie fehl, sucht es erneut nach dem WLAN.

| Konfiguration | IPv4-Adresse bereit | Alle vier Lichtzustände empfangen |
| --- | ---: | ---: |
| Bisherige Firmware mit DHCP | 10,72–11,14 s | 11,61–13,23 s |
| **Schnellstart mit DHCP (Standard)** | **6,08–6,28 s** | **6,80–6,89 s** |
| Schnellstart mit [fester IPv4-Adresse](#optionale-feste-ipv4-adresse) | 4,31–4,61 s | 6,78–7,02 s |

Beginne mit DHCP. Mit fester IP entfiel die DHCP-Anfrage, die in einer separaten Messung 1,53–1,55 Sekunden dauerte. Die IP-Adresse stand früher bereit. Home Assistant lieferte die Lichtzustände in beiden Varianten etwa gleich schnell. Eine Reservierung allein erfordert weiterhin eine DHCP-Anfrage.

Die Spannen stammen aus je zwei Neustarts über USB auf einem DIS08070H V3.0 mit ESPHome 2026.11.3. Die Messung begann beim Freigeben des Reset-Pins. Das serielle Protokoll erfasste die IP-Adresse und den letzten der vier Lichtzustände. Die Anzeige aktualisiert sich alle 500 ms. Bei beiden Starts mit fester IP war ein zweiter Verbindungsversuch nötig. Die Zeiten hängen von Zugangspunkt und Home Assistant ab.

## Zwischen Hell und Dunkel wechseln

Beide Ansichten sind in jedem Sprachprofil enthalten. Tippe direkt links neben der Prozentanzeige auf **Hell** oder **Dunkel**. Die Taste zeigt das Ziel des Wechsels. Das funktioniert auch ohne WLAN und lässt die Lampen und die Helligkeit unverändert.

- **Auswahl speichern.** Beim ersten Start ist das Panel dunkel. Warte nach einem Wechsel fünf Sekunden, bevor du den Strom trennst, damit das Gerät die Auswahl speichern kann.
- **Über Home Assistant umschalten.** Aktiviere auf der Geräteseite **Heller Modus** für die helle Ansicht oder deaktiviere ihn für die dunkle. Der Schalter folgt der Auswahl am Display.
- **Helligkeit anpassen.** Tippe auf die Prozentanzeige, um zwischen 75 %, 42 %, 18 % und 100 % zu wechseln. Die Hintergrundbeleuchtung startet bei jedem Neustart mit 75 %.

## Sprache auswählen

| Profil | Uhrzeit und Datum | Voreinstellungen |
| --- | --- | --- |
| [Deutsch](esphome/crowpanel-haus.yaml) | 24 Stunden, Wochentag, Tag und Monat | Europe/Berlin, °C |
| [Englisch (USA)](esphome/crowpanel-home.yaml) | 12 Stunden, AM/PM, MM/TT/JJJJ | America/New_York, °F |

Pro Panel genügt ein Profil. Im US-Profil heißt die Taste **Light** oder **Dark** und der Schalter in Home Assistant **Light mode**.

**Schon ein Panel im Einsatz?** Aktualisiere das Profil und den kompletten Ordner `esphome/crowpanel/` zusammen. Die Ansichten brauchen neue Beschriftungen aus dem Profil. Übernimm deinen bisherigen Gerätenamen, die Entitäten, die Zeitzone, die Temperatureinheit und gegebenenfalls die eigene Netzwerkkonfiguration. Behalte die API- und OTA-Schlüssel bei.

## Dateien vorbereiten

Kopiere das gewünschte Profil, den gesamten Ordner `esphome/crowpanel/` und die WLAN-Datei in dein Home-Assistant-Konfigurationsverzeichnis. Die folgende Struktur zeigt das deutsche Profil. Die relativen Pfade sind wichtig.

```text
Home-Assistant-Konfigurationsverzeichnis/
├── secrets.yaml                     vorhanden, privat
├── crowpanel-wlan.yaml              aus diesem Repository
└── esphome/
    ├── crowpanel-haus.yaml          oder crowpanel-home.yaml
    ├── crowpanel/
    │   ├── dashboard.yaml
    │   ├── braumeister/             inklusive softkeys.h und aller YAML-Dateien
    │   └── mara-x/                  YAML-Dateien, C++-Header und beide Zifferblätter
    └── crowpanel-privat/            privat
        ├── api.key
        ├── ota.key
        └── braumeister.key          optional für die Bedienung des 20L Plus
```

1. In der zentralen `secrets.yaml` müssen `wifi_ssid` und `wifi_password` für ein 2,4-GHz-Netz stehen, in dem Home Assistant das Panel erreichen kann. Die [WLAN-Datei](crowpanel-wlan.yaml) liest diese Einträge aus dem gleichen Verzeichnis. Eine getrennte `esphome/secrets.yaml` kann bestehen bleiben.
2. Erzeuge für ein neues Gerät zwei unabhängige Werte, zum Beispiel mit zwei lokalen Aufrufen von `openssl rand -base64 32`. Speichere jeweils eine Zeile in `api.key` für die API-Verschlüsselung und in `ota.key` für WLAN-Updates. Bei einem vorhandenen Panel behältst du die bisherigen Schlüssel. Sichere sie privat.
3. Passe im gewählten Profil unter `substitutions` den Gerätenamen, die Zeitzone und die sieben Beispiel-Entitäten an. Die Temperaturquellen müssen dieselbe Einheit liefern. Setze `temperature_unit` passend auf `"C"` oder `"F"`. Das Panel übernimmt die Zahlen ohne Umrechnung.
4. Bearbeite deine persönliche Kopie auf dem Home-Assistant-Server. Zugangsdaten, Firmwaredateien und persönliche Zuordnungen gehören in eine private Sicherung.

| Eingabe | Quelle in Home Assistant |
| --- | --- |
| `indoor_temperature`, `indoor_humidity` | Numerische Sensoren für Raumtemperatur und relative Luftfeuchte |
| `outdoor_weather` | Wetter-Entität mit Zustand für das Wettersymbol und Attribut `temperature` für die Außentemperatur |
| `living_room_light`, `dining_room_light`, `kitchen_light`, `hallway_light` | Vier Lampen oder Lichtgruppen |

### Optionale feste IPv4-Adresse

1. Reserviere beim DHCP-Server eine eindeutige Adresse für die WLAN-MAC des Panels oder wähle eine freie Adresse außerhalb des Vergabebereichs. Bei einem vorhandenen Panel vereinfacht die bisherige Adresse das WLAN-Update.
2. Erstelle für das deutsche Profil `esphome/crowpanel-privat/crowpanel-haus-network.yaml` oder für das US-Profil `esphome/crowpanel-privat/crowpanel-home-network.yaml`. Ersetze **alle** Beispielwerte durch die Angaben deines Netzes.

   ```yaml
   wifi:
     manual_ip:
       static_ip: 192.0.2.10
       gateway: 192.0.2.1
       subnet: 255.255.255.0
       dns1: 192.0.2.2
   ```

3. Entferne im Geräteprofil unter `packages` das Kommentarzeichen vor `network: !include`. Prüfe und installiere die Konfiguration. Die Netzwerkdatei bleibt privat.

Die WLAN-Einrichtung über USB ändert die Zugangsdaten. Die feste IP bleibt erhalten. Passe vor einem Subnetzwechsel die private Datei an oder kommentiere die Zeile `network` wieder aus und installiere die Firmware für DHCP neu. Der Schnellstart bleibt in beiden Fällen aktiv. Ist das Panel nicht erreichbar, nutze ein USB-Datenkabel.

## Installation und Kopplung

1. Prüfe das Profil im ESPHome Device Builder. Beim ersten Erstellen werden Roboto und Material Design Icons heruntergeladen.
2. Schließe das Panel mit einem USB-Datenkabel an. Wähle **Install → Plug into this computer → Open USB flasher → Connect & install** und dann den CH340-Anschluss. Lass den Tab bis zur Erfolgsmeldung sichtbar. Für den Betrieb ist eine Versorgung mit 5 V und 2 A vorgesehen.
3. Richte das erkannte Panel in Home Assistant unter **Einstellungen → Geräte & Dienste → ESPHome** mit dem Wert aus `api.key` ein. Bei Bedarf kannst du es über seine IP-Adresse hinzufügen.
4. Erlaube dem vertrauenswürdigen Gerät, Home-Assistant-Aktionen auszuführen. Diese Freigabe umfasst technisch weitere Aktionen. Die Hausübersicht verwendet `light.toggle` für die vier konfigurierten Lichter. Die Mara-X-Seite verwendet nach Bestätigung `switch.turn_on` oder `switch.turn_off` für die Kaffeemaschine. Bei gekoppeltem 20L Plus kommt `braumeister_menu.crowpanel_key` hinzu.
5. Prüfe Uhrzeit, Wettersymbol und alle drei Messwerte. Wechsle die Ansicht. Tippe zweimal auf eine Lichttaste und warte jeweils auf die Rückmeldung, damit die Lampe danach wieder im Ausgangszustand ist.

Sobald Home Assistant „An“ meldet, wird die Raumkachel gelb und der Schalter wandert nach rechts. Fehlt ein Wert, zeigt das Panel `--` an. Bei fehlender Verbindung oder unbekanntem Lichtzustand sendet ein Tipp keinen Schaltbefehl.

Für Updates wähle **Install → On the network**. Lass das Panel am Strom, bis im Protokoll **Boot seems successful** steht. Die Meldung kommt etwa eine Minute nach dem Neustart. Ein Hardware-Reset oder Stromausfall davor kann die [vorherige Firmware wiederherstellen](https://esphome.io/components/safe_mode/).

## Diagnose

| Meldung oder Symptom | Prüfung |
| --- | --- |
| Upgrade-Kit ohne Bild | Prüfe die Bild-Entität in Home Assistant, die [Adresse und Zuordnung](#upgrade-kit-einrichten) und ob die Integration eine Anmeldung oder Zertifikatsprüfung anfordert. |
| „WLAN per USB einrichten“ | Die Meldung erscheint nach 30 Sekunden ohne WLAN. Das Panel versucht es weiter. Über [ESPHome Web](https://web.esphome.io/) und [Improv Serial](https://esphome.io/components/improv_serial/) lässt sich WLAN per USB einrichten. Die YAML-Dateien bleiben dabei unverändert. Das Panel öffnet keinen Hotspot. |
| „Warte auf HA“ | Das Panel ist im WLAN. Prüfe die Erreichbarkeit von Home Assistant, den API-Schlüssel und die ESPHome-Integration. Im seriellen Protokoll zeigt die IP-Adresse die WLAN-Verbindung an. |
| Die Anzeige folgt den Lampen, ein Tipp bewirkt aber nichts | Prüfe die Aktionsfreigabe und die vier Licht-Entitäten. |
| `NO_MEMORY` beim API-Verbindungsaufbau | Mit `lvgl.buffer_size: 100%` liegt der 768.000 Byte große RGB565-Zeichenpuffer im PSRAM. Bei 25 % konnte er internen RAM belegen, der für die verschlüsselte API benötigt wird. |
| Warnungen zu GPIO19 und GPIO20 | Der GT911 nutzt beide Pins für I²C. Beim Start wird der USB-D+-Pull-up an GPIO20 abgeschaltet. Für den seriellen Zugriff dient der separate CH340 an UART0 mit 115200 Baud. |

ESPHome 2026.11.3 weist auf den Speicherbedarf des OTA-Passworts hin. Die Konfiguration behält das bisherige Verfahren für das vorhandene Panel bei. Die API hat einen eigenen Verschlüsselungsschlüssel.

Für den getesteten Mischbetrieb am Access Point nutzt das Panel WPA2 mit deaktiviertem WPA3-SAE. Diese Einstellung steht in der gemeinsamen Konfiguration. Das Projekt ändert keine Routereinstellungen.

## Geprüfter Stand

Die Gerätetests auf dem DIS08070H V3.0 mit ESPHome 2026.11.3 liefen mit der deutschen Installation. Beim Test der Mara-X-Seite wurden die Werte mit der Originalkarte verglichen. Navigation und Abbrechen wurden am Touchscreen geprüft. Die Bezugserkennung und die Schaltlogik wurden mit simulierten Eingaben getestet. Der Schalter in Home Assistant folgte jedem Wechsel. Nach einem WLAN-Update erschien wieder die gespeicherte helle Ansicht. Frühere Tests umfassten WLAN-Start, Uhrzeit, Messwerte, Flurlicht und Helligkeit. Die öffentlichen Profile enthalten Beispiel-Entitäten. Die englische Variante wurde bisher in Software geprüft.

Am Touchscreen funktionierte **20L Plus → Emulator → Upgrade-Kit → 20L Plus**. Das Bild und der separate Sensor des Kits zeigten mit Speidel Braumeister v3.4.1 jeweils 21,8 °C. Der Emulator war dabei gestoppt. Der Quellenwechsel sendete keine Bedienbefehle an die Steuerungen.

Am echten 20L Plus wurden **Manuell**, die Heizungsrückfrage, **Abbrechen** und die Rückkehr zum Hauptmenü getestet. Die Aufnahmen stammen direkt vom deutschsprachigen Panel. Die [Softwaretests des Menüadapters](homeassistant/README.md#offline-tests) nutzen simulierte Bridge-Antworten.

Die folgenden Befehle prüfen in einer virtuellen Python-Umgebung mit Internetzugang alle drei Profile. ESPHome erzeugt C++ mit temporären Testdaten für DHCP ohne Kopplung sowie für DHCP und feste IPv4 mit Kopplung. Dabei wird keine Firmware kompiliert oder installiert.

```sh
python -m pip install esphome==2026.11.3
python tools/check.py
```

Den Drehregler kannst du mit einem C++17-Compiler ohne Hardware testen.

```sh
c++ -std=c++17 tools/test_rotary.cpp -o test_rotary
./test_rotary
```

Die [C++17-Tests](README.md#verification) laufen ohne Panel. Sie prüfen unter anderem die Quellenauswahl, zulässige Bildpfade, verspätete Antworten und erneute Abrufe nach einem Fehler.

## Quellen und Lizenz

Die [Bildnachweise der 3D-Serie](docs/3d/README.de.md#bildnachweise) nennen die Elecrow-Modelle und erklären, wie die Aufnahmen entstanden sind.

[Elecrow-Handbuch](https://media-cdn.elecrow.com/wiki/esp32-display-702727-intelligent-touch-screen-wi-fi26ble-800480-hmi-display.html) · [Pinbelegung und Timing für V3.0](https://github.com/esphome/devices.esphome.io/pull/1494/files) · [ESPHome-LVGL-Zeichenpuffer](https://esphome.io/components/lvgl/#choosing-a-buffer-size)

Für den Projektcode und die Dokumentation gilt die [MIT-Lizenz](LICENSE). Der mitgelieferte Menüadapter enthält die [MIT-Lizenz des Ausgangsprojekts](homeassistant/custom_components/braumeister_menu/LICENSE). Die Zifferblätter stammen aus der [Mara-X-Karte](https://github.com/DanielP-1337/lelit-mara-x-firehd). Die [MIT-Lizenzhinweise](esphome/crowpanel/mara-x/mara_x.h) liegen im Paket. ESPHome, LVGL und die beim Erstellen geladenen Schriftarten behalten ihre jeweiligen Lizenzen.

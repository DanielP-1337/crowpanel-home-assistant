# CrowPanel für Home Assistant

[English (US)](README.md) · [Deutsch](README.de.md) · [MIT-Lizenz](LICENSE)

Diese Hausübersicht läuft mit ESPHome und LVGL auf dem **Elecrow CrowPanel 7″ V3.0 (DIS08070H)**. Sie zeigt Uhrzeit, Datum, Verbindungsstatus, Raumtemperatur, Luftfeuchte und Außentemperatur. Vier Tasten schalten Lichtgruppen und zeigen die Rückmeldungen von Home Assistant an.

Die [gemeinsame Konfiguration](esphome/crowpanel/dashboard.yaml) ist für das klassische ESP32-S3-Modell mit 800 × 480 Pixeln, 4 MB Flash, 8 MB Octal-PSRAM und GT911-Touchcontroller ausgelegt. Prüfe vor dem Installieren die Version der Platine.

## Schnellerer WLAN-Start

**Mit Schnellstart und DHCP empfing das Panel alle vier Lichtzustände nach 6,80–6,89 Sekunden.** Zuvor dauerte das im selben Netz 11,61–13,23 Sekunden. Beide Profile aktivieren [ESPHome Fast Connect](https://esphome.io/components/wifi/). Das Panel speichert den letzten Zugangspunkt und Kanal im Flash und versucht nach dem Einschalten zuerst diese Verbindung. Schlägt sie fehl, sucht es erneut nach dem WLAN.

| Konfiguration | IPv4-Adresse bereit | Alle vier Lichtzustände empfangen |
| --- | ---: | ---: |
| Bisherige Firmware mit DHCP | 10,72–11,14 s | 11,61–13,23 s |
| **Schnellstart mit DHCP (Standard)** | **6,08–6,28 s** | **6,80–6,89 s** |
| Schnellstart mit [fester IPv4-Adresse](#optionale-feste-ipv4-adresse) | 4,31–4,61 s | 6,78–7,02 s |

Beginne mit DHCP. Mit fester IP entfiel die DHCP-Anfrage, die in einer separaten Messung 1,53–1,55 Sekunden dauerte. Die IP-Adresse stand früher bereit. Home Assistant lieferte die Lichtzustände in beiden Varianten etwa gleich schnell. Eine Reservierung allein erfordert weiterhin eine DHCP-Anfrage.

Die Spannen stammen aus je zwei Neustarts über USB auf einem DIS08070H V3.0 mit ESPHome 2026.11.3. Die Messung begann beim Freigeben des Reset-Pins. Das serielle Protokoll erfasste die IP-Adresse und den letzten der vier Lichtzustände. Die Anzeige aktualisiert sich alle 500 ms. Bei beiden Starts mit fester IP war ein zweiter Verbindungsversuch nötig. Die Zeiten hängen von Zugangspunkt und Home Assistant ab.

## Sprache auswählen

| Profil | Uhrzeit und Datum | Voreinstellungen |
| --- | --- | --- |
| [Deutsch](esphome/crowpanel-haus.yaml) | 24 Stunden, TT.MM.JJJJ | Europe/Berlin, °C |
| [Englisch (USA)](esphome/crowpanel-home.yaml) | 12 Stunden, AM/PM, MM/TT/JJJJ | America/New_York, °F |

Pro Panel genügt ein Profil. Die Symbole, die Verbindungsanzeige und die Akzente für eingeschaltete Lampen haben 96,5 bis 96,9 % HSV-Sättigung. Die Taste oben rechts wechselt die Hintergrundbeleuchtung zwischen 75 %, 42 %, 18 % und 100 %. Jeder Neustart beginnt bei 75 %.

## Dateien vorbereiten

Kopiere das gewünschte Profil, die gemeinsame Konfiguration und die WLAN-Datei in dein Home-Assistant-Konfigurationsverzeichnis. Die folgende Struktur zeigt das deutsche Profil. Die relativen Pfade sind wichtig.

```text
Home-Assistant-Konfigurationsverzeichnis/
├── secrets.yaml                     vorhanden, privat
├── crowpanel-wlan.yaml              aus diesem Repository
└── esphome/
    ├── crowpanel-haus.yaml          oder crowpanel-home.yaml
    ├── crowpanel/
    │   └── dashboard.yaml
    └── crowpanel-privat/            privat
        ├── api.key
        └── ota.key
```

1. In der zentralen `secrets.yaml` müssen `wifi_ssid` und `wifi_password` für ein 2,4-GHz-Netz stehen, in dem Home Assistant das Panel erreichen kann. Die [WLAN-Datei](crowpanel-wlan.yaml) liest diese Einträge aus dem gleichen Verzeichnis. Eine getrennte `esphome/secrets.yaml` kann bestehen bleiben.
2. Erzeuge für ein neues Gerät zwei unabhängige Werte, zum Beispiel mit zwei lokalen Aufrufen von `openssl rand -base64 32`. Speichere jeweils eine Zeile in `api.key` für die API-Verschlüsselung und in `ota.key` für WLAN-Updates. Bei einem vorhandenen Panel behältst du die bisherigen Schlüssel. Sichere sie privat.
3. Passe im gewählten Profil unter `substitutions` den Gerätenamen, die Zeitzone und die sieben Beispiel-Entitäten an. Die Temperaturquellen müssen dieselbe Einheit liefern. Setze `temperature_unit` passend auf `"C"` oder `"F"`. Das Panel übernimmt die Zahlen ohne Umrechnung.
4. Bearbeite deine persönliche Kopie auf dem Home-Assistant-Server. Zugangsdaten, Firmwaredateien und persönliche Zuordnungen gehören in eine private Sicherung.

| Eingabe | Quelle in Home Assistant |
| --- | --- |
| `indoor_temperature`, `indoor_humidity` | Numerische Sensoren für Raumtemperatur und relative Luftfeuchte |
| `outdoor_weather` | Wetter-Entität mit numerischem Attribut `temperature` |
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
4. Erlaube dem vertrauenswürdigen Gerät, Home-Assistant-Aktionen auszuführen. Diese Freigabe umfasst technisch weitere Aktionen. Die Hausübersicht verwendet ausschließlich `light.toggle` für die vier konfigurierten Lichter.
5. Prüfe Uhrzeit und Messwerte. Tippe zweimal auf eine Lichttaste und warte jeweils auf die Rückmeldung. Für spätere Updates wähle **Install → On the network**.

Bei „An“ leuchten Symbol, Zustand und Schalter goldorange. Fehlt ein Wert, zeigt das Panel `--` an. Bei fehlender Verbindung oder unbekanntem Lichtzustand sendet ein Tipp keinen Schaltbefehl. Die Helligkeit lässt sich weiterhin am Panel regeln.

## Diagnose

| Meldung oder Symptom | Prüfung |
| --- | --- |
| „WLAN per USB einrichten“ | Die Meldung erscheint nach 30 Sekunden ohne WLAN. Das Panel versucht es weiter. Über [ESPHome Web](https://web.esphome.io/) und [Improv Serial](https://esphome.io/components/improv_serial/) lässt sich WLAN per USB einrichten. Die YAML-Dateien bleiben dabei unverändert. Das Panel öffnet keinen Hotspot. |
| „Warte auf Home Assistant“ | Prüfe API-Schlüssel, Netzwerk und ESPHome-Integration. Im seriellen Protokoll zeigt die zugeteilte IP-Adresse die WLAN-Verbindung an. |
| Die Anzeige folgt den Lampen, ein Tipp bewirkt aber nichts | Prüfe die Aktionsfreigabe und die vier Licht-Entitäten. |
| `NO_MEMORY` beim API-Verbindungsaufbau | Mit `lvgl.buffer_size: 100%` liegt der 768.000 Byte große RGB565-Zeichenpuffer im PSRAM. Bei 25 % konnte er internen RAM belegen, der für die verschlüsselte API benötigt wird. |
| Warnungen zu GPIO19 und GPIO20 | Der GT911 nutzt beide Pins für I²C. Beim Start wird der USB-D+-Pull-up an GPIO20 abgeschaltet. Für den seriellen Zugriff dient der separate CH340 an UART0 mit 115200 Baud. |

ESPHome 2026.11.3 weist auf den Speicherbedarf des OTA-Passworts hin. Die Konfiguration behält das bisherige Verfahren für das vorhandene Panel bei. Die API hat einen eigenen Verschlüsselungsschlüssel.

Für den getesteten Mischbetrieb am Access Point nutzt das Panel WPA2 mit deaktiviertem WPA3-SAE. Diese Einstellung steht in der gemeinsamen Konfiguration. Das Projekt ändert keine Routereinstellungen.

## Geprüfter Stand

Die deutsche Hausübersicht wurde mit ESPHome 2026.11.3 auf dem DIS08070H V3.0 erprobt. Geprüft wurden Neustart, Uhrzeit, drei Messwerte, Ein- und Ausschalten des Flurlichts, Helligkeitssteuerung und ein verschlüsseltes WLAN-Update. Die öffentlichen Profile enthalten Beispiel-Entitäten. Die englische Variante wurde noch nicht auf dem Gerät getestet.

Die folgenden Befehle in einer virtuellen Python-Umgebung mit Internetzugang prüfen beide Profile mit DHCP und fester IPv4-Adresse. Sie erzeugen den C++-Quellcode mit temporären Testdaten. Dabei wird keine Firmware kompiliert oder installiert.

```sh
python -m pip install esphome==2026.11.3
python tools/check.py
```

## Quellen und Lizenz

[Elecrow-Handbuch](https://media-cdn.elecrow.com/wiki/esp32-display-702727-intelligent-touch-screen-wi-fi26ble-800480-hmi-display.html) · [Pinbelegung und Timing für V3.0](https://github.com/esphome/devices.esphome.io/pull/1494/files) · [ESPHome-LVGL-Zeichenpuffer](https://esphome.io/components/lvgl/#choosing-a-buffer-size)

Für den Projektcode und die Dokumentation gilt die [MIT-Lizenz](LICENSE). ESPHome, LVGL und die beim Erstellen geladenen Schriftarten behalten ihre jeweiligen Lizenzen.

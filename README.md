# CrowPanel Home Assistant

[English (US)](README.md) · [Deutsch](README.de.md) · [MIT license](LICENSE)

Turn an **Elecrow CrowPanel 7-inch V3.0 (DIS08070H)** into a Home Assistant touchscreen with ESPHome and LVGL. The 800 × 480 dashboard shows the time, date, connection status, indoor temperature, humidity, and outdoor temperature. Four room buttons control lights and reflect their actual state in Home Assistant.

The [shared dashboard](esphome/crowpanel/dashboard.yaml) targets the classic ESP32-S3 board with **4 MB of flash, 8 MB of octal PSRAM, and a GT911 touch controller**. Check your board revision before flashing.

## Choose a profile

| Profile | Clock and date | Defaults |
| --- | --- | --- |
| [English (US)](esphome/crowpanel-home.yaml) | 12-hour clock, AM/PM, MM/DD/YYYY | America/New_York, °F |
| [Deutsch](esphome/crowpanel-haus.yaml) | 24-hour clock, DD.MM.YYYY | Europe/Berlin, °C |

Install **one** profile per panel. Both profiles use the same hardware settings, dark navy background, and high-saturation accents. Tap the upper-right button to cycle through 75%, 42%, 18%, and 100% backlight brightness. Each boot starts at 75%.

## Set up the files

Copy the selected profile, the shared dashboard, and the Wi-Fi helper into the Home Assistant configuration directory. The example uses the English profile. Preserve the directory layout so ESPHome can resolve the relative includes.

```text
Home Assistant configuration directory/
├── secrets.yaml                     existing, private
├── crowpanel-wlan.yaml              from this repository
└── esphome/
    ├── crowpanel-home.yaml          or crowpanel-haus.yaml
    ├── crowpanel/
    │   └── dashboard.yaml
    └── crowpanel-privat/            private
        ├── api.key
        └── ota.key
```

1. In your existing Home Assistant `secrets.yaml`, set `wifi_ssid` and `wifi_password` for a 2.4 GHz network that Home Assistant can reach. The [Wi-Fi helper](crowpanel-wlan.yaml) reads those names from the file beside it. Leave any separate ESPHome secrets file in place.
2. For a new device, generate **two independent values** by running `openssl rand -base64 32` twice locally. Put one value on a single line in `api.key` for API encryption and the other in `ota.key` for OTA updates. For an existing device, reuse its keys. Back them up privately.
3. Edit `substitutions` in the selected profile. Set your time zone, a unique node name, and the seven example entity IDs. Set `temperature_unit` to `"C"` or `"F"` to match both sources. The panel displays the values it receives without converting them.
4. Keep credentials, generated firmware, and local configuration changes out of public commits. Edit the deployment copy on your Home Assistant host.

| Input | Home Assistant source |
| --- | --- |
| `indoor_temperature`, `indoor_humidity` | Numeric temperature and relative humidity sensors |
| `outdoor_weather` | A weather entity with a numeric `temperature` attribute |
| `living_room_light`, `dining_room_light`, `kitchen_light`, `hallway_light` | Four light entities or light groups |

## Flash and pair

1. In ESPHome Device Builder, validate the selected profile. The first build downloads Roboto and Material Design Icons.
2. Connect the panel with a USB data cable. Select **Install → Plug into this computer → Open USB flasher → Connect & install** and choose the CH340 serial port. Keep the flasher tab visible until it finishes. The board uses a 5 V, 2 A supply.
3. In Home Assistant, open **Settings → Devices & services → ESPHome** and configure the discovered device using the value in `api.key`. If discovery fails, enter the panel's IP address.
4. Enable **Allow the device to perform Home Assistant actions** for this trusted panel to use the light buttons. The permission covers more actions than the four `light.toggle` calls in this dashboard.
5. Check the clock and all three readings. Tap a light button twice to verify both transitions and return the light to its previous state. For future updates, choose **Install → On the network**.

The bulb, status text, and switch turn amber when Home Assistant confirms the light is on. A missing state appears as `--`. The panel ignores light taps while disconnected or while that light's state is unknown. The backlight button still works offline.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| **Set up Wi-Fi over USB** | After 30 seconds offline, this prompt appears while retries continue. Connect through [ESPHome Web](https://web.esphome.io/) and use [Improv Serial](https://esphome.io/components/improv_serial/) to configure Wi-Fi. USB provisioning leaves the YAML files unchanged. No fallback hotspot is enabled. |
| **Waiting for Home Assistant** | Check API pairing, network reachability, and the encryption key. A USB connection alone says nothing about Wi-Fi. Look for an IP address in the serial log. |
| Lights update on screen but taps have no effect | Check the device's action permission and the four light IDs in the profile. |
| API handshake reports `NO_MEMORY` | Keep `lvgl.buffer_size: 100%`. On this board the 768,000-byte RGB565 draw buffer uses PSRAM. A smaller 25% buffer could occupy internal RAM needed for the encrypted API. |
| GPIO19 and GPIO20 warnings | The GT911 uses these pins for I²C. The early boot hook releases the USB D+ pull-up on GPIO20. Use the separate CH340 bridge on UART0 at 115200 baud. |

ESPHome 2026.11.3 also warns about the memory cost of the OTA password. This configuration keeps the existing password-based setup for compatibility with the deployed panel. The native API uses a separate encryption key.

The tested build uses WPA2 with WPA3-SAE disabled on the panel for compatibility with a mixed-mode access point. The setting is in the shared dashboard. No router changes are part of this project.

## Verification

The German dashboard was tested on a DIS08070H V3.0 with ESPHome 2026.11.3. Checks included a restart, time synchronization, all three readings, a round trip on the hallway light, touch brightness control, and an encrypted OTA update. The public profiles replace site-specific entities with examples. The US English layout has not been tested on physical hardware.

To validate both profiles and generate C++ with temporary credentials, run the following in a Python virtual environment with internet access.

```sh
python -m pip install esphome==2026.11.3
python tools/check.py
```

The check uses a temporary copy of the public configuration. It stops before firmware compilation and flashing.

## Hardware references and license

[Elecrow board guide](https://media-cdn.elecrow.com/wiki/esp32-display-702727-intelligent-touch-screen-wi-fi26ble-800480-hmi-display.html) · [DIS08070H V3.0 pin and timing reference](https://github.com/esphome/devices.esphome.io/pull/1494/files) · [ESPHome LVGL draw buffers](https://esphome.io/components/lvgl/#choosing-a-buffer-size)

Project code and documentation are available under the [MIT License](LICENSE). ESPHome, LVGL, and the fonts downloaded at build time retain their respective licenses.

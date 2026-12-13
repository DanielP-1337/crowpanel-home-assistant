# CrowPanel Home Assistant

[English (US)](README.md) · [Deutsch](README.de.md) · [MIT license](LICENSE)

Turn an **Elecrow CrowPanel 7-inch V3.0 (DIS08070H)** into a Home Assistant touchscreen with ESPHome and LVGL. Switch between two layouts with a tap, check the weather and indoor conditions, and control four rooms. [Fast Connect](#faster-wi-fi-at-startup) brings live light states back in about seven seconds on the test network.

| Dark mode · four tall tiles | Light mode · two rows of wide buttons |
| :---: | :---: |
| [![Dark dashboard with four room tiles in a row](docs/dashboard-dark-en.png)](docs/dashboard-dark-en.png) | [![Light dashboard with four room buttons in a two-by-two grid](docs/dashboard-light-en.png)](docs/dashboard-light-en.png) |

*800 × 480 previews with sample readings. Select either image to see it at full size.*

The [shared dashboard](esphome/crowpanel/dashboard.yaml) targets the classic ESP32-S3 board with **4 MB of flash, 8 MB of octal PSRAM, and a GT911 touch controller**. Check your board revision before flashing.

## Faster Wi-Fi at startup

**The panel received all four light states in 6.80–6.89 seconds with Fast Connect and DHCP**, down from 11.61–13.23 seconds on the same network. Both profiles enable [ESPHome Fast Connect](https://esphome.io/components/wifi/) by default. The panel saves the last access point and channel in flash, tries them first after power-up, and scans if that attempt fails.

| Startup configuration | IPv4 address ready | All four light states received |
| --- | ---: | ---: |
| Previous firmware with DHCP | 10.72–11.14 s | 11.61–13.23 s |
| **Fast Connect with DHCP (default)** | **6.08–6.28 s** | **6.80–6.89 s** |
| Fast Connect with [static IPv4](#optional-static-ipv4) | 4.31–4.61 s | 6.78–7.02 s |

Start with DHCP. A static IP skipped the DHCP exchange, which took 1.53–1.55 seconds in a separate trace. It gave the panel an IP address sooner, but Home Assistant delivered the light states at about the same time. A DHCP reservation alone still requires a DHCP exchange.

These are the ranges from two USB resets per configuration on one DIS08070H V3.0 running ESPHome 2026.11.3. Timing began when reset was released. The serial log recorded the IP address and the last of the four light states. The screen refreshes every 500 ms. Both static IP runs needed a retry after the first connection attempt. Results depend on the access point and Home Assistant.

## Switch between light and dark mode

Both layouts ship in each language profile. Tap **Light** or **Dark** just left of the brightness percentage. The label shows the mode you can switch to. The change works offline and leaves room lights and brightness alone.

- **Remember the layout.** The first boot starts in dark mode. After a change, allow five seconds for the panel to save your choice before unplugging it.
- **Switch from Home Assistant.** On the device page, turn **Light mode** on for the light layout or off for the dark layout. The switch follows taps on the screen.
- **Adjust brightness separately.** Tap the percentage to cycle through 75%, 42%, 18%, and 100%. The backlight starts at 75% on each boot.

## Choose a profile

| Profile | Clock and date | Defaults |
| --- | --- | --- |
| [English (US)](esphome/crowpanel-home.yaml) | 12-hour clock, AM/PM, MM/DD/YYYY | America/New_York, °F |
| [Deutsch](esphome/crowpanel-haus.yaml) | 24-hour clock, weekday, day and month | Europe/Berlin, °C |

Install **one** profile per panel. The German profile labels the theme button **Hell** or **Dunkel** and the Home Assistant switch **Heller Modus**.

**Upgrading an existing panel?** Update the profile and `esphome/crowpanel/dashboard.yaml` together. The layouts use new label substitutions. Copy your existing node name, entity IDs, time zone, units, and any network override into the new profile. Keep the existing API and OTA keys.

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
| `outdoor_weather` | A weather entity whose state sets the weather icon and whose `temperature` attribute supplies the outdoor reading |
| `living_room_light`, `dining_room_light`, `kitchen_light`, `hallway_light` | Four light entities or light groups |

### Optional static IPv4

1. Reserve a unique address for the panel's Wi-Fi MAC on your DHCP server, or choose an unused address outside its pool. For an existing installation, reserving its current address keeps OTA updates simple.
2. Create `esphome/crowpanel-privat/crowpanel-home-network.yaml` for the US profile or `esphome/crowpanel-privat/crowpanel-haus-network.yaml` for the German profile. Replace **every** example value below with your own network settings.

   ```yaml
   wifi:
     manual_ip:
       static_ip: 192.0.2.10
       gateway: 192.0.2.1
       subnet: 255.255.255.0
       dns1: 192.0.2.2
   ```

3. Uncomment the `network: !include` line under `packages` in your device profile, validate, and install. Keep the network file private.

USB Wi-Fi setup changes the network credentials but leaves the static address in place. Before switching subnets, update the private file or comment out the `network` line and reinstall to restore DHCP. Fast Connect works either way. If the panel is unreachable, use a USB data cable.

## Flash and pair

1. In ESPHome Device Builder, validate the selected profile. The first build downloads Roboto and Material Design Icons.
2. Connect the panel with a USB data cable. Select **Install → Plug into this computer → Open USB flasher → Connect & install** and choose the CH340 serial port. Keep the flasher tab visible until it finishes. The board uses a 5 V, 2 A supply.
3. In Home Assistant, open **Settings → Devices & services → ESPHome** and configure the discovered device using the value in `api.key`. If discovery fails, enter the panel's IP address.
4. Enable **Allow the device to perform Home Assistant actions** for this trusted panel to use the light buttons. The permission covers more actions than the four `light.toggle` calls in this dashboard.
5. Check the clock, weather icon, and all three readings. Switch layouts. Tap a room button twice, waiting for each response, to verify both transitions and return the light to its previous state.

Home Assistant confirms when a light turns on. Its tile turns yellow and the switch moves to the right. The panel shows `--` for missing readings or unknown light states. It ignores light taps while disconnected or while that light's state is unknown.

For updates, choose **Install → On the network**. Keep the panel powered until the log shows **Boot seems successful**, usually about a minute after restart. A hardware reset or power loss before confirmation can trigger [ESPHome's firmware rollback](https://esphome.io/components/safe_mode/).

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| **Set up Wi-Fi over USB** | After 30 seconds offline, this prompt appears while retries continue. Connect through [ESPHome Web](https://web.esphome.io/) and use [Improv Serial](https://esphome.io/components/improv_serial/) to configure Wi-Fi. USB provisioning leaves the YAML files unchanged. No fallback hotspot is enabled. |
| **Waiting for HA** | The panel has Wi-Fi. Check Home Assistant reachability, API pairing, and the encryption key. Look for an IP address in the serial log to verify Wi-Fi independently of USB. |
| Lights update on screen but taps have no effect | Check the device's action permission and the four light IDs in the profile. |
| API handshake reports `NO_MEMORY` | Keep `lvgl.buffer_size: 100%`. On this board the 768,000-byte RGB565 draw buffer uses PSRAM. A smaller 25% buffer could occupy internal RAM needed for the encrypted API. |
| GPIO19 and GPIO20 warnings | The GT911 uses these pins for I²C. The early boot hook releases the USB D+ pull-up on GPIO20. Use the separate CH340 bridge on UART0 at 115200 baud. |

ESPHome 2026.11.3 also warns about the memory cost of the OTA password. This configuration keeps the existing password-based setup for compatibility with the deployed panel. The native API uses a separate encryption key.

The tested build uses WPA2 with WPA3-SAE disabled on the panel for compatibility with a mixed-mode access point. The setting is in the shared dashboard. No router changes are part of this project.

## Verification

Hardware tests on a DIS08070H V3.0 with ESPHome 2026.11.3 used the German deployment. Touch events confirmed both layouts, and the Home Assistant switch tracked each change. The saved light layout returned after an OTA update. Earlier hardware checks covered Wi-Fi startup, time synchronization, sensor readings, hallway light control, and brightness. The public profiles use example entities. The US English layout has been checked in software only.

To validate both profiles with DHCP and static IPv4 and generate C++ with temporary credentials, run the following in a Python virtual environment with internet access.

```sh
python -m pip install esphome==2026.11.3
python tools/check.py
```

The check uses a temporary copy of the public configuration. It stops before firmware compilation and flashing.

## Hardware references and license

[Elecrow board guide](https://media-cdn.elecrow.com/wiki/esp32-display-702727-intelligent-touch-screen-wi-fi26ble-800480-hmi-display.html) · [DIS08070H V3.0 pin and timing reference](https://github.com/esphome/devices.esphome.io/pull/1494/files) · [ESPHome LVGL draw buffers](https://esphome.io/components/lvgl/#choosing-a-buffer-size)

Project code and documentation are available under the [MIT License](LICENSE). ESPHome, LVGL, and the fonts downloaded at build time retain their respective licenses.

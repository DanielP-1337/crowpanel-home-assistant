# CrowPanel Home Assistant

[English (US)](README.md) · [Deutsch](README.de.md) · [MIT license](LICENSE)

Turn an **Elecrow CrowPanel 7-inch V3.0 (DIS08070H)** into an 800 × 480 landscape touchscreen with ESPHome and LVGL. Check the weather, control four rooms, then tap **Brew** to follow a Braumeister session. The physical brewer is **view only**. You can try the four yellow keys with the [browser emulator](#try-the-four-keys-in-chrome).

[Installation](#choose-a-profile) · [Wi-Fi startup times](#faster-wi-fi-at-startup) · [Brewer setup](#connect-the-braumeister-sensors) · [Screenshots](#capture-a-screenshot) · [Troubleshooting](#troubleshooting)

## Braumeister on the second page

| Emulator · main menu | 20L Plus · recipe |
| :---: | :---: |
| [![Emulator main menu with four active yellow keys](docs/braumeister-emulator-de.png)](docs/braumeister-emulator-de.png) | [![Read-only recipe view with mash-in highlighted, three rests, a boil and hop additions](docs/braumeister-recipe-de.png)](docs/braumeister-recipe-de.png) |

*Actual 800 × 480 framebuffer captures from the German profile. Click either image for the full resolution. The clock comes from the selected brewer or simulation.*

Tap **Brew** (**Brauen**) in the home header. The source button shows **20L Plus** or **Emulator**. Tap it to switch sources. **Home** (**Haus**) returns to the dashboard. After a restart the panel opens Home with the 20L Plus selected. Home Assistant exposes the same choices as **Panel page** and **Braumeister Emulator**.

| Round tab | What it shows |
| --- | --- |
| Display | Step, target and actual temperatures, timer, progress, alerts, pump (P) and heater (H) indicators |
| Recipe | Current step and the matching device schedule, including mash-in, up to five rests, boil time and hop additions if reported |
| Power | Smart plug state, power draw and behavior after a power outage for the physical brewer |
| Status | Connection, operating mode, pump and heater states for the selected source |

The four round tabs navigate locally. The yellow keys above them accept taps only when the **local emulator** reports **Keys active**. The panel sends no commands to the physical brewer, its heater, pump or smart plug. Alerts are visual. The page uses reported values and status codes, so some recipe lists and editor details remain visible only on the controller or in Chrome.

## Home dashboard

Switch between two layouts with a tap. [Fast Connect](#faster-wi-fi-at-startup) brought all four light states back in about seven seconds on the test network.

| Dark mode · four tall tiles | Light mode · two rows of wide buttons |
| :---: | :---: |
| [![Dark dashboard with four room tiles in a row](docs/dashboard-dark-en.png)](docs/dashboard-dark-en.png) | [![Light dashboard with four room buttons in a two-by-two grid](docs/dashboard-light-en.png)](docs/dashboard-light-en.png) |

*Earlier 800 × 480 layout previews with sample readings. In the current build the connection indicator also opens the Brew page.*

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

**Upgrading an existing panel?** Update the profile and the entire `esphome/crowpanel/` folder together. The new page needs the shared packages and language files. Copy your existing node name, entity IDs, time zone, units, and any network override into the new profile. Keep the existing API and OTA keys.

## Set up the files

Copy the selected profile, the entire `esphome/crowpanel/` folder, and the Wi-Fi helper into the Home Assistant configuration directory. The example uses the English profile. Preserve the directory layout so ESPHome can resolve the relative includes.

```text
Home Assistant configuration directory/
├── secrets.yaml                     existing, private
├── crowpanel-wlan.yaml              from this repository
└── esphome/
    ├── crowpanel-home.yaml          or crowpanel-haus.yaml
    ├── crowpanel/
    │   ├── dashboard.yaml
    │   └── braumeister/             copy all six YAML files
    └── crowpanel-privat/            private
        ├── api.key
        └── ota.key
```

1. In your existing Home Assistant `secrets.yaml`, set `wifi_ssid` and `wifi_password` for a 2.4 GHz network that Home Assistant can reach. The [Wi-Fi helper](crowpanel-wlan.yaml) reads those names from the file beside it. Leave any separate ESPHome secrets file in place.
2. For a new device, generate **two independent values** by running `openssl rand -base64 32` twice locally. Put one value on a single line in `api.key` for API encryption and the other in `ota.key` for OTA updates. For an existing device, reuse its keys. Back them up privately.
3. Edit `substitutions` in the selected profile. Set your time zone and a unique node name, then replace the seven example entity IDs. Set `temperature_unit` to `"C"` or `"F"` to match both sources. The panel displays the values it receives without converting them.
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

## Connect the Braumeister sensors

For the physical brewer, first confirm that the [Speidel Braumeister integration](https://github.com/omphteliba/ha-speidel-braumeister) reports current data in Home Assistant. The panel renders its own LVGL version of the Braumeister Display-Card. It needs no browser on the ESP32.

1. Open [entities.yaml](esphome/crowpanel/braumeister/entities.yaml) in your deployment copy. Replace the sample IDs with your own. The `bm_real_*` entries belong to the brewer. The `bm_emu_*` entries are optional read-only sources for an emulator registered in Home Assistant.
2. Start with **connection**, **connection warning**, **current step**, **temperature** and **target**. The connection must report `online` and the warning must report `off`. The current step supplies display attributes such as `display_state_code`, `display_clock` and the P/H flags.
3. Map the remaining entities to show the recipe, device schedule, progress, alerts and smart plug readings. The recipe name and slot identify the matching schedule. Temperature readings use the reported unit. Device recipe schedules use °C. Step names supplied by Home Assistant keep their original language.

You can use the home dashboard and test the emulator without a physical brewer. Unmapped entities have no live readings. The emulator test below uses a separate temporary data source.

## Try the four keys in Chrome

Use Python 3.12 in a virtual environment on the computer running Chrome. From the repository root, install the [tool dependencies](tools/requirements.txt).

```sh
python -m pip install -r tools/requirements.txt
```

1. Open the [virtual Braumeister](https://danielp-1337.github.io/virtual-braumeister-atxmega256a3-emulator/?board=braumeister) in Chrome. Select **Connect to HA Bridge** (**Mit HA-Bridge verbinden**) and port **4173**. Load your own compatible firmware and start it. The hardware test used BrewControl 1.1.27. No firmware is included.
2. Read the 16-character virtual device ID in the Wi-Fi section. Use only a virtual ID beginning with `02`. Stop any other relay using that port first.
3. Run the command below with your panel hostname, the path to its private API key file and the virtual ID. The example ID is a placeholder. For the German profile, change the host and add `--language de`.

```sh
python tools/emulator.py --host crowpanel-home.local --key-file esphome/crowpanel-privat/api.key --device-id 0200000000000001
```

The [test relay](tools/emulator.py) listens on `127.0.0.1:4173` on this computer. It opens the emulator page on the panel after the first valid status message. It exchanges display data and key responses with the panel over the encrypted ESPHome API. It does not forward traffic to the HA Bridge or MySpeidel. The emulator dashboard in Home Assistant can therefore remain offline.

| Key from left | Main menu | Manual mode | Selection menu |
| --- | --- | --- | --- |
| 1 | Settings | Cancel | Back or Cancel |
| 2 | Manual | Virtual pump | Down |
| 3 | Brew start | Virtual heater | Up |
| 4 | Recipe | Temperature | Select |

For a first test, tap **Manual**, wait for the display to change, then tap **Cancel**. The main menu should return. Use the yellow **Recipe** key to open the emulator's recipe menu and the round **Recipe** tab to see the panel's schedule view.

The emulator supplies the key labels. A gray key is inactive. A pending tap is delivered once on a matching status request. A source, page or menu change cancels it. It expires after 3.5 seconds. The keys lock after five seconds without a fresh frame. After 20 seconds the panel falls back to the read-only Home Assistant emulator entities.

Keep the terminal open while testing. Press **Ctrl+C** to stop. The relay also stops after 90 seconds without valid status reports, after one hour, or when the panel disconnects. Restart it after a panel reboot.

## Capture a screenshot

Run the [capture tool](tools/screenshot.py) with the same Python environment and key file. It works independently of the emulator.

```sh
python tools/screenshot.py --host crowpanel-home.local --key-file esphome/crowpanel-privat/api.key
```

The tool saves a timestamped PNG of the current page in the ignored `screenshots/` directory. The panel freezes one RGB565 frame in PSRAM, sends compressed blocks over the encrypted API and frees the copy after transfer or 15 seconds of inactivity. This captures rendered pixels. Physical backlight brightness, glare and viewing angle won't appear in the PNG.

Keep the API key private. Anyone with authorized access to the panel API can request the visible screen. Check captures for personal details before sharing them. The framebuffer reader uses the ESPHome 2026.11 `mipi_rgb` driver internals. Recheck it when upgrading ESPHome.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Brew page says **View only** | Expected for a physical device. To use the yellow keys, select **Display → Emulator** and verify that Chrome is sending status to the local relay. |
| Capture or emulator action missing | Update all profile and package files together and install the new firmware. Check the hostname and the private API key file. |
| **Set up Wi-Fi over USB** | After 30 seconds offline, this prompt appears while retries continue. Connect through [ESPHome Web](https://web.esphome.io/) and use [Improv Serial](https://esphome.io/components/improv_serial/) to configure Wi-Fi. USB provisioning leaves the YAML files unchanged. No fallback hotspot is enabled. |
| **Waiting for HA** | The panel has Wi-Fi. Check Home Assistant reachability, API pairing, and the encryption key. Look for an IP address in the serial log to verify Wi-Fi independently of USB. |
| Lights update on screen but taps have no effect | Check the device's action permission and the four light IDs in the profile. |
| API handshake reports `NO_MEMORY` | Keep `lvgl.buffer_size: 100%`. On this board the 768,000-byte RGB565 draw buffer uses PSRAM. A smaller 25% buffer could occupy internal RAM needed for the encrypted API. |
| GPIO19 and GPIO20 warnings | The GT911 uses these pins for I²C. The early boot hook releases the USB D+ pull-up on GPIO20. Use the separate CH340 bridge on UART0 at 115200 baud. |

ESPHome 2026.11.3 also warns about the memory cost of the OTA password. This configuration keeps the existing password-based setup for compatibility with the deployed panel. The native API uses a separate encryption key.

The tested build uses WPA2 with WPA3-SAE disabled on the panel for compatibility with a mixed-mode access point. The setting is in the shared dashboard. No router changes are part of this project.

## Verification

The German deployment passed a six-tap test with the Chrome emulator and BrewControl 1.1.27. Manual, Recipe and Brew start each opened and closed once. The test stopped at recipe selection. The panel confirmed each screen change. Both Braumeister screenshots contain 384,000 pixels read back from the device.

Hardware tests on a DIS08070H V3.0 with ESPHome 2026.11.3 used the German deployment. Touch events confirmed both layouts, and the Home Assistant switch tracked each change. The saved light layout returned after an OTA update. Earlier hardware checks covered Wi-Fi startup, time synchronization, sensor readings, hallway light control, and brightness. The public profiles use example entities. The US English layout has been checked in software only.

To validate both profiles with DHCP and static IPv4 and generate C++ with temporary credentials, run the following in a Python virtual environment with internet access.

```sh
python -m pip install esphome==2026.11.3
python tools/check.py
python -m pip install -r tools/requirements.txt
python tools/test_tools.py
```

The check uses a temporary copy of the public configuration. It stops before firmware compilation and flashing. The offline Python tests cover virtual key delivery, invalid requests, status decoding and screenshot pixels.

## Hardware references and license

[Elecrow board guide](https://media-cdn.elecrow.com/wiki/esp32-display-702727-intelligent-touch-screen-wi-fi26ble-800480-hmi-display.html) · [DIS08070H V3.0 pin and timing reference](https://github.com/esphome/devices.esphome.io/pull/1494/files) · [ESPHome LVGL draw buffers](https://esphome.io/components/lvgl/#choosing-a-buffer-size)

Project code and documentation are available under the [MIT License](LICENSE). ESPHome, LVGL, and the fonts downloaded at build time retain their respective licenses.

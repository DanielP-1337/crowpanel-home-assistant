# CrowPanel Home Assistant

[English (US)](README.md) · [Deutsch](README.de.md) · [MIT license](LICENSE)

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/rotary-en.gif" title="Open full-size GIF (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/rotary-en.webp">
          <img width="100%" src="docs/3d/rotary-en.gif" alt="Turn the ring to Einstellungen, press briefly, tap the temperature display, turn the ring to adjust brightness, then press twice to return to the main menu.">
        </picture>
      </a><br>
      <a href="#rotary-21"><strong>Braumeister</strong> · Rotary 2.1″</a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/crowpanel-7-en.gif" title="Open full-size GIF (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/touch-en.webp">
          <img width="100%" src="docs/3d/crowpanel-7-en.gif" alt="On the Brew page, switch from the Upgrade Kit to the 20L Plus, open manual mode, cancel the heater prompt, return to the main menu and select the Upgrade Kit again.">
        </picture>
      </a><br>
      <a href="#crowpanel-7"><strong>Braumeister</strong> · CrowPanel 7″</a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/dashboard-en.gif" title="Open full-size GIF (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/dashboard-en.webp">
          <img width="100%" src="docs/3d/dashboard-en.gif" alt="Check the indoor climate, tap Dining room to turn the light on, switch to Light mode and tap Dining room again to turn it off. Tap the percentage to cycle from 75% through 42%, 18% and 100% back to 75%. Tap Dark to restore the original layout.">
        </picture>
      </a><br>
      <a href="#home-dashboard"><strong>Home dashboard</strong> · CrowPanel 7″</a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/mara-x-en.gif" title="Open full-size GIF (1080 × 564)">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/3d/mara-x-en.webp">
          <img width="100%" src="docs/3d/mara-x-en.gif" alt="On the 7-inch CrowPanel, switch from the Mara X overview to Shot, Water and Power, open the smart plug prompt, tap Cancel and return to Overview.">
        </picture>
      </a><br>
      <a href="#lelit-mara-x-on-the-third-page"><strong>Lelit Mara X</strong> · CrowPanel 7″</a>
    </td>
  </tr>
</table>

Choose the ESPHome profile for your board. Both Elecrow displays can monitor the same physical Braumeister 20L Plus through Home Assistant and share its menu controls once paired.

[![3D view of both Elecrow displays. The panel shows the Upgrade Kit at 21.8 °C and the dial shows 75% brightness.](docs/3d/crowpanels.webp)](docs/3d/README.md)

**[3D guide with real screenshots](docs/3d/README.md)** · [Touch controls](docs/3d/README.md#touch-controls) · [Rotary dial](docs/3d/README.md#rotary-dial) · [Manual mode](docs/3d/README.md#manual-mode)

| Elecrow display | Resolution | ESPHome profile | Setup |
| --- | --- | --- | --- |
| CrowPanel 7″ V3.0 · DIS08070H | 800 × 480 | [English (US)](esphome/crowpanel-home.yaml) · [Deutsch](esphome/crowpanel-haus.yaml) | [Home, Brew and Mara X](#choose-a-profile) |
| Rotary 2.1″ · DHE03921D | 480 × 480 | [Braumeister Rund](esphome/braumeister-rund.yaml) · German | [Rotary control and touch](docs/rotary.md) |

## Rotary 2.1″

[Open GIF](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/rotary-en.gif) · [View the step-by-step stills](docs/3d/README.md#rotary-dial)

The animation uses three original screenshots. The “Manuell” selection and the 80–90% brightness steps are simulated using the firmware’s behavior.

Turn the ring to select a key, press to request it, or tap the temperature to adjust the backlight. The [gallery of five 480 × 480 screenshots](docs/rotary.md#screenshots) shows the German display paired with a physical 20L Plus. The 2.0 °C reading comes from a test with a 1 kΩ resistor.

| Main menu | Test reading | Manual mode | Brightness |
| :---: | :---: | :---: | :---: |
| [![20L Plus main menu with Settings selected](docs/rotary-main-de.png)](docs/rotary-main-de.png) | [![Main menu showing a 2.0 °C test reading in view-only mode](docs/rotary-reading-de.png)](docs/rotary-reading-de.png) | [![Manual mode with a 38.0 °C target, pump and heater off](docs/rotary-manual-de.png)](docs/rotary-manual-de.png) | [![Brightness at 75 percent with Wi-Fi and Home Assistant connected](docs/rotary-brightness-de.png)](docs/rotary-brightness-de.png) |

## CrowPanel 7″

[Open GIF](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/crowpanel-7-en.gif) · [View the step-by-step stills](docs/3d/README.md#touch-controls) · [Pair the 20L Plus](#enable-the-four-keys-on-a-20l-plus)

On the **Brew** page, **Abbrechen** cancels the heater request. The heater stays off. Tap **Abbruch** to leave manual mode.

*The animation combines five original German screenshots with a simulated header and countdown based on the current firmware.*

Turn an **Elecrow CrowPanel 7-inch V3.0 (DIS08070H)** into an 800 × 480 landscape touchscreen with ESPHome and LVGL. Use **Home** for weather and lights, **Brew** to switch between a Braumeister 20L Plus, an emulator, and the Upgrade Kit, and **Mara X** to watch an espresso shot. All three pages run on the ESP32.

[Installation](#choose-a-profile) · [Wi-Fi startup times](#faster-wi-fi-at-startup) · [Braumeister](#braumeister-on-the-second-page) · [Upgrade Kit setup](#connect-the-upgrade-kit) · [Pair the brewer](#enable-the-four-keys-on-a-20l-plus) · [Mara X setup](#connect-the-mara-x-sensors) · [Screenshots](#capture-a-screenshot) · [Troubleshooting](#troubleshooting)

### Printable RGB enclosure

The bare DIS08070H V3.0 fits a wall-mount enclosure with a removable countertop stand. Print the corner samples first to check the fit on your panel.

[![Printable RGB enclosure](hardware/crowpanel-7-rgb/Vorschau.png)](hardware/crowpanel-7-rgb/Vorschau.png)

[STL](hardware/crowpanel-7-rgb/STL) · [OpenSCAD](hardware/crowpanel-7-rgb/CrowPanel.scad) · [Assembly guide (German)](hardware/crowpanel-7-rgb/Montage.md) · [Corner samples](hardware/crowpanel-7-rgb/Passprobe)

## Braumeister on the second page

Tap **Brew**, then choose **20L Plus**, **Emulator**, or **Upgrade-Kit** across the top. The highlighted tab shows the current source. **Home** takes you back to the dashboard. The panel remembers the source until it restarts, then opens **Home** with **20L Plus** selected.

[![Upgrade Kit live image with the panel and controller both showing 21.8 °C](docs/braumeister-upgrade-kit-de.png)](docs/braumeister-upgrade-kit-de.png)

**Upgrade-Kit is view only.** Home Assistant supplies the controller image and a separate temperature reading. The yellow buttons inside the image are part of the picture. Only the source tabs and **Home** respond to touch. [Connect the Upgrade Kit](#connect-the-upgrade-kit).

| 20L Plus · no probe connected | Emulator · simulation stopped |
| :---: | :---: |
| [![Physical 20L Plus main menu with active keys and no temperature reading](docs/braumeister-sources-20l-de.png)](docs/braumeister-sources-20l-de.png) | [![Emulator tab with the no-live-data warning and inactive keys](docs/braumeister-emulator-offline-de.png)](docs/braumeister-emulator-offline-de.png) |

These three captures show the German panel at 800 × 480. Earlier menu examples below show the previous header.

In Home Assistant, use **Braumeister source** to select a device and **Panel page** to navigate. The **Braumeister Emulator** switch still selects the emulator when turned on and the 20L Plus when turned off. Switching sources clears pending taps and confirmations.

**Physical control is off by default.** [Pair the 20L Plus](#enable-the-four-keys-on-a-20l-plus) to use the yellow keys. The emulator has its [own local connection](#try-the-four-keys-in-chrome).

| 20L Plus · main menu | 20L Plus · manual mode |
| :---: | :---: |
| [![Physical 20L Plus main menu with four active keys](docs/braumeister-20l-main-de.png)](docs/braumeister-20l-main-de.png) | [![Manual mode with the pump and heater off and a 38 °C target](docs/braumeister-20l-manual-de.png)](docs/braumeister-20l-manual-de.png) |

### Yellow keys on the 20L Plus and emulator

The labels follow the current device screen. **Keys active** means the panel has received the allowed actions for that screen. Gray keys are unavailable. The four round tabs at the bottom only change the panel view.

| Key from left | Main menu | Manual mode | Recipe selection |
| --- | --- | --- | --- |
| 1 | Settings | Exit when the pump and heater are off | Back |
| 2 | Manual | Turn the pump on or off | Down |
| 3 | Brew start opens the recipe picker | Turn the heater on or off | Up |
| 4 | Recipe opens the editor on the brewer | Edit the temperature target | Select the highlighted recipe |

**Brew start** opens a list. Selecting a recipe, applying a target, switching the pump or heater, and program actions all require a separate confirmation. The available program actions depend on the brewing phase. They can include a delayed start, pause, resume, abort, and individual brewing steps. Edit settings and recipes directly on the brewer.

[![Heater confirmation on the physical Braumeister, showing a 38 °C target, Cancel, Confirm, and a countdown](docs/braumeister-20l-confirm-de.png)](docs/braumeister-20l-confirm-de.png)

*The panel asks “Turn on the heater?” and shows the target. Confirm is briefly disabled so the first tap cannot confirm the request. Cancel or wait for the countdown to expire to leave the heater unchanged.*

The screenshots are unedited 800 × 480 captures from the German installation. **Tasten aktiv** means **Keys active**, **Abbrechen** means **Cancel**, and **Bestätigen** means **Confirm**. Click any image for the full resolution.

| Emulator · main menu | 20L Plus · recipe |
| :---: | :---: |
| [![Emulator main menu with four active yellow keys](docs/braumeister-emulator-de.png)](docs/braumeister-emulator-de.png) | [![Recipe schedule with mash-in highlighted, three rests, a boil and hop additions](docs/braumeister-recipe-de.png)](docs/braumeister-recipe-de.png) |

| Round tab | What it shows |
| --- | --- |
| Display | Step, target and actual temperatures, timer, progress, alerts, pump (P) and heater (H) indicators |
| Recipe | Current step and the matching device schedule, including mash-in, up to five rests, boil time and hop additions if reported |
| Power | Smart plug state, power draw and behavior after a power outage. The brewer’s plug stays read-only. |
| Status | Connection, operating mode, pump and heater states for the selected source |

## Lelit Mara X on the third page

Tap **Mara X** in the Home header. The button shows the machine's current status. Use the four tabs along the bottom to switch views and **Home** in the upper right to return to the dashboard.

[Open GIF](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/mara-x-en.gif) · [View the last shot as a still image](docs/3d/README.md#lelit-mara-x)

*The animation uses the four German screenshots below. The smart plug confirmation prompt is simulated from the firmware. Tapping “Abbrechen” (Cancel) leaves the plug on.*

| Overview | Shot |
| :---: | :---: |
| [![Mara X ready at 92 °C with half a tank of water](docs/mara-x-overview-de.png)](docs/mara-x-overview-de.png) | [![Dual-needle gauge showing the last shot at 3.2 mL/s, 31 seconds and 99 mL](docs/mara-x-shot-de.png)](docs/mara-x-shot-de.png) |
| **Water** | **Power** |
| [![Two of four water bars filled, 50 percent remaining and TDS at 18 ppm](docs/mara-x-water-de.png)](docs/mara-x-water-de.png) | [![Mara X smart plug on with a current reading of zero watts](docs/mara-x-power-de.png)](docs/mara-x-power-de.png) |

*These four 800 × 480 screenshots came directly from the German CrowPanel display buffer. Click any image for full resolution. The US English profile includes English labels and an English dial face.*

- **Overview** shows readiness, heat exchanger temperature, and tank level. **P** indicates the pump and **H** the heater.
- **Shot** uses the upper needle for live flow averaged over two seconds and the lower one for the average since the pump started. Both scales run from 0 to 6 mL/s. Green marks the 1.0–1.4 mL/s target range.
- **Water** shows the tank level in four segments, a percentage, and total dissolved solids (TDS) in ppm when available. A refill warning appears at 25% or below.
- **Power** shows the power draw in watts and the Mara X plug state. Tap the plug, then **Turn on** or **Turn off** to confirm. **Cancel**, a page change, a lost connection, or 12 seconds without confirmation dismisses the request.

When the pump starts, the Mara X page opens **Shot**. Home and Brew stay on screen if you are using them. A completed espresso stays visible for eight seconds before returning to Overview. Selecting a tab cancels the automatic return.

The panel saves the last espresso across restarts. It needs to see the pump start and stop, at least three seconds of runtime, a water-flow status, and a positive change in the water meter. Short rinses, steam, hot water, and meter resets leave the previous result intact. The panel can track shots while you use the other pages. It cannot reconstruct a shot it missed while offline.

## Home dashboard

Switch between two layouts with a tap. [Fast Connect](#faster-wi-fi-at-startup) brought all four light states back in about seven seconds on the test network.

[Open GIF](https://raw.githubusercontent.com/DanielP-1337/crowpanel-home-assistant/main/docs/3d/dashboard-en.gif) · [View the controls in a still image](docs/3d/dashboard-en.webp) · [Adjust the layout and brightness](#switch-between-light-and-dark-mode)

*The animation uses sample readings from the two previews below. It shows the current header and simulates switching the dining room light and dimming the screen.*

| Dark mode · four tall tiles | Light mode · two rows of wide buttons |
| :---: | :---: |
| [![Dark dashboard with four room tiles in a row](docs/dashboard-dark-en.png)](docs/dashboard-dark-en.png) | [![Light dashboard with four room buttons in a two-by-two grid](docs/dashboard-light-en.png)](docs/dashboard-light-en.png) |

*Earlier 800 × 480 layout previews with sample readings. The current Home header has separate Brew and Mara X buttons.*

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

**Upgrading an existing panel?** Update the profile and the entire `esphome/crowpanel/` folder together. Keep the device packages, language files, C++ headers, and both dial images together. Copy your existing node name, entity IDs, time zone, units, and any network override into the new profile. Keep the existing API and OTA keys.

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
    │   ├── braumeister/             include softkeys.h and all YAML files
    │   └── mara-x/                  include the YAML, header, and both dial images
    └── crowpanel-privat/            private
        ├── api.key
        ├── ota.key
        └── braumeister.key          optional, for physical controls only
```

1. In your existing Home Assistant `secrets.yaml`, set `wifi_ssid` and `wifi_password` for a 2.4 GHz network that Home Assistant can reach. The [Wi-Fi helper](crowpanel-wlan.yaml) reads those names from the file beside it. Leave any separate ESPHome secrets file in place.
2. For a new device, generate **two independent values** by running `openssl rand -base64 32` twice locally. Put one value on a single line in `api.key` for API encryption and the other in `ota.key` for OTA updates. For an existing device, reuse its keys. Back them up privately.
3. Edit `substitutions` in the selected profile. Set your time zone and a unique node name, then replace the seven example entity IDs. Set `temperature_unit` to `"C"` or `"F"` to match both sources. The Home dashboard displays the reported values without converting them. Map the [Mara X](#connect-the-mara-x-sensors) and [Braumeister](#connect-the-braumeister-sensors) inputs separately.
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
4. Enable **Allow the device to perform Home Assistant actions** for this trusted panel to use the lights, Mara X plug, or physical brewer keys. This grants broader access than the firmware uses. The panel calls `light.toggle` for the four lights, `switch.turn_on` and `switch.turn_off` for the confirmed coffee plug, and `braumeister_menu.crowpanel_key` for paired brewer controls.
5. Check the clock, weather icon, and all three readings. Switch layouts. Tap a room button twice, waiting for each response, to verify both transitions and return the light to its previous state.

Home Assistant confirms when a light turns on. Its tile turns yellow and the switch moves to the right. The panel shows `--` for missing readings or unknown light states. It ignores light taps while disconnected or while that light's state is unknown.

For updates, choose **Install → On the network**. Keep the panel powered until the log shows **Boot seems successful**, usually about a minute after restart. A hardware reset or power loss before confirmation can trigger [ESPHome's firmware rollback](https://esphome.io/components/safe_mode/).

## Connect the Mara X sensors

The [Mara X package](esphome/crowpanel/mara-x/) draws a native LVGL version of the [Lelit Mara X Fire HD display card](https://github.com/DanielP-1337/lelit-mara-x-firehd). The panel subscribes to Home Assistant entities directly. You can use Home and Brew without a coffee machine.

Edit [mara-x/entities.yaml](esphome/crowpanel/mara-x/entities.yaml) in your **private deployment copy**. Start with readiness, temperature, pump, and heater. The IDs in the repository are examples.

| Substitutions | Expected Home Assistant data |
| --- | --- |
| `mx_ready_entity`, `mx_heater_entity`, `mx_pump_entity` | Binary sensors reporting `on` or `off` |
| `mx_hx_entity` | Heat exchanger temperature in °C or °F. The panel uses the sensor's unit, defaulting to °C. |
| `mx_flow_entity`, `mx_total_entity` | Live water flow in mL/min or mL/s and a cumulative water counter in mL. Without a flow unit the panel assumes mL/min. |
| `mx_activity_entity` | Machine state containing `Water Flow`, `Steam`, or `Hot Water`. Both language profiles recognize the same status strings, including an optional emoji prefix. |
| `mx_tank_level_entity`, `mx_tank_status_entity` | Tank level from 0 to 100 and an optional fraction such as `1/2` |
| `mx_tds_entity` | Optional compensated TDS reading in ppm |
| `mx_power_entity`, `mx_plug_entity` | Power in watts and the switch for the **Mara X only**. Leave the switch example unmapped to disable switching. |
| `mx_history_entity` | Optional last espresso volume in mL for a one-time history restore |

**Check the plug mapping before enabling control.** The same switch ID supplies the state and receives the confirmed command. To test safely, open **Power**, tap the plug, then choose **Cancel**. The panel waits up to eight seconds for a confirmed state change after a command and does not retry automatically.

### Restore a previous espresso

If the panel's history is empty, you can import a shot already recorded by the Fire HD card. Install the [Python dependencies](tools/requirements.txt) with `python -m pip install -r tools/requirements.txt`. Replace the example duration and volume below with the values for the same shot. Use whole seconds and up to one decimal place in mL.

```sh
python tools/restore_shot.py --host crowpanel-home.local --key-file esphome/crowpanel-privat/api.key --seconds 30 --ml 36.2
```

The [restore tool](tools/restore_shot.py) uses the encrypted panel API. The panel accepts an import only when Home Assistant is connected, the pump is off, the local record is empty, and the volume matches `mx_history_entity` to a tenth of a milliliter. It updates the display history without operating the machine.

## Connect the Braumeister sensors

For the 20L Plus, first confirm that the [Speidel Braumeister integration](https://github.com/omphteliba/ha-speidel-braumeister) reports current data in Home Assistant. The panel renders its own LVGL version of the Braumeister Display-Card. It needs no browser on the ESP32.

1. Open [entities.yaml](esphome/crowpanel/braumeister/entities.yaml) in your deployment copy. Replace the sample IDs with your own. The `bm_real_*` entries belong to the brewer. The `bm_emu_*` entries are optional read-only sources for an emulator registered in Home Assistant.
2. Start with **connection**, **connection warning**, **current step**, **temperature** and **target**. The connection must report `online` and the warning must report `off`. The current step supplies display attributes such as `display_state_code`, `display_clock` and the P/H flags.
3. Map the remaining entities to show the recipe, device schedule, progress, alerts and smart plug readings. The recipe name and slot identify the matching schedule. Temperature readings use the reported unit. Device recipe schedules use °C. Step names supplied by Home Assistant keep their original language.

You can use the home dashboard and test the emulator without a physical brewer. Unmapped entities have no live readings. The emulator test below uses a separate temporary data source.

### Connect the Upgrade Kit

The live image is available on the 7-inch panel. The rotary display continues to use the 20L Plus.

1. Set up local access for the Upgrade Kit in the Speidel Braumeister integration. Check that the display image and temperature update in Home Assistant. The panel needs neither the kit password nor a Companion pairing key for this view.
2. In your private [entities.yaml](esphome/crowpanel/braumeister/entities.yaml), replace the example values below. Use the same kit for both entities.
3. Install the updated ESPHome package. Tap **Brew → Upgrade-Kit**. Compare the header with the reading in Home Assistant and the picture with the controller.

| Setting | Value |
| --- | --- |
| `kit_ha` | Home Assistant URL reachable from the panel, including scheme and port, without a trailing slash. Replace the documentation address `192.0.2.10`. |
| `kit_bild` | The kit’s `image.*` entity ID. The panel reads its rotating `entity_picture` path over the encrypted ESPHome API. |
| `kit_temp` | The kit’s temperature sensor ID. |
| `kit_temperature_unit` | `C` or `F` to match the sensor. The header formats the reported value. The original controller image keeps its own language and units. |

The image request goes to the configured Home Assistant URL and carries a temporary image token. Use verified HTTPS when available. Plain HTTP exposes the image and token to observers on the network, so use HTTP only on a trusted LAN. The panel rejects redirects and unexpected image paths. Keep passwords and long-lived access tokens out of these settings.

While this view is open, the panel requests an image every five seconds and scales it to fit 680 × 408 pixels. It retries after ten seconds on failure and hides the last good frame after 15 seconds. If the kit goes offline, the picture disappears. Other sources work independently.

### Enable the four keys on a 20L Plus

This optional setup needs a compatible [Braumeister Bridge](https://github.com/omphteliba/ha-speidel-braumeister/tree/main/braumeister_bridge) with local controls enabled, [Braumeister Local Menu v1.0.0](https://github.com/DanielP-1337/braumeister-menu-companion/releases/tag/v1.0.0), and a dedicated pairing key. Skip it for a display-only installation or the Chrome emulator.

**Already paired?** [Upgrade the Companion](homeassistant/README.md#upgrade-an-existing-pairing) through the Home Assistant Marketplace or its release archive. Keep your existing key. The current Companion includes the panel service. Skip the older adapter bundled here.

The following steps cover a new installation.

1. Match the panel’s `bm_real_*` entities to **one** brewer. Check the physical controller against the panel. The current-step sensor must provide `display_state_code`, `display_button_labels`, `display_editor_flags`, `display_pump_flag`, and `display_heater_flag`.
2. Follow the [pairing instructions](homeassistant/README.md#pair-the-panel) to install the adapter, configure the Bridge device ID, and create `esphome/crowpanel-privat/braumeister.key`. Keep that file and the firmware private. Back up any existing menu adapter first.
3. In your private ESPHome profile, replace the empty `brewer_pairing_key` value with `!include crowpanel-privat/braumeister.key`. Install the profile and enable Home Assistant actions for this trusted panel.
4. With the brewer idle, select **Brew → Display → 20L Plus**. Wait for **Keys active**, open **Manual**, then use key 1 to return. You can verify navigation without starting equipment.

Check the physical brewer before confirming any action. **Cancel**, a page or source change, a lost Home Assistant connection, or about 7.5 seconds without a second tap dismisses a pending prompt. The adapter checks the current Bridge state again before sending a command. If the panel says **Unconfirmed**, check the brewer before trying again. A missing reply does not tell you whether the command took effect.

The four-key workflow was developed for a 20L Plus with firmware `1.1.27`. A [PLUS 50 L owner](https://github.com/omphteliba/ha-speidel-braumeister/issues/7#issuecomment-7652699954) confirmed a local V2 display image and a temperature sensor in Home Assistant with `2.0.4-rc.0`. [Upstream PR #44](https://github.com/omphteliba/ha-speidel-braumeister/pull/44) documents those readings. CrowPanel control of that model remains unverified.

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

The [capture tool](tools/screenshot.py) detects the display resolution. For the [rotary display](docs/rotary.md#capture-a-screenshot), use its own hostname and `rund-api.key`. For the 7-inch panel, run the following command with the same Python environment and key file as above. It works independently of the emulator.

```sh
python tools/screenshot.py --host crowpanel-home.local --key-file esphome/crowpanel-privat/api.key
```

The tool uses `upgrade-kit` for the live kit view. It saves a timestamped PNG of the current page in the ignored `screenshots/` directory. The panel freezes one RGB565 frame in PSRAM, sends compressed blocks over the encrypted API and frees the copy after transfer or 15 seconds of inactivity. This captures rendered pixels. Physical backlight brightness, glare and viewing angle won't appear in the PNG.

Keep the API key private. Anyone with authorized access to the panel API can request the visible screen. Check captures for personal details before sharing them. The framebuffer reader uses the ESPHome 2026.11 `mipi_rgb` driver internals. Recheck it when upgrading ESPHome.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Shot view shows no saved espresso | Check the pump, cumulative counter, and activity sensor. A valid run must include `Water Flow`. Use the [optional restore](#restore-a-previous-espresso) for an empty history. |
| Mara X plug is unavailable | Check that the mapped switch reports `on` or `off` and the panel has a live Home Assistant connection. |
| Upgrade Kit has no image | Check the kit image in Home Assistant, verify the [URL and entity IDs](#connect-the-upgrade-kit), and check the integration for a sign-in or certificate prompt. |
| 20L Plus says **View only** | Check [pairing](homeassistant/README.md), clock sync, display attributes, and the current device screen. Unmapped actions stay disabled. |
| 20L Plus says **Unconfirmed** | Check the physical device first. Verify the HA action, matching key, Bridge status and action permissions. |
| Emulator says **View only** | Select **Display → Emulator** and verify that Chrome is sending status to the local relay. |
| Capture or emulator action missing | Update all profile and package files together and install the new firmware. Check the hostname and the private API key file. |
| **Set up Wi-Fi over USB** | After 30 seconds offline, this prompt appears while retries continue. Connect through [ESPHome Web](https://web.esphome.io/) and use [Improv Serial](https://esphome.io/components/improv_serial/) to configure Wi-Fi. USB provisioning leaves the YAML files unchanged. No fallback hotspot is enabled. |
| **Waiting for HA** | The panel has Wi-Fi. Check Home Assistant reachability, API pairing, and the encryption key. Look for an IP address in the serial log to verify Wi-Fi independently of USB. |
| Lights update on screen but taps have no effect | Check the device's action permission and the four light IDs in the profile. |
| API handshake reports `NO_MEMORY` | Keep `lvgl.buffer_size: 100%`. On this board the 768,000-byte RGB565 draw buffer uses PSRAM. A smaller 25% buffer could occupy internal RAM needed for the encrypted API. |
| GPIO19 and GPIO20 warnings | The GT911 uses these pins for I²C. The early boot hook releases the USB D+ pull-up on GPIO20. Use the separate CH340 bridge on UART0 at 115200 baud. |

ESPHome 2026.11.3 also warns about the memory cost of the OTA password. This configuration keeps the existing password-based setup for compatibility with the deployed panel. The native API uses a separate encryption key.

The tested build uses WPA2 with WPA3-SAE disabled on the panel for compatibility with a mixed-mode access point. The setting is in the shared dashboard. No router changes are part of this project.

## Verification

The German panel passed the touch sequence **20L Plus → Emulator → Upgrade-Kit → 20L Plus**. The kit image and the separate temperature sensor both showed 21.8 °C with Speidel Braumeister v3.4.1. The emulator was stopped for this check. No brewer commands were sent.

On a physical **20L Plus**, the German installation opened Manual, displayed the heater confirmation, canceled it, and returned to the main menu. The screenshots above came directly from the panel. The automated tests use simulated Bridge responses for pump, heater, and program actions. They do not operate a brewer.

The German Mara X build matched the Fire HD card for readiness, temperature, tank level, TDS, power, and the imported shot. Navigation and canceling a plug change were tested on the touchscreen. Pump timing and the confirmation logic were tested with simulated inputs. No live extraction or power switching was performed during this check.

The German deployment passed a six-tap test with the Chrome emulator and BrewControl 1.1.27. Manual, Recipe and Brew start each opened and closed once. The test stopped at recipe selection. The panel confirmed each screen change. Each Braumeister screenshot contains 384,000 pixels read back from the device.

Hardware tests on a DIS08070H V3.0 with ESPHome 2026.11.3 used the German deployment. Touch events confirmed both layouts, and the Home Assistant switch tracked each change. The saved light layout returned after an OTA update. Earlier hardware checks covered Wi-Fi startup, time synchronization, sensor readings, hallway light control, and brightness. The public profiles use example entities. The US English layout has been checked in software only.

Use a Python virtual environment with internet access. The ESPHome check generates C++ for all three profiles, each with default DHCP, DHCP with paired softkeys, and static IPv4 with paired softkeys.

```sh
python -m pip install esphome==2026.11.3
python tools/check.py
python -m pip install -r tools/requirements.txt
python tools/test_tools.py
```

The check uses a temporary copy of the public configuration. It stops before firmware compilation and flashing. The offline Python tests cover profile values, confirmation button placement, virtual keys, status decoding, page selection, screenshots, and restore input. Run the [menu adapter tests](homeassistant/README.md#offline-tests) separately.

Build the C++17 tests with assertions enabled to check [brewer controls](tools/test_braumeister.cpp), [rotary controls](tools/test_rotary.cpp), [kit source selection, URL validation and retries](tools/test_kit.cpp), and [Mara X shot tracking and plug confirmation](tools/test_mara_x.cpp) without a panel.

```sh
c++ -std=c++17 tools/test_braumeister.cpp -o test_braumeister
./test_braumeister
c++ -std=c++17 tools/test_kit.cpp -o test_kit
./test_kit
c++ -std=c++17 tools/test_rotary.cpp -o test_rotary
./test_rotary
c++ -std=c++17 tools/test_mara_x.cpp -o test_mara_x
./test_mara_x
```

## Hardware references and license

The [3D gallery credits](docs/3d/README.md#image-credits) identify the Elecrow models and explain how the illustrations were made.

[Elecrow board guide](https://media-cdn.elecrow.com/wiki/esp32-display-702727-intelligent-touch-screen-wi-fi26ble-800480-hmi-display.html) · [DIS08070H V3.0 pin and timing reference](https://github.com/esphome/devices.esphome.io/pull/1494/files) · [ESPHome LVGL draw buffers](https://esphome.io/components/lvgl/#choosing-a-buffer-size)

Project code and documentation are available under the [MIT License](LICENSE). The bundled adapter is based on [Braumeister Local Menu v0.1.0-beta.25](https://github.com/DanielP-1337/braumeister-menu-companion/tree/v0.1.0-beta.25) and includes its [MIT notice](homeassistant/custom_components/braumeister_menu/LICENSE). The dial faces use the [original card artwork](https://github.com/DanielP-1337/lelit-mara-x-firehd) under MIT. Its [copyright and license notices](esphome/crowpanel/mara-x/mara_x.h) are included with the package. ESPHome, LVGL, and the fonts downloaded at build time retain their respective licenses.

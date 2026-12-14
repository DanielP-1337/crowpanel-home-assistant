# Braumeister dial · Elecrow DHE03921D

[Deutsch](rotary.de.md) · [Back to display profiles](../README.md)

The 2.1-inch rotary display shows actual and target temperatures, the current step, recipe, pump and heater for a physical Braumeister 20L Plus. The interface is in German and starts in **Nur Anzeige** (view only). It needs Wi-Fi and Home Assistant.

## Screenshots

Each of the five PNGs contains the full 480 × 480 frame from the rotary display. The physical bezel covers the corners. Click an image to open the original capture.

| Main menu | Manual mode |
| :---: | :---: |
| [![20L Plus main menu with Settings selected](rotary-main-de.png)](rotary-main-de.png) | [![Manual mode with a 38.0 °C target, pump and heater off](rotary-manual-de.png)](rotary-manual-de.png) |
| **Settings** | **Brightness** |
| [![Settings with Back selected](rotary-settings-de.png)](rotary-settings-de.png) | [![Brightness at 75 percent with Wi-Fi and Home Assistant connected](rotary-brightness-de.png)](rotary-brightness-de.png) |

The temperature probe was disconnected for the first captures. The large dash indicates a missing reading. **38.0 °C** in manual mode is the target temperature. The pump and heater were off. **75%** is the backlight setting.

### Temperature display with a test resistor

[![Main menu with a 2.0 °C test reading and a view-only status](rotary-reading-de.png)](rotary-reading-de.png)

For this capture a 1 kΩ resistor was connected to the probe input. The brewer uses a moving average. The displayed value had settled at **2.0 °C** when this frame was captured. This test checks the display and provides no measure of sensor accuracy. **Nur Anzeige** means that no menu keys were available at the time.

## Setup

1. Check for **DHE03921D** with 16 MB of flash and back up the factory firmware before the first installation. Copy [braumeister-rund.yaml](../esphome/braumeister-rund.yaml) and [crowpanel/](../esphome/crowpanel/) into `esphome/`. Place [crowpanel-wlan.yaml](../crowpanel-wlan.yaml) next to the main `secrets.yaml` containing `wifi_ssid` and `wifi_password`. Preserve any existing private entity mappings.
2. In your copy of [entities.yaml](../esphome/crowpanel/braumeister/entities.yaml), map the `bm_real_*` entries to a single 20L Plus. The connection must report `online` and the connection warning must report `off`. The current step supplies the menu and button attributes. The optional smart plug `bm_plug_entity` is read-only.
3. For a new device, run `openssl rand -base64 32` twice. Save one line in `esphome/crowpanel-privat/rund-api.key` and the other in `esphome/crowpanel-privat/rund-ota.key`. Install **braumeister-rund** over USB from ESPHome Device Builder. Pair it in Home Assistant with the key in `rund-api.key`.
4. **Optional controls** – Follow the [20L Plus pairing guide](../homeassistant/README.md#pair-the-panel). If your 7-inch panel is already paired with this brewer, keep the same menu key. Set `brewer_pairing_key: !include crowpanel-privat/braumeister.key` in your private rotary profile, install it, and enable **Allow the device to perform Home Assistant actions** for the dial. This permission covers other actions too. The profile only calls `braumeister_menu.crowpanel_key`.

## Controls

[![Braumeister Rund at 75% brightness. Turn the ring, press briefly or tap the temperature.](3d/rotary-en.webp)](3d/README.md#rotary-dial)

[See the menu change in the 3D guide](3d/README.md#open-settings) · [Understand the 2.0 °C test reading](3d/README.md#view-only-mode)

| Input | Result |
| --- | --- |
| Turn the ring or tap the arrows | Browse the enabled keys. Press briefly or tap the bottom button to request the selected action. |
| Respond to a prompt | **Abbrechen** (cancel) is preselected. Turn clockwise and press, or tap **Bestätigen** (confirm). Confirmation opens after 0.6 seconds and expires after 7.5 seconds. |
| Tap the temperature or hold the knob for about one second and release | Turn to adjust brightness from 10% to 100%. Tap or press to return. |

## Capture a screenshot

Install the [rotary profile](../esphome/braumeister-rund.yaml) with the [capture package](../esphome/crowpanel/rotary-capture.yaml). Open the desired view on the display. From the repository directory, run the following commands with your device hostname and private API key path.

```sh
python -m pip install -r tools/requirements.txt
python tools/screenshot.py --host braumeister-rund.local --key-file esphome/crowpanel-privat/rund-api.key
```

The [tool](../tools/screenshot.py) saves a 480 × 480 PNG in `screenshots/`. The `lcd_capture` action reads the current screen from the LVGL draw buffer over the encrypted ESPHome API. It sends no key presses to the brewer. Anyone with the API key can request the visible screen. Check for private details such as recipe names before sharing.

## Tested behavior

On a physical 20L Plus with the display running ESPHome 2026.11.3, the hardware test covered rotation, push, touch, brightness and **Hauptmenü → Einstellungen → Zurück** (main menu → settings → back). The [offline tests](../tools/test_rotary.cpp) also simulate confirmation prompts and connection loss.

# Both Elecrow displays in 3D

[Deutsch](README.de.md) · [Back to display profiles](../../README.md) · [Touch controls](#touch-controls) · [Rotary dial](#rotary-dial) · [Manual mode](#manual-mode) · [Home Assistant](#home-assistant)

[![The 7-inch panel shows the Upgrade Kit live view. The 2.1-inch dial shows its brightness control.](crowpanels.webp)](crowpanels.webp)

The [Upgrade Kit](../braumeister-upgrade-kit-de.png) on the left reads **21.8 °C**. The [75%](../rotary-brightness-de.png) on the right is the dial’s brightness. The screens were captured during separate tests. Select an illustration to open it at full size. Links in the text open the original German screenshots.

## Touch controls

[![CrowPanel 7″ with the 20L Plus tab selected, four yellow menu keys and the Display, Recipe, Power and Status tabs at the bottom](touch-en.webp)](touch-en.webp)

Select **20L Plus** at the top. The [main menu](../braumeister-sources-20l-de.png) shows the brewer’s four yellow keys. Use the bottom row to switch between **Display**, **Rezept** (recipe), **Strom** (power) and **Status**. On the **Upgrade-Kit** tab the yellow keys are part of the live image. Only the source tabs and **Haus** (home) respond to touch.

## Rotary dial

[![Turn the 2.1-inch dial, press briefly or tap the temperature. The brightness control reads 75%.](rotary-en.webp)](rotary-en.webp)

Turn the ring until the key you want is highlighted in yellow. Press briefly to select it. Tap the temperature or the dash in the middle to open the [brightness control](../rotary-brightness-de.png). Turn the ring to adjust the backlight and press briefly to return to the menu.

### Open settings

[![Two views of the same dial. A short press on Einstellungen opens the settings menu with Zurück selected.](menu-en.webp)](menu-en.webp)

Select **Einstellungen** (settings) in the [main menu](../rotary-main-de.png) and press once. The [settings menu](../rotary-settings-de.png) opens with **Zurück** (back) selected. Press again to return to the main menu.

### View-only mode

[![Callouts on the dial identify the 2.0 °C test reading, the pump and heater in the off state and the gray status key.](reading-en.webp)](reading-en.webp)

For the [2.0 °C capture](../rotary-reading-de.png), a **1 kΩ resistor** was connected to the probe input to test the display. The gray key and **Nur Anzeige** (view only) mean no menu action was available at that moment.

## Manual mode

[![Both displays show a 38.0 °C target. The 7-inch panel shows a measured temperature of 15.5 °C and the dial shows a dash.](manual-en.webp)](manual-en.webp)

Both screenshots show a **38.0 °C target**. The [7-inch panel](../braumeister-20l-manual-de.png) shows the **15.5 °C reading** to the right of the slash. When the [dial](../rotary-manual-de.png) was captured, the temperature probe was disconnected, so a dash appears above the target. The pump and heater were off.

### Heater confirmation

[![The 7-inch panel asks whether to turn on the heater. The countdown shows seven seconds until automatic cancellation.](confirmation-en.webp)](confirmation-en.webp)

The [confirmation dialog](../braumeister-20l-confirm-de.png) shows the target and time remaining. Check the water level and target temperature at the brewer. **Bestätigen** (confirm) becomes available after 0.6 seconds. **Abbrechen** (cancel) or the 7.5-second timeout discards the request. The [dial](../rotary.md#controls) selects **Abbrechen** by default.

## Recipe view

[![The recipe highlights mash-in at 38 °C in yellow. The first rest is three minutes at 62 °C.](recipe-en.webp)](recipe-en.webp)

Tap **Rezept** at the bottom. The [brewer’s schedule](../braumeister-recipe-de.png) highlights **Einmaischen** (mash-in) in yellow. The rows below show upcoming rests and hop additions. The recipe, manual mode and confirmation captures show an earlier version of the 7-inch panel header.

## Home Assistant

[![The touchscreen and dial connect to Home Assistant through ESPHome. Braumeister Local Menu and the bridge relay menu requests to the 20L Plus.](system-en.webp)](system-en.webp)

The [7-inch panel](../braumeister-sources-20l-de.png) and the [dial](../rotary-main-de.png) start in view-only mode. After [pairing with the 20L Plus](../../README.md#enable-the-four-keys-on-a-20l-plus), **Braumeister Local Menu** relays menu requests to the brewer over the local bridge. The dial stays on the 20L Plus even when you choose a different source on the larger panel.

## Lelit Mara X

[![The Mara X shot screen shows an average flow of 3.2 ml/s, a 31-second shot and 99 ml of water.](mara-x-en.webp)](mara-x-en.webp)

Use **Haus → Mara X → Bezug** to review the [last espresso](../mara-x-shot-de.png). The upper needle shows live flow and the lower needle shows the average for the shot. The **99 ml** figure measures water volume.

## Image credits

These illustrations were rendered for this project. The display surfaces use the original German screenshots linked above, captured at 800 × 480 or 480 × 480 pixels. The dial’s round bezel hides the corners. The viewing angles and relative sizes are chosen for readability. Materials, lighting and surroundings are illustrative. Only the brewery backdrop in the cover image was generated with AI.

The enclosures use the STEP models that Elecrow provides for visualization. Elecrow hosts the original CAD files.

- [CrowPanel 7″ V3.0 · DIS08070H](https://github.com/Elecrow-RD/CrowPanel-7.0-HMI-ESP32-Display-800x480/tree/master/3D%20file) · [Visualization note](https://github.com/Elecrow-RD/CrowPanel-7.0-HMI-ESP32-Display-800x480/blob/master/readme.md#L118)
- [Rotary 2.1″ · DHE03921D](https://github.com/Elecrow-RD/CrowPanel-2.1inch-HMI-ESP32-Rotary-Display-480-480-IPS-Round-Touch-Knob-Screen/tree/master/3D%20file) · [Visualization note](https://github.com/Elecrow-RD/CrowPanel-2.1inch-HMI-ESP32-Rotary-Display-480-480-IPS-Round-Touch-Knob-Screen/blob/master/readme.md#L76)

This is independent project documentation. The manufacturers’ models, trademarks and depicted interfaces remain the property of their respective rights holders.

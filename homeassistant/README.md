# Pair a CrowPanel with one Braumeister 20L Plus

[Back to the panel and screenshots](../README.md#braumeister-on-the-second-page)

Use this optional Home Assistant adapter to control the physical brewer from the 7-inch **Display** tab or the [2.1-inch rotary display](../docs/rotary.md). All public ESPHome profiles default to **View only**. The Home dashboard, Mara X page, brewer readings, and [Chrome emulator](../README.md#try-the-four-keys-in-chrome) work without this adapter.

## What you need

- A [Speidel Braumeister integration](https://github.com/omphteliba/ha-speidel-braumeister) reporting the selected brewer’s live display attributes. Map the [ESPHome entities](../esphome/crowpanel/braumeister/entities.yaml) to that same brewer.
- A [Braumeister Bridge](https://github.com/omphteliba/ha-speidel-braumeister/tree/main/braumeister_bridge) with the local status and control API, reachable by HA Core at `http://127.0.0.1:8642/api/`. Enable the Bridge’s `control_enabled` option only for an installation you intend to control. The available commands depend on the Bridge and controller firmware. See the [Bridge compatibility notes](https://github.com/DanielP-1337/braumeister-menu-companion/blob/v0.1.0-beta.26/release-v0.1.0-beta.25.md) for the corresponding Bridge requirements.
- A trusted CrowPanel with an encrypted ESPHome API connection, working HA time sync, and permission to perform Home Assistant actions. Anyone at the panel can use its enabled controls.

## Upgrade an existing pairing

[Braumeister Local Menu v0.1.0-beta.26](https://github.com/DanielP-1337/braumeister-menu-companion/releases/tag/v0.1.0-beta.26) includes the CrowPanel service for German and US English firmware. The copy in this folder is the earlier CrowPanel edition of beta 25. Both use the same `braumeister_menu` domain. Install **one copy** and keep the Companion release when you update the panel.

1. Back up `configuration.yaml`, the current `custom_components/braumeister_menu/` folder, and the private key file. Keep the existing Bridge ID, `crowpanel_key` include, and any SwitchBot binding.
2. In HACS, download **Braumeister Local Menu v0.1.0-beta.26**. For a manual update, replace the integration folder with the full `custom_components/braumeister_menu/` directory from the same release. The older `main` branch and stock beta 25 lack the panel service.
3. Validate the configuration, restart Home Assistant Core, and check **Brew → Display → 20L Plus** for **Keys active**. You can keep the panel firmware and key. Skip the first-time setup below.

See [the Companion upgrade guide](https://github.com/DanielP-1337/braumeister-menu-companion/tree/v0.1.0-beta.26#upgrade-an-already-paired-panel) for the HACS pre-release setting and rollback instructions.

## Pair the panel

### 1. Identify the brewer and install the adapter

Back up `configuration.yaml`, your ESPHome profile, and any existing `custom_components/braumeister_menu/` directory. Add [braumeister-menu-companion](https://github.com/DanielP-1337/braumeister-menu-companion) as a custom **Integration** in HACS and download **v0.1.0-beta.26**.

For a manual installation, copy [the complete integration directory from beta 26](https://github.com/DanielP-1337/braumeister-menu-companion/tree/v0.1.0-beta.26/custom_components/braumeister_menu) into your HA configuration directory under `custom_components/`. Verify that `braumeister_menu/__init__.py` and `braumeister_menu/crowpanel.py` are present. The tests and Python development dependencies stay on your computer.

From an HA terminal that can reach the local Bridge, list the IDs it knows.

```sh
curl -fsS --max-time 5 http://127.0.0.1:8642/api/status | jq -r '.devices[].device_id'
```

Match the ID to the intended **physical** brewer and its current-step sensor. Use the Bridge ID here. The ESPHome name, HA device registry ID, and Chrome emulator ID identify different things.

### 2. Create a dedicated key

Generate a new key once on a trusted computer. Keep it separate from the ESPHome API and OTA keys.

```sh
openssl rand -base64 32
```

Save the single Base64 line in `esphome/crowpanel-privat/braumeister.key` under the HA configuration directory. Both configurations below reference this **same file**. Keep the key, rendered configuration, and firmware out of Git and public logs.

### 3. Configure Home Assistant

Add the following to `configuration.yaml`. Replace the placeholder with your Bridge ID. If you already have a `braumeister_menu` block, keep its existing options and add only the `crowpanel_key` line. Verify the device ID before proceeding.

```yaml
braumeister_menu:
  device_id: "YOUR_BRIDGE_DEVICE_ID"
  crowpanel_key: !include esphome/crowpanel-privat/braumeister.key
```

Check the configuration and restart **Home Assistant Core** at a convenient time. Search for `braumeister_menu.crowpanel_key` under **Developer tools → Actions** to verify registration. The action expects a signed panel request and has no manual target or command field.

### 4. Configure ESPHome

In the existing `substitutions` block of your private [US English](../esphome/crowpanel-home.yaml), [German](../esphome/crowpanel-haus.yaml) or [rotary](../esphome/braumeister-rund.yaml) profile, replace the empty `brewer_pairing_key` line. Keep the rest of the block. When adding a second panel for the same brewer, reuse the menu key and give each panel separate API and OTA keys.

```yaml
substitutions:
  brewer_pairing_key: !include crowpanel-privat/braumeister.key
```

Install the profile and the **entire** shared `esphome/crowpanel/` directory together. Enable **Allow the device to perform Home Assistant actions** for the paired panel. That ESPHome permission is broader than the dedicated menu service.

### 5. Check navigation

On the rotary display, start with the brewer idle. Select **Einstellungen** (settings), press once, then select **Zurück** (back) and press again. Verify the main menu on both the dial and the brewer.

On the 7-inch panel, compare **Brew → Display → 20L Plus** with the idle controller. Wait for **Keys active**. Open **Manual**, compare the two screens, and press the left key to return with both actuators off. You can check the menu path without switching the pump or heater or selecting a recipe.

## What happens when you tap

1. A signed view request asks the adapter which of the four positions are available. The response includes a revision of the current menu. The adapter checks the configured brewer and requires a Bridge snapshot less than five seconds old.
2. A tap carries the key position and the screen the user saw. The adapter maps that position to an allowed action, checking the screen, button layout, pump and heater flags, and editor state. The API accepts no arbitrary command or target.
3. For the pump, heater, target confirmation, recipe selection, or program steps, the first tap asks for a **separate confirmation**. Check the brewer in person before confirming. The panel briefly disables the button and closes the prompt after 7.5 seconds. The adapter checks a single-use token and the current state again before dispatch. Canceling or letting the prompt expire sends no control command.
4. The adapter sends one request to the local Bridge and waits for its result. If confirmation is missing, verify the state on the brewer before taking further action. The panel never retries a control command automatically.

Each request is signed with HMAC-SHA256 and includes a timestamp and nonce. The adapter rejects invalid signatures, recent duplicate nonces, and expired requests. The emulator uses a separate queue. The brewer’s smart plug is display-only.

## Troubleshooting and rollback

| Symptom | Check |
| --- | --- |
| The HA action is missing | Check the adapter directory, the single `braumeister_menu` entry, the key include, and the Core log after restarting. |
| **View only** | Verify the pairing key, time sync, the selected source, and the current step’s five display attributes listed in the [panel instructions](../README.md#enable-the-four-keys-on-a-20l-plus). Unknown screens stay read-only. |
| Some positions are gray | The Bridge allows a subset of actions on that screen. Use the controller for settings or recipe editing. A recent device acknowledgment is required for actuator and program commands. |
| **Unconfirmed** | Check the actual brewer first. Check the encrypted API connection, HA action permission, clock, matching pairing key, and Bridge status. |
| German prompts work but English prompts fail | Check that Companion v0.1.0-beta.26 and the matching US English ESPHome profile are installed. The original German-only build accepts only German requests. |

To disable physical control, remove `crowpanel_key` from the HA block, validate, and restart Core. Restore `brewer_pairing_key: ""` in ESPHome and reinstall the profile. Before downgrading to a stock release without CrowPanel support, remove the option and restore a compatible integration folder. Keep any unrelated HA changes made since the backup.

## Offline tests

These tests exercise the bundled adapter. In a Python 3.12 virtual environment, run these commands from the repository root. Tests use synthetic Bridge replies and an in-memory Home Assistant service registry.

```sh
python -m pip install -r homeassistant/requirements-test.txt
python -m pytest -q homeassistant/tests
```

The tests cover all key positions, English and German prompts, opt-in and admin permissions, stale data, replay attempts, changed targets, changed screens, cancellation, timeouts, and confirmed actions. The [C++ tests](../tools/test_braumeister.cpp) cover touch handling on the panel.

## Credits

The bundled adapter is based on [Braumeister Local Menu v0.1.0-beta.25](https://github.com/DanielP-1337/braumeister-menu-companion/tree/v0.1.0-beta.25). The [upstream MIT license](custom_components/braumeister_menu/LICENSE) is included. This is an independent community project. Braumeister and MySpeidel are trademarks of their respective owners.

"""Offline checks. No panel, Home Assistant connection, or firmware file required."""

import argparse
import contextlib
import io
from pathlib import Path
import unittest

import yaml

from brew_status import decode_status
from emulator import ACK, HOST, ORIGIN, Relay, has_brewer_pages
from restore_shot import tenths
from screenshot import HEIGHT, WIDTH, encode_png, frame_info, page_name, unpack_block

VIRTUAL = "0200000000000001"


def report(screen=101, layout="EMSR", flags="ph", device=VIRTUAL):
    fields = [0, "12:04", "C", screen, 630, 21.5, 1800, 7, 1, 0, 0, 0, 17, layout, flags, "000", 0, 0, 0]
    return f"bm_stat=1.1.27;{device};1;" + "X".join(map(str, fields)) + ";0;0"


class ProfileTests(unittest.TestCase):
    def test_substitutions_and_physical_opt_in(self):
        root = Path(__file__).resolve().parents[1] / "esphome"
        for path in sorted(root.rglob("*.yaml")):
            # Traverse literal values without resolving private !include or !secret files.
            config = yaml.compose(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
            if not isinstance(config, yaml.MappingNode):
                continue
            for key, block in config.value:
                if key.value != "substitutions":
                    continue
                for field, value in block.value:
                    with self.subTest(path=path.name, key=field.value):
                        self.assertEqual(value.value, value.value.strip())
                        if field.value == "us_format":
                            self.assertIn(value.value, ("true", "false"))
        for profile in ("crowpanel-haus", "crowpanel-home", "braumeister-rund"):
            config = yaml.load((root / (profile + ".yaml")).read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
            self.assertEqual(config["substitutions"]["brewer_pairing_key"], "")
            self.assertEqual(config["substitutions"]["node_name"], profile)

    def test_brewer_sources_and_read_only_kit(self):
        path = Path(__file__).resolve().parents[1] / "esphome/crowpanel/braumeister"

        def config(name):
            return yaml.load((path / name).read_text(encoding="utf-8"), Loader=yaml.BaseLoader)

        panel = config("panel.yaml")
        source = next(s for s in panel["select"] if s["id"] == "bm_source")
        options = ["20L Plus", "Emulator", "Upgrade-Kit"]
        self.assertEqual(source["options"], options)
        self.assertEqual(source["initial_option"], options[0])
        self.assertEqual(source["restore_value"], "false")
        def page_buttons(page):
            return {w["button"]["id"]: w["button"]["on_click"]
                    for w in config(page)["widgets"] if "button" in w}

        for page, prefix in (("page.yaml", "bm"), ("kit.yaml", "kt")):
            buttons = page_buttons(page)
            for i, option in enumerate(options):
                self.assertEqual(buttons[f"{prefix}_quelle{i}"],
                                 [{"select.set": {"id": "bm_source", "option": option}}])
        buttons = page_buttons("kit.yaml")
        self.assertEqual(set(buttons), {"kt_quelle0", "kt_quelle1", "kt_quelle2", "kt_zurueck"})
        self.assertEqual(buttons["kt_zurueck"], [{"select.set": {"id": "panel_seite", "option": "${brew_home}"}}])
        image = next(w["image"] for w in config("kit.yaml")["widgets"] if "image" in w)
        self.assertEqual(image["clickable"], "false")
        self.assertEqual(image["src"], "kit_frame")
        self.assertEqual(panel["http_request"]["follow_redirects"], "false")
        self.assertEqual(panel["image"][0]["update_interval"], "never")

    def test_confirmation_is_separate_from_softkeys(self):
        path = Path(__file__).resolve().parents[1] / "esphome/crowpanel/braumeister/page.yaml"
        page = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        keys = [w["button"] for w in page["widgets"] if w.get("button", {}).get("id", "").startswith("bm_touch")]
        self.assertEqual(len(keys), 4)
        dialog = next(w["obj"] for w in page["widgets"] if w.get("obj", {}).get("id") == "bm_dialog")
        confirm = next(w["button"] for w in dialog["widgets"] if w.get("button", {}).get("id") == "bm_dialog_ok")
        self.assertLess(int(dialog["y"]) + int(confirm["y"]) + int(confirm["height"]),
                        min(int(k["y"]) for k in keys))
        self.assertIn("physical.arm", str(confirm["on_press"]))
        self.assertIn("physical.accept", str(confirm["on_click"]))


class FrameTests(unittest.TestCase):
    def test_virtual_display(self):
        for screen, layout, name in [(101, "EMSR", "Main menu"), (4006, "APHT", "Manual mode"),
                                     (6010, "ADUS", "Select recipe"), (2015, "ADUS", "Select recipe")]:
            data = decode_status(report(screen, layout), {})
            self.assertEqual(len(data), 29)
            self.assertEqual((data[2], data[14], data[27]), (name, str(screen), layout))
        self.assertEqual(decode_status(report(), {}, "de")[2], "Hauptmenü")

    def test_timing_and_flags(self):
        frame = decode_status(report(2820, "ADUS", "Pi"), {0: "Example"})
        self.assertEqual(frame[:4], ["21.5", "63.0", "Rest 1", "Example"])
        self.assertEqual(frame[15:19], ["P", "i", "7", "1800"])

    def test_screenshot(self):
        red_blue = b"\xff\x00\x00" * 2 + b"\x00\x00\xff"
        self.assertEqual(unpack_block("02f80001001f", False), red_blue)
        self.assertEqual(unpack_block("0200f8011f00", True), red_blue)
        image = encode_png(red_blue * (WIDTH * HEIGHT // 3))
        self.assertEqual(image[16:24], b"\x00\x00\x03\x20\x00\x00\x01\xe0")
        for bad in ["", "00f800", "0100"]:
            with self.assertRaises(ValueError):
                unpack_block(bad, True)
        with self.assertRaises(ValueError):
            encode_png(red_blue)


class MaraXTests(unittest.TestCase):
    def test_rotary_and_legacy_frames(self):
        old = {"page": 1, "emulator": False, "swapped": False}
        self.assertEqual(frame_info(old), (800, 480, "display-20l", False))
        with self.assertRaises(ValueError):
            frame_info(dict(old, width=480))
        dial = {"width": 480, "height": 480, "swapped": True, "page": 0}
        for i, name in enumerate(("rotary-20l", "rotary-brightness", "rotary-confirm")):
            self.assertEqual(frame_info(dict(dial, page=i)), (480, 480, name, True))
        raw = unpack_block("0100f8", True) * (480 * 480)
        self.assertEqual(encode_png(raw, 480, 480)[16:24], (480).to_bytes(4, "big") * 2)
        with self.assertRaises(ValueError):
            encode_png(raw[:-3], 480, 480)
        for bad in ({"page": 3}, {"page": -1}, {"page": True}, {"height": 481},
                    {"width": "480"}, {"swapped": 1}):
            with self.assertRaises(ValueError):
                frame_info({**dial, **bad})

    def test_screenshot_names(self):
        for emu in (True, False):
            self.assertEqual(page_name(0, emu), "home")
            self.assertEqual(page_name(3, emu), "power-emulator" if emu else "power-20l")
            for i, tab in enumerate(("overview", "shot", "water", "power"), 5):
                self.assertEqual(page_name(i, emu), "mara-x-" + tab)
            self.assertEqual(page_name(9, emu), "upgrade-kit")
        for bad in (-1, 10, True, "5"):
            with self.assertRaises(ValueError):
                page_name(bad, False)

    def test_legacy_and_current_selectors(self):
        for prefix, extra in (
            (["Home", "Braumeister", "Recipe", "Power", "Status"], ["Shot", "Water", "Power"]),
            (["Haus", "Braumeister", "Rezept", "Strom", "Status"], ["Bezug", "Wasser", "Strom"]),
        ):
            self.assertTrue(has_brewer_pages(prefix))
            self.assertTrue(has_brewer_pages(prefix + ["Mara X"] + ["Mara X " + t for t in extra]))
            self.assertFalse(has_brewer_pages(prefix[1:]))

    def test_page_navigation_in_each_language(self):
        packages = Path(__file__).resolve().parents[1] / "esphome" / "crowpanel"

        def config(path):
            return yaml.safe_load((packages / path).read_text(encoding="utf-8"))

        page = config("mara-x/page.yaml")
        buttons = {w["button"]["id"]: w["button"]["on_click"]
                   for w in page["widgets"] if "button" in w}
        for lang in ("de", "en"):
            with self.subTest(lang=lang):
                labels = config(f"braumeister/{lang}.yaml")["substitutions"]
                labels.update(config(f"mara-x/{lang}.yaml")["substitutions"])

                def resolve(value):
                    return labels[value[2:-1]] if value.startswith("$" + "{") else value

                def destination(button):
                    return resolve(buttons[button][0]["select.set"]["option"])

                self.assertEqual(destination("mx_haus"), labels["brew_home"])
                self.assertEqual([destination(f"mx_tab{i}") for i in range(4)],
                                 ["Mara X", labels["mx_page_shot"], labels["mx_page_water"],
                                  labels["mx_page_power"]])
                self.assertTrue((packages / "mara-x" / labels["mx_dial_file"]).is_file())

    def test_volume_input(self):
        self.assertEqual(tenths("36.2"), 362)
        self.assertEqual(tenths("36"), 360)
        for value in ("0", "-1", "unknown", "nan", "7.53", "5000.1"):
            with self.assertRaises(argparse.ArgumentTypeError):
                tenths(value)


class RelayTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.calls = []
        self.key = 1

        async def panel(frame):
            self.calls.append(frame)
            return self.key

        self.relay = Relay(VIRTUAL, "en", panel)

    async def post(self, payload, origin=ORIGIN, host=HOST):
        sent = []
        scope = {"method": "POST", "path": "/emulator/bridge", "headers": [
            (b"host", host), (b"origin", origin), (b"x-braumeister-emulator", b"1"),
            (b"content-type", b"application/x-www-form-urlencoded"),
        ]}

        async def receive():
            return {"type": "http.request", "body": payload.encode("ascii")}

        async def send(message):
            sent.append(message)

        with contextlib.redirect_stdout(io.StringIO()):
            await self.relay(scope, receive, send)
        return sent[0]["status"], sent[1]["body"]

    async def test_all_keys(self):
        for key in range(1, 5):
            self.relay.last_key = 0
            self.key = key
            self.assertEqual(await self.post(report()), (200, f"Start\r\n$k={key}\r\nOK\r\nDone\r\n".encode()))
            self.assertEqual(await self.post(report()), (200, ACK))

    async def test_wrong_device_or_origin_never_reaches_panel(self):
        self.assertEqual((await self.post(report(device="0200000000000002")))[0], 403)
        self.assertEqual((await self.post(report(), origin=b"https://example.org"))[0], 403)
        self.assertEqual((await self.post(report(), host=b"example.org"))[0], 403)
        self.assertEqual((await self.post(report(flags="bad")))[0], 400)
        self.assertEqual((await self.post("x" * 16385))[0], 413)
        self.assertEqual(await self.post(f"rz=test;{VIRTUAL};0"), (200, ACK))
        self.assertFalse(self.calls)

    async def test_disabled_or_unknown_keys(self):
        self.key = 2
        self.assertEqual(await self.post(report(2300, "A000")), (200, ACK))
        self.key = 5
        self.assertEqual(await self.post(report()), (200, ACK))
        with self.assertRaises(ValueError):
            Relay("not-a-virtual-device", "en", None)


if __name__ == "__main__":
    unittest.main()

"""Offline checks. No panel, Home Assistant connection, or firmware file required."""

import contextlib
import io
import unittest

from brew_status import decode_status
from emulator import ACK, HOST, ORIGIN, Relay
from screenshot import HEIGHT, WIDTH, encode_png, unpack_block

VIRTUAL = "0200000000000001"


def report(screen=101, layout="EMSR", flags="ph", device=VIRTUAL):
    fields = [0, "12:04", "C", screen, 630, 21.5, 1800, 7, 1, 0, 0, 0, 17, layout, flags, "000", 0, 0, 0]
    return f"bm_stat=1.1.27;{device};1;" + "X".join(map(str, fields)) + ";0;0"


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

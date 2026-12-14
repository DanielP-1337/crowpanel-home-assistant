"""Save a single 800 x 480 RGB565 frame over the encrypted ESPHome API."""

import asyncio
from datetime import datetime
from pathlib import Path
import secrets
import struct
import zlib

from panel import arguments, find_action, panel_client, request, run

WIDTH, HEIGHT = 800, 480


def page_name(index, emulator):
    pages = ("home", "display", "recipe", "power", "status",
             "mara-x-overview", "mara-x-shot", "mara-x-water", "mara-x-power",
             "upgrade-kit")
    if type(index) is not int or not 0 <= index < len(pages):
        raise ValueError("Unknown panel page")
    name = pages[index]
    if 1 <= index <= 4:
        name += "-emulator" if emulator else "-20l"
    return name


def encode_png(data):
    def chunk(tag, body):
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body))

    if len(data) != WIDTH * HEIGHT * 3:
        raise ValueError("Incomplete pixel data")
    stride = WIDTH * 3
    rows = b"".join(b"\0" + data[pos:pos + stride] for pos in range(0, len(data), stride))
    header = struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(rows, 8)) + chunk(b"IEND", b""))


def unpack_block(encoded, swapped):
    buf = bytes.fromhex(encoded)
    if not buf or len(buf) % 3 or len(buf) > 1800:
        raise ValueError("Malformed RLE")
    out = bytearray()
    for i in range(0, len(buf), 3):
        count, hi, lo = buf[i:i + 3]
        if not count:
            raise ValueError("Empty run")
        value = (lo << 8 | hi) if swapped else (hi << 8 | lo)
        r, g, b = value >> 11, (value >> 5) & 63, value & 31
        color = bytes(((r << 3) | (r >> 2), (g << 2) | (g >> 4), (b << 3) | (b >> 2)))
        out.extend(color * count)
    return out


async def capture(args):
    client = panel_client(args)
    await client.connect(login=True, log_errors=False)
    try:
        _, services = await client.list_entities_services()
        service = find_action(services, "lcd_capture", ["ticket", "offset"])
        ticket = secrets.randbelow(2147483645) + 1

        async def read(position):
            return await request(client, service, {"ticket": ticket, "offset": position})

        rgb = bytearray()
        position = 0
        try:
            while position < WIDTH * HEIGHT:
                obj = await read(position)
                if position == 0:
                    swapped = obj["swapped"]
                    page = page_name(obj["page"], obj["emulator"])
                rgb.extend(unpack_block(obj["rle"], swapped))
                if not position < obj["next"] <= WIDTH * HEIGHT or len(rgb) != 3 * obj["next"]:
                    raise ValueError("Invalid offsets")
                position = obj["next"]
        finally:
            try:
                await read(-1)
            except Exception:
                # The panel also frees the snapshot after 15 seconds of inactivity.
                pass
    finally:
        await client.disconnect()

    args.directory.mkdir(exist_ok=True, parents=True)
    name = datetime.now().strftime("%Y%m%d-%H%M%S-%f-") + page + ".png"
    path = args.directory / name
    with path.open("xb") as file:
        file.write(encode_png(bytes(rgb)))
    print(f"Saved {WIDTH} x {HEIGHT} screenshot to {path}")


if __name__ == "__main__":
    parser = arguments(__doc__)
    parser.add_argument("--directory", type=Path, default=Path("screenshots"))
    run(asyncio.wait_for(capture(parser.parse_args()), timeout=120))

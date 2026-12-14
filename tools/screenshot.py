"""Save a single CrowPanel or rotary display frame over the encrypted ESPHome API."""

import asyncio
from datetime import datetime
from pathlib import Path
import secrets
import struct
import zlib

from panel import arguments, find_action, panel_client, request, run

WIDTH, HEIGHT = 800, 480
ROTARY_SIZE = 480
ROTARY_PAGES = ("rotary-20l", "rotary-brightness", "rotary-confirm")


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


def frame_info(reply):
    # Existing 7-inch firmware reports the page and source without dimensions.
    if ("width" in reply) != ("height" in reply):
        raise ValueError("Incomplete display resolution")
    width = reply.get("width", WIDTH)
    height = reply.get("height", HEIGHT)
    if type(width) is not int or type(height) is not int or type(reply["swapped"]) is not bool:
        raise ValueError("Invalid frame header")
    page = reply["page"]
    if (width, height) == (ROTARY_SIZE, ROTARY_SIZE):
        if type(page) is not int or not 0 <= page < len(ROTARY_PAGES):
            raise ValueError("Unknown rotary page")
        name = ROTARY_PAGES[page]
    elif (width, height) == (WIDTH, HEIGHT):
        name = page_name(page, reply["emulator"])
    else:
        raise ValueError("Unsupported display resolution")
    return width, height, name, reply["swapped"]


def encode_png(data, width=WIDTH, height=HEIGHT):
    def chunk(tag, body):
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body))

    if len(data) != width * height * 3:
        raise ValueError("Incomplete pixel data")
    stride = width * 3
    rows = b"".join(b"\0" + data[pos:pos + stride] for pos in range(0, len(data), stride))
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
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
            obj = await read(0)
            width, height, page, swapped = frame_info(obj)
            total = width * height
            while True:
                rgb.extend(unpack_block(obj["rle"], swapped))
                end = obj["next"]
                if type(end) is not int or not position < end <= total or len(rgb) != 3 * end:
                    raise ValueError("Invalid offsets")
                position = end
                if position == total:
                    break
                obj = await read(position)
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
        file.write(encode_png(bytes(rgb), width, height))
    print(f"Saved {width} x {height} screenshot to {path}")


if __name__ == "__main__":
    parser = arguments(__doc__)
    parser.add_argument("--directory", type=Path, default=Path("screenshots"))
    run(asyncio.wait_for(capture(parser.parse_args()), timeout=120))

"""Connect the browser-based virtual Braumeister to a CrowPanel for one test session."""

import asyncio
import re
import secrets
import time

import aioesphomeapi as api
import uvicorn

from brew_status import decode_status, recipe_names
from panel import arguments, find_action, panel_client, request, run

ORIGIN = b"https://danielp-1337.github.io"
HOST = b"127.0.0.1:4173"
ACK = b"Start\r\nOK\r\nDone\r\n"
KEY_REPLIES = {i: f"Start\r\n$k={i}\r\nOK\r\nDone\r\n".encode("ascii") for i in range(1, 5)}


class Relay:
    """Respond only to the selected virtual controller. No forwarding or upstream HTTP."""

    def __init__(self, device, language, exchange):
        if not re.fullmatch(r"02[0-9A-Fa-f]{14}", device):
            raise ValueError("Expected the emulator's 16-character virtual ID starting with 02")
        self.device = device.upper()
        self.language = language
        self.exchange = exchange
        self.started = self.last = time.monotonic()
        self.names = {}
        self.busy = False
        self.sample = None
        self.last_key = 0

    async def handle(self, body):
        raw = body.decode("latin1").strip()
        match = re.match(r"^(bm_stat|rz)=[^;]{1,60};([0-9a-fA-F]{16});", raw)
        if not match or match[2].upper() != self.device:
            return 403, b""
        if match[1] == "rz":
            self.names = recipe_names(raw)
            return 200, ACK
        try:
            frame = decode_status(raw, self.names, self.language)
        except (ValueError, OverflowError):
            return 400, b""
        if self.busy:
            return 409, b""
        self.busy = True
        try:
            key = await asyncio.wait_for(self.exchange(frame), 2.2)
        except (TimeoutError, ConnectionError, ValueError, RuntimeError, api.APIConnectionError):
            # A timeout must not replay a possibly delivered key.
            return 503, b""
        finally:
            self.busy = False
        self.last = time.monotonic()
        sample = (frame[14], frame[27], frame[15] + frame[16], frame[0], frame[12])
        if sample != self.sample:
            print("Virtual screen, keys, P/H, temperature, clock:", *sample)
            self.sample = sample
        if (type(key) is int and key in KEY_REPLIES and frame[27][key - 1] != "0"
                and self.last - self.last_key > 0.4):
            self.last_key = self.last
            print(f"Virtual key {key} on screen {frame[14]}")
            return 200, KEY_REPLIES[key]
        return 200, ACK

    async def __call__(self, scope, receive, send):
        headers = dict(scope["headers"])
        response = [(b"cache-control", b"no-store"), (b"vary", b"Origin")]

        async def reply(status, body=b""):
            await send({"type": "http.response.start", "status": status, "headers": response})
            await send({"type": "http.response.body", "body": body})

        if (scope["path"] != "/emulator/bridge" or headers.get(b"host") != HOST
                or headers.get(b"origin") != ORIGIN):
            return await reply(403)
        response += [
            (b"access-control-allow-origin", ORIGIN),
            (b"access-control-allow-methods", b"GET, POST, OPTIONS"),
            (b"access-control-allow-headers", b"Content-Type, X-Braumeister-Emulator"),
            (b"access-control-allow-private-network", b"true"),
        ]
        if scope["method"] == "OPTIONS":
            return await reply(204)
        if headers.get(b"x-braumeister-emulator") != b"1":
            return await reply(403)
        if scope["method"] == "GET":
            response.append((b"content-type", b"application/json"))
            return await reply(200, b'{"protocol":1}')
        if scope["method"] != "POST" or headers.get(b"content-type") != b"application/x-www-form-urlencoded":
            return await reply(415)
        body = bytearray()
        while True:
            try:
                message = await asyncio.wait_for(receive(), 4)
            except TimeoutError:
                return await reply(408)
            if message["type"] != "http.request":
                return
            body += message["body"]
            if len(body) > 16384:
                return await reply(413)
            if not message.get("more_body"):
                break
        response.append((b"content-type", b"application/octet-stream"))
        return await reply(*await self.handle(body))


def has_brewer_pages(options):
    # The first five positions are stable on firmware with or without the coffee page.
    return tuple(options[:5]) in (
        ("Home", "Braumeister", "Recipe", "Power", "Status"),
        ("Haus", "Braumeister", "Rezept", "Strom", "Status"),
    )


async def serve(args):
    client = panel_client(args)
    disconnected = asyncio.Event()
    await client.connect(login=True, log_errors=False, on_stop=lambda _: disconnected.set())
    session = secrets.randbelow(2147483645) + 1
    try:
        entities, actions = await client.list_entities_services()
        action = find_action(actions, "emulator_frame", ["session", "frame"])
        emulator, = [e for e in entities if isinstance(e, api.SwitchInfo)
                     and e.name.endswith("Braumeister Emulator")]
        page, = [e for e in entities if isinstance(e, api.SelectInfo)
                 and has_brewer_pages(e.options)]

        async def exchange(frame):
            result = await request(client, action, {"session": session, "frame": frame}, timeout=1.8)
            return result.get("key", 0)

        relay = Relay(args.device_id, args.language, exchange)
        server = uvicorn.Server(uvicorn.Config(
            relay, host="127.0.0.1", port=4173, http="h11", interface="asgi3", ws="none",
            lifespan="off", access_log=False, proxy_headers=False, timeout_graceful_shutdown=2,
            limit_concurrency=8,
        ))
        task = asyncio.create_task(server.serve())
        selected = False
        try:
            while not disconnected.is_set() and not task.done() and not server.should_exit:
                await asyncio.sleep(0.2)
                now = time.monotonic()
                if now - relay.last > 90 or now - relay.started > 3600:
                    break
                if relay.sample and not selected:
                    # Select the display source once. Subsequent touch navigation wins.
                    selected = True
                    client.switch_command(emulator.key, True)
                    client.select_command(page.key, "Braumeister")
        finally:
            server.should_exit = True
            await task
            if not disconnected.is_set() and relay.sample:
                try:
                    await exchange([])
                except (TimeoutError, ConnectionError, ValueError, RuntimeError, api.APIConnectionError):
                    pass  # The device also expires the feed locally.
    finally:
        await client.disconnect()


if __name__ == "__main__":
    parser = arguments(__doc__)
    parser.add_argument("--device-id", required=True, help="Virtual ID from the emulator's Wi-Fi panel")
    parser.add_argument("--language", choices=["en", "de"], default="en", help="Simulated step labels")
    args = parser.parse_args()
    if not re.fullmatch(r"02[0-9A-Fa-f]{14}", args.device_id):
        parser.error("Use a 16-character hexadecimal virtual ID starting with 02.")
    run(serve(args))

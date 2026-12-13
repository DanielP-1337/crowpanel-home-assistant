"""Shared encrypted ESPHome client for the two CrowPanel utilities."""

import argparse
import asyncio
import base64
import json
from pathlib import Path

import aioesphomeapi as api
import yaml


def arguments(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--host", required=True, help="Panel hostname or IP address")
    parser.add_argument("--key-file", type=Path, required=True, help="Path to the panel's private api.key")
    return parser


def panel_client(args):
    key = yaml.safe_load(args.key_file.read_text(encoding="utf-8-sig"))
    if not isinstance(key, str) or len(base64.b64decode(key, validate=True)) != 32:
        raise ValueError("Invalid API key")
    return api.APIClient(args.host, 6053, noise_psk=key, provide_time=False,
                         client_info="CrowPanel tools")


def find_action(services, name, args):
    for service in services:
        if service.name == name and [item.name for item in service.args] == args:
            return service
    raise RuntimeError(f"Missing action {name}. Check the panel firmware.")


async def request(client, action, data, timeout=5):
    reply = await client.execute_service(action, data, return_response=True, timeout=timeout)
    if not reply or not reply.success:
        raise RuntimeError("No response from panel")
    result = json.loads(reply.response_data)
    if not result.get("ok"):
        raise ValueError("Request rejected or expired")
    return result


def run(main):
    try:
        asyncio.run(main)
    except KeyboardInterrupt:
        pass
    except Exception as error:
        # Never echo credential contents, including YAML parser diagnostics.
        raise SystemExit(f"{type(error).__name__}. Check the host, API key file and installed firmware.") from None

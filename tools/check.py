"""Generate all display profiles with DHCP, paired softkeys, and optional static IPv4."""

import base64
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ("crowpanel-home.yaml", "crowpanel-haus.yaml", "braumeister-rund.yaml")


def generate(devices, network):
    print(f"Checking {len(PROFILES)} profiles with {network}", flush=True)
    subprocess.run(
        [sys.executable, "-m", "esphome", "compile", "--only-generate", *PROFILES],
        cwd=devices,
        check=True,
    )


def main():
    with tempfile.TemporaryDirectory(prefix="crowpanel-") as directory:
        root = Path(directory)
        devices = root / "esphome"
        shutil.copytree(ROOT / "esphome" / "crowpanel", devices / "crowpanel")
        private = devices / "crowpanel-privat"
        private.mkdir()
        shutil.copyfile(ROOT / "crowpanel-wlan.yaml", root / "crowpanel-wlan.yaml")
        for profile in PROFILES:
            shutil.copyfile(ROOT / "esphome" / profile, devices / profile)

        (root / "secrets.yaml").write_text(
            f'wifi_ssid: "test-network"\nwifi_password: "{secrets.token_hex(16)}"\n',
            encoding="utf-8",
        )
        for name in ("api.key", "ota.key", "rund-api.key", "rund-ota.key"):
            key = base64.b64encode(secrets.token_bytes(32)).decode("ascii")
            (private / name).write_text(key + "\n", encoding="utf-8")

        generate(devices, "DHCP")

        # Exercise the opt-in with a throwaway key. No HA connection or brewer is required.
        key = base64.b64encode(secrets.token_bytes(32)).decode("ascii")
        (private / "braumeister.key").write_text(key + "\n", encoding="utf-8")
        for name in PROFILES:
            profile = devices / name
            text = profile.read_text(encoding="utf-8")
            disabled = 'brewer_pairing_key: ""'
            if text.count(disabled) != 1:
                raise ValueError(f"{name} must ship with physical control disabled")
            paired = "brewer_pairing_key: !include crowpanel-privat/braumeister.key"
            profile.write_text(text.replace(disabled, paired), encoding="utf-8")
        generate(devices, "DHCP and paired 20L Plus keys")

        # Exercise the documented opt-in with private files only in the temp tree.
        for index, name in enumerate(PROFILES, start=10):
            profile = devices / name
            package = f"{profile.stem}-network.yaml"
            include = f"network: !include crowpanel-privat/{package}"
            text = profile.read_text(encoding="utf-8")
            if text.count(f"# {include}") != 1:
                raise ValueError(f"{name} must default to DHCP with one optional network package")
            (private / package).write_text(
                "wifi:\n"
                "  manual_ip:\n"
                f"    static_ip: 192.0.2.{index}\n"
                "    gateway: 192.0.2.1\n"
                "    subnet: 255.255.255.0\n"
                "    dns1: 192.0.2.2\n",
                encoding="utf-8",
            )
            profile.write_text(text.replace(f"# {include}", include), encoding="utf-8")
        generate(devices, "static IPv4 and paired 20L Plus keys")


if __name__ == "__main__":
    main()

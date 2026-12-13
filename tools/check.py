"""Generate C++ for both languages with DHCP and optional static IPv4."""

import base64
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ("crowpanel-home.yaml", "crowpanel-haus.yaml")


def generate(devices, network):
    print(f"Checking both profiles with {network}", flush=True)
    subprocess.run(
        [sys.executable, "-m", "esphome", "compile", "--only-generate", *PROFILES],
        cwd=devices,
        check=True,
    )


def main():
    with tempfile.TemporaryDirectory(prefix="crowpanel-") as directory:
        root = Path(directory)
        devices = root / "esphome"
        (devices / "crowpanel").mkdir(parents=True)
        private = devices / "crowpanel-privat"
        private.mkdir()
        for path in ("crowpanel-wlan.yaml", "esphome/crowpanel/dashboard.yaml"):
            shutil.copyfile(ROOT / path, root / path)
        for profile in PROFILES:
            shutil.copyfile(ROOT / "esphome" / profile, devices / profile)

        (root / "secrets.yaml").write_text(
            f'wifi_ssid: "test-network"\nwifi_password: "{secrets.token_hex(16)}"\n',
            encoding="utf-8",
        )
        for name in ("api.key", "ota.key"):
            key = base64.b64encode(secrets.token_bytes(32)).decode("ascii")
            (private / name).write_text(key + "\n", encoding="utf-8")

        generate(devices, "DHCP")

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
        generate(devices, "static IPv4")


if __name__ == "__main__":
    main()

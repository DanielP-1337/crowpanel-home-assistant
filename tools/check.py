"""Generate ESPHome C++ for both profiles using disposable test credentials."""

import base64
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ("crowpanel-home.yaml", "crowpanel-haus.yaml")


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

        subprocess.run(
            [sys.executable, "-m", "esphome", "compile", "--only-generate", *PROFILES],
            cwd=devices,
            check=True,
        )


if __name__ == "__main__":
    main()

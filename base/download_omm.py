"""Download today's CelesTrak OMM (JSON) for Sentinel-3A and save it locally.

Safe to run several times a day: if today's file already exists, it does nothing.
"""

import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

NORAD_ID = 41335  # Sentinel-3A
URL = "https://celestrak.org/NORAD/elements/gp.php"
DATA_DIR = Path.home() / "data" / "two-days-ahead" / "omm" / "sentinel-3a"


def main():
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    out_file = DATA_DIR / f"{today}.json"

    if out_file.exists():
        print(f"{today}: already downloaded, nothing to do")
        return

    response = requests.get(
        URL,
        params={"CATNR": NORAD_ID, "FORMAT": "json"},
        timeout=30,
    )
    response.raise_for_status()

    records = response.json()
    if len(records) != 1 or int(records[0]["NORAD_CAT_ID"]) != NORAD_ID:
        sys.exit(f"{today}: unexpected answer from CelesTrak: {response.text[:200]}")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_file.write_bytes(response.content)
    print(f"{today}: saved {out_file.name} (epoch {records[0]['EPOCH']})")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Export your c411 active seeds to a CSV file.

Reads /api/profile/active-seeds page by page (the server caps perPage at 50) and writes
one row per torrent: name, size (bytes and human readable), seedingTime (seconds and
days/hours/minutes), seeders, uploaded (bytes and human readable), category slug, zenPerDay.

zenPerDay is the torrent's share of your last daily Zen payout, as computed by c411
(zenByTorrent from /api/profile/releases-vtr). It is left empty when c411 has no value
for the torrent yet; the site shows an estimate there, which this script doesn't compute.

Needs the C411_COOKIE / C411_USER_AGENT config described in common/c411.py.
"""

import argparse
import csv
import sys
import time
from pathlib import Path

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from common.c411 import get_json, site_headers  # noqa: E402
from common.config import ROOT  # noqa: E402
from common.units import human_size  # noqa: E402

COLUMNS = [
    "name",
    "size",
    "sizeHuman",
    "seedingTime",
    "seedingTimeHuman",
    "seeders",
    "uploaded",
    "uploadedHuman",
    "category",
    "zenPerDay",
]


def human_duration(seconds):
    """Seconds -> "32d 11h 54m" (seconds dropped)."""
    m = seconds // 60
    h, m = divmod(m, 60)
    d, h = divmod(h, 24)
    return f"{d}d {h:02}h {m:02}m"


def fetch_zen(headers):
    """torrentId (str) -> Zen per day, from the last daily payout."""
    body = get_json("/api/profile/releases-vtr", headers)
    print(
        f"Zen payout of {body.get('attributionDate')}: {len(body['zenByTorrent'])} torrents",
        file=sys.stderr,
    )
    return body["zenByTorrent"]


def fetch_seeds(per_page, delay, headers, zen):
    rows, page, total_pages = [], 1, 1
    while page <= total_pages:
        body = get_json(
            "/api/profile/active-seeds", headers, {"page": page, "perPage": per_page}
        )
        total_pages = body["meta"]["totalPages"]
        for t in body["data"]:
            size, seeding, up = (
                int(t["size"]),
                int(t["seedingTime"]),
                int(t["uploaded"]),
            )
            rows.append(
                {
                    "name": t["name"],
                    "size": size,
                    "sizeHuman": human_size(size),
                    "seedingTime": seeding,
                    "seedingTimeHuman": human_duration(seeding),
                    "seeders": t["seeders"],
                    "uploaded": up,
                    "uploadedHuman": human_size(up),
                    "category": t["category"]["slug"],
                    "zenPerDay": zen.get(str(t["torrentId"]), ""),
                }
            )
        print(f"page {page}/{total_pages}: total {len(rows)}", file=sys.stderr)
        page += 1
        if page <= total_pages:
            time.sleep(delay)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "-o",
        "--output",
        default=str(ROOT / "output" / "active_seeds.csv"),
        help="CSV file to write (default: output/active_seeds.csv in the repo)",
    )
    ap.add_argument(
        "--page-size", type=int, default=50, help="the server caps this at 50"
    )
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests")
    a = ap.parse_args()

    headers = site_headers()
    zen = fetch_zen(headers)
    time.sleep(a.delay)
    rows = fetch_seeds(a.page_size, a.delay, headers, zen)
    Path(a.output).parent.mkdir(parents=True, exist_ok=True)
    with open(a.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    total = sum(r["zenPerDay"] for r in rows if r["zenPerDay"] != "")
    missing = sum(1 for r in rows if r["zenPerDay"] == "")
    print(
        f"Wrote {len(rows)} seeds to {a.output} ({total:.2f} Zen/day, {missing} without a value)"
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Create the .torrent of a release folder (or file) for C411.

Follows docs/c411-wiki/md/creation-torrent.md:
  - private torrent ("Tracker privé"),
  - piece size from the C411 scale, never "auto":
      < 1 GiB: 1 MiB, < 2 GiB: 2 MiB, < 3 GiB: 4 MiB, < 8 GiB: 8 MiB, else 16 MiB,
  - announce URL: --announce, else C411_ANNOUNCE_URL from the .env. Without one the torrent
    has no tracker: after the upload, C411 gives back a .torrent with your passkey, which is
    the one to add to qBittorrent.

Junk files (Thumbs.db, .DS_Store, desktop.ini) are left out.

Usage:
  python tools/c411-make-torrent/make_torrent.py "torrents-creation/<release folder>"
"""

import argparse
import sys
import time
from pathlib import Path

import torf

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from common.config import env  # noqa: E402
from common.units import human_size  # noqa: E402

MIB, GIB = 2**20, 2**30
# (content size below, piece size)
PIECE_SIZES = [(1 * GIB, 1 * MIB), (2 * GIB, 2 * MIB), (3 * GIB, 4 * MIB), (8 * GIB, 8 * MIB)]
MAX_PIECE_SIZE = 16 * MIB
JUNK = ["Thumbs.db", ".DS_Store", "desktop.ini"]


def piece_size_for(size):
    return next((piece for limit, piece in PIECE_SIZES if size < limit), MAX_PIECE_SIZE)


def progress(torrent, path, done, total):
    print(f"\r  Hashing: {done * 100 // total}%", end="", file=sys.stderr, flush=True)


def main():
    parser = argparse.ArgumentParser(description="Create a private .torrent for C411.")
    parser.add_argument("path", help="Release folder or file")
    parser.add_argument("--announce", default=env("C411_ANNOUNCE_URL"),
                        help="Private announce URL (default: C411_ANNOUNCE_URL, else no tracker)")
    parser.add_argument("--piece-size", type=int, help="Piece size in MiB (default: from the C411 scale)")
    parser.add_argument("-o", "--output", help="Output .torrent file (default: <name>.torrent next to the path)")
    args = parser.parse_args()

    path = Path(args.path)
    torrent = torf.Torrent(path=path, private=True, exclude_globs=JUNK, created_by=None,
                           trackers=[args.announce] if args.announce else None)
    torrent.piece_size = args.piece_size * MIB if args.piece_size else piece_size_for(torrent.size)
    out = Path(args.output) if args.output else path.parent / f"{path.name}.torrent"
    if out.exists():
        sys.exit(f"Already exists, delete it first: {out}")

    print(f"{torrent.name}: {len(torrent.files)} files, {human_size(torrent.size)}, "
          f"pieces of {torrent.piece_size // MIB} MiB ({torrent.pieces} pieces)", flush=True)
    start = time.monotonic()
    torrent.generate(callback=progress, interval=0.5)
    print(f"\r  Hashed in {time.monotonic() - start:.1f} s", file=sys.stderr)
    torrent.write(out)
    print(f"Torrent written: {out}")
    print(f"  Info hash: {torrent.infohash}")
    print(f"  Tracker: {'set' if args.announce else 'none (add the .torrent C411 gives back after upload)'}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Copy the movies of a Plex playlist into a Plex collection.

The collection is created if needed; movies already in it are skipped and nothing is ever
removed, from the playlist or from the collection. A Plex collection belongs to a single
library, so a playlist spanning several movie libraries gives one collection in each.

Dry-run by default: pass --go to actually change the collection.

Config (env vars, or the .env file at the repo root):
  PLEX_URL    e.g. https://plex.example.com
  PLEX_TOKEN  X-Plex-Token of the server owner's account
"""

import argparse
import re
import sys
from pathlib import Path

import requests
from plexapi.exceptions import NotFound, PlexApiException, Unauthorized
from plexapi.server import PlexServer

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from common.config import env  # noqa: E402

BATCH = 100  # movies per request, to keep the URLs short enough for a reverse proxy


def connect():
    # Accept the address of the web app as copied from the browser
    url = re.sub(r"/web(/.*)?$", "", env("PLEX_URL", required=True)).rstrip("/")
    token = env("PLEX_TOKEN", required=True)
    try:
        return PlexServer(url, token, timeout=60)
    except Unauthorized:
        sys.exit(f"{url} refused PLEX_TOKEN (HTTP 401): copy a fresh one into .env")


def movies_by_library(playlist):
    """{library id: {movie id: movie}}, in playlist order and without duplicates."""
    libraries = {}
    for item in playlist.items():
        if item.type != "movie" or item.librarySectionID is None:
            print(f"skipped, not a library movie: {item.title}", file=sys.stderr)
            continue
        libraries.setdefault(item.librarySectionID, {})[item.ratingKey] = item
    return libraries


def find_collection(section, title):
    for c in section.collections():
        if c.title.lower() == title.lower():
            if c.smart:
                sys.exit(
                    f"'{c.title}' in {section.title} is a smart collection: movies cannot"
                    " be added to it. Rename or delete it, or choose another name."
                )
            return c
    return None


def movie_ids(collection):
    return {m.ratingKey for m in collection.items()}


def main():
    # Titles can hold characters the Windows console encoding lacks
    sys.stdout.reconfigure(errors="replace")
    sys.stderr.reconfigure(errors="replace")

    ap = argparse.ArgumentParser(
        description="Copy the movies of a Plex playlist into a Plex collection."
    )
    ap.add_argument("playlist", help="title of the source playlist")
    ap.add_argument("collection", help="title of the target collection")
    ap.add_argument(
        "--go",
        action="store_true",
        help="actually change the collection (default: dry run)",
    )
    a = ap.parse_args()

    plex = connect()
    try:
        playlist = plex.playlist(a.playlist)
    except NotFound:
        titles = ", ".join(repr(p.title) for p in plex.playlists()) or "none"
        sys.exit(f"No playlist {a.playlist!r} for this account. Playlists: {titles}")

    # Check every library before changing any of them
    plan = []
    for section_id, movies in movies_by_library(playlist).items():
        section = plex.library.sectionByID(section_id)
        collection = find_collection(section, a.collection)
        present = movie_ids(collection) if collection else set()
        todo = [m for key, m in movies.items() if key not in present]
        plan.append((section, collection, movies, todo))

        state = "existing" if collection else "new"
        print(f"\n{section.title} -> {state} collection '{a.collection}':")
        for m in todo:
            print(f"  {m.title} ({m.year})")
        print(f"{len(todo)} to add, {len(movies) - len(todo)} already there")
    if not plan:
        sys.exit(f"No movies in playlist {a.playlist!r}")

    if not any(todo for *_, todo in plan):
        print("\nNothing to do.")
        return
    if not a.go:
        print("\nDry run. Re-run with --go to change the collection.")
        return

    failed = False
    for section, collection, movies, todo in plan:
        if not todo:
            continue
        for i in range(0, len(todo), BATCH):
            batch = todo[i : i + BATCH]
            if collection:
                collection.addItems(batch)
            else:
                collection = section.createCollection(a.collection, items=batch)
        # Read the collection back rather than trusting the write requests
        now = movie_ids(plex.fetchItem(collection.ratingKey))
        missing = [m.title for key, m in movies.items() if key not in now]
        print(f"\n{section.title}: '{a.collection}' now holds {len(now)} movies")
        if missing:
            failed = True
            print(f"NOT added: {', '.join(missing)}", file=sys.stderr)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except (PlexApiException, requests.RequestException) as e:
        sys.exit(f"Plex request failed: {e}")

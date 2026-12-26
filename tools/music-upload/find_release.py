#!/usr/bin/env python3
"""Find the exact MusicBrainz release (and its Discogs link) of a music album folder.

C411 wants a link to the exact release posted (the right pressing, never a Discogs master
release), and reads "ID MusicBrainz" / "ID Discogs" in the NFO to find it in the upload form.

Searches MusicBrainz by barcode, catalog number and title (album.json and tags), then checks
each candidate against the files: track count and track durations. Prints the candidates,
best first. A candidate is picked automatically only when it matches the barcode or catalog
number and the tracklist, and no other one does; otherwise choose with --pick.

With --save, the links (and the barcode when it was unknown) are written to the album.json
next to the release folder (<release>.album.json), where make_nfo.py and make_prez.py read
them as defaults for --musicbrainz / --discogs.

Uses the public MusicBrainz API (no account, 1 request per second). MusicBrainz requires a
contact URL in the User-Agent: set MUSICBRAINZ_CONTACT in .env (e.g. your repo or profile URL).

Usage:
  python tools/music-upload/find_release.py "torrents-creation/<release folder>" [--pick N] [--save]
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

import requests

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from album_meta import Album, album_json_path  # noqa: E402
from common.config import env  # noqa: E402

API = "https://musicbrainz.org/ws/2"
# MusicBrainz answers 503 to a User-Agent without a contact URL
CONTACT_PLACEHOLDER = "https://example.invalid/astrolabe"
DELAY = 1.1  # MusicBrainz allows 1 request per second
RETRIES = 5  # on 503 (rate limited), waiting 3, 6, 9... s
DURATION_TOLERANCE = 2.0  # seconds, mean difference per track
MAX_CANDIDATES = 8


class MusicBrainz:
    def __init__(self):
        self.session = requests.Session()
        contact = env("MUSICBRAINZ_CONTACT") or CONTACT_PLACEHOLDER
        if contact == CONTACT_PLACEHOLDER:
            print("Note: MUSICBRAINZ_CONTACT is not set in .env, using a placeholder contact URL", file=sys.stderr)
        self.session.headers.update({"User-Agent": f"Astrolabe/1.0 ( {contact} )", "Accept": "application/json"})
        self.last = 0.0

    def get(self, path, **params):
        for attempt in range(RETRIES + 1):
            time.sleep(max(0.0, self.last + DELAY - time.monotonic()))
            self.last = time.monotonic()
            try:
                response = self.session.get(f"{API}/{path}", params={**params, "fmt": "json"}, timeout=30)
            except requests.exceptions.SSLError as error:
                sys.exit(f"TLS error reaching MusicBrainz ({error}). Behind the company VPN? Disable it and retry.")
            if response.status_code == 503 and attempt < RETRIES:  # rate limited: back off and retry
                print("  MusicBrainz busy, retrying...", file=sys.stderr)
                time.sleep(3 * (attempt + 1))
                continue
            if response.status_code == 503:
                sys.exit("MusicBrainz 503: rate limited. Wait a minute; check MUSICBRAINZ_CONTACT is a URL.")
            if response.status_code != 200:
                sys.exit(f"MusicBrainz {response.status_code} on {path}: {response.text[:200]}")
            return response.json()

    def search(self, query, limit=10):
        return self.get("release", query=query, limit=limit).get("releases", [])

    def release(self, mbid):
        return self.get(f"release/{mbid}", inc="url-rels+recordings+artist-credits+labels")


def lucene(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def normalize_code(value):
    """Catalog numbers / barcodes compared without spaces, dashes or case: "PCCG 357" ~ "pccg-357"."""
    return re.sub(r"[\s\-_.]", "", value or "").upper()


def credit(artist_credit):
    return "".join(c.get("name", "") + c.get("joinphrase", "") for c in artist_credit or [])


def discogs_link(release):
    for relation in release.get("relations", []):
        if relation.get("type") == "discogs":
            return relation["url"]["resource"]
    return None


def evaluate(album, release):
    """Match details of a looked-up MusicBrainz release against the album files."""
    catnos = {normalize_code(li.get("catalog-number")) for li in release.get("label-info", [])} - {""}
    matches = []
    if album.barcode and normalize_code(album.barcode) == normalize_code(release.get("barcode")):
        matches.append("barcode")
    if album.catalog_number and normalize_code(album.catalog_number) in catnos:
        matches.append("catalog number")
    mb_tracks = [t for medium in release.get("media", []) for t in medium.get("tracks", [])]
    same_count = len(mb_tracks) == len(album.tracks)
    diffs = [abs(t["length"] / 1000 - f.duration) for t, f in zip(mb_tracks, album.tracks) if t.get("length")]
    mean_diff = sum(diffs) / len(diffs) if diffs and same_count else None
    tracklist_ok = same_count and mean_diff is not None and mean_diff <= DURATION_TOLERANCE
    return {
        "release": release,
        "matches": matches,
        "track_count": len(mb_tracks),
        "mean_diff": mean_diff,
        "tracklist_ok": tracklist_ok,
        "url": f"https://musicbrainz.org/release/{release['id']}",
        "discogs": discogs_link(release),
    }


def rank_key(candidate):
    return (bool(candidate["matches"]), candidate["tracklist_ok"], len(candidate["matches"]),
            -(candidate["mean_diff"] if candidate["mean_diff"] is not None else 1e9))


def describe(index, candidate, album):
    release = candidate["release"]
    labels = ", ".join(filter(None, (" ".join(filter(None, ((li.get("label") or {}).get("name"),
                                                             li.get("catalog-number"))))
                                     for li in release.get("label-info", []))))
    formats = "+".join(sorted({m.get("format") or "?" for m in release.get("media", [])}))
    details = ", ".join(filter(None, (release.get("date"), release.get("country"), formats, labels,
                                      release.get("barcode") and f"barcode {release['barcode']}")))
    if candidate["mean_diff"] is not None:
        durations = f"durations ±{candidate['mean_diff']:.1f} s"
    else:
        durations = "durations not comparable"
    cover = "yes" if release.get("cover-art-archive", {}).get("front") else "no"
    lines = [
        f"[{index}] {release['title']} — {credit(release.get('artist-credit'))}",
        f"    {details}",
        f"    {candidate['track_count']}/{len(album.tracks)} tracks, {durations}, "
        f"matches: {', '.join(candidate['matches']) or 'title only'}, cover art: {cover}",
        f"    {candidate['url']}",
        f"    {candidate['discogs'] or 'no Discogs link on MusicBrainz'}",
    ]
    return "\n".join(lines)


def find_candidates(album, mb):
    queries = []
    if album.barcode:
        queries.append(("barcode", f"barcode:{lucene(album.barcode)}"))
    if album.catalog_number:
        queries.append(("catalog number", f"catno:{lucene(album.catalog_number)}"))
    for title in dict.fromkeys([album.title, *album.alternative_titles]):
        queries.append((f'title "{title}"', f"release:{lucene(title)} AND tracks:{len(album.tracks)}"))

    found = {}
    for label, query in queries:
        results = mb.search(query)
        print(f"  {label}: {len(results)} result(s)", file=sys.stderr)
        for result in results:
            found.setdefault(result["id"], result)
    candidates = []
    for mbid in list(found)[:MAX_CANDIDATES]:
        candidates.append(evaluate(album, mb.release(mbid)))
    return sorted(candidates, key=rank_key, reverse=True)


def save_path(album):
    """The album.json next to the release folder. Never inside it: it would end up in the torrent."""
    path = album_json_path(album.folder)
    if path.parent == album.folder:
        sys.exit(f"--save refused: {path} is inside the folder. Run prepare_release.py first, it moves album.json "
                 "next to the release folder (and leaves the download folder untouched).")
    return path


def save_links(album, candidate):
    path = save_path(album)
    meta = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    meta["musicbrainz"] = candidate["url"]
    if candidate["discogs"]:
        meta["discogs"] = candidate["discogs"]
    else:
        meta.pop("discogs", None)
    if not meta.get("barcode") and candidate["release"].get("barcode"):
        meta["barcode"] = candidate["release"]["barcode"]
    path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Saved to {path}")


def main():
    parser = argparse.ArgumentParser(description="Find the exact MusicBrainz / Discogs release of an album folder.")
    parser.add_argument("folder", help="Release folder (audio files, album.json next to it)")
    parser.add_argument("--pick", type=int, metavar="N", help="Choose candidate N instead of the automatic pick")
    parser.add_argument("--save", action="store_true",
                        help="Write the chosen links to <release>.album.json for make_nfo.py / make_prez.py")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    album = Album(args.folder)
    if args.save:
        save_path(album)  # fail before querying MusicBrainz
    print(f"Searching MusicBrainz for {album.title} ({len(album.tracks)} tracks"
          f"{', catalog number ' + album.catalog_number if album.catalog_number else ''}"
          f"{', barcode ' + album.barcode if album.barcode else ''})", file=sys.stderr)
    candidates = find_candidates(album, MusicBrainz())
    if not candidates:
        sys.exit("No release found on MusicBrainz: search Discogs by hand, or pick the release type "
                 "Digital Media on C411 if there is no entry anywhere.")

    print()
    for index, candidate in enumerate(candidates, 1):
        print(describe(index, candidate, album) + "\n")

    if args.pick:
        if not 1 <= args.pick <= len(candidates):
            sys.exit(f"--pick must be between 1 and {len(candidates)}")
        chosen = candidates[args.pick - 1]
    else:
        strong = [c for c in candidates if c["matches"] and c["tracklist_ok"]]
        if len(strong) != 1:
            reason = "several candidates match" if strong else "no candidate matches the barcode / catalog number " \
                                                               "and the tracklist"
            print(f"No automatic pick: {reason}. Check the candidates (cover, label, country) and choose one "
                  "with --pick N.", file=sys.stderr)
            sys.exit(1 if args.save else 0)
        chosen = strong[0]
        print(f"Best match: [{candidates.index(chosen) + 1}]")

    options = f"--musicbrainz {chosen['url']}" + (f" --discogs {chosen['discogs']}" if chosen["discogs"] else "")
    print(f"Options: {options}")
    if not chosen["discogs"]:
        print("No Discogs link on this MusicBrainz release: add --discogs by hand if the release is on Discogs.",
              file=sys.stderr)
    if args.save:
        save_links(album, chosen)


if __name__ == "__main__":
    main()

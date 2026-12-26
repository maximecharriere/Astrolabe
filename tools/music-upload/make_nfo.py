#!/usr/bin/env python3
"""Generate the C411 NFO (English) of a music album folder.

Layout follows the "Exemple NFO - Musique" of the C411 wiki (FervexPrez style):
dotted "Label....: value" fields, a full tracklist with sizes and durations,
playing time and total size. Content follows the C411 Audio rules
(docs/c411-wiki/md/cat-audio.md, "IV. Le NFO"): source, codec, quality, average bit rate
and mode, bit depth, sampling rate, channels, tracklist, number of files, total size,
tags and embedded cover. The MusicBrainz / Discogs IDs (--musicbrainz, --discogs) use the labels
C411's music search reads, so the upload form finds the exact release.

Reads the audio tags/stream info and, when present, album.json from VideoGameMusicDownloader.
Writes <release name>.nfo next to the release folder (or in --output). C411 forbids .nfo
files inside the release folder.

Usage:
  python tools/music-upload/make_nfo.py "torrents-creation/<release folder>"
"""

import argparse
import re
import sys
from pathlib import Path

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from album_meta import (  # noqa: E402
    Album, CODEC_NAMES, add_reference_args, add_release_args, discogs_id, format_duration, image_size, musicbrainz_id,
    resolve_reference_args,
)
from common.units import human_size  # noqa: E402

WIDTH = 70
LABEL_WIDTH = 35
RULE = "━" * WIDTH
CHANNEL_NAMES = {1: "mono", 2: "stereo"}


def banner(text):
    return [RULE, text.center(WIDTH).rstrip(), RULE]


def field(label, value):
    """"Label..........: value", multi-line values indented under the first line."""
    if value in (None, "", []):
        return []
    if isinstance(value, (list, tuple)):
        value = ", ".join(value)
    lines = str(value).splitlines()
    pad = " " * (LABEL_WIDTH + 2)
    return [f"{label:.<{LABEL_WIDTH}}: {lines[0]}"] + [pad + line for line in lines[1:]]


def build_nfo(album, release, source, source_url, musicbrainz=None, discogs=None):
    meta = album.meta
    out = banner(f"{album.artist} - {album.title}")
    out += [""]
    out += field("Release", release)
    out += field("Artist", album.artist)
    out += field("Album", album.title)
    out += field("Alternative title", "\n".join(album.alternative_titles))
    out += field("Year", album.year)
    out += field("Genre", album.genre)
    out += field("Album type", meta.get("album_type"))
    out += field("Label", album.label)
    out += field("Catalog number", album.catalog_number)
    out += field("Platform", meta.get("platforms"))
    out += field("Developer", meta.get("developers"))
    out += field("Publisher", meta.get("publishers"))
    out += field("Composer", album.composers)
    out += field("Source", source)
    out += field("Source page", source_url)
    # "ID MusicBrainz" / "ID Discogs" are the labels C411's music search reads in the NFO
    out += field("ID MusicBrainz", musicbrainz_id(musicbrainz))
    out += field("ID Discogs", discogs_id(discogs))

    out += [""] + banner("AUDIO")
    out += field("Codec", CODEC_NAMES.get(album.codec, album.codec))
    out += field("Quality", "Lossless" if album.lossless else "Lossy")
    if album.lossless:
        out += field("Bit depth", f"{album.bits} bits")
    out += field("Sampling rate", f"{album.sample_rate / 1000:g} kHz")
    out += field("Channels", f"{album.channels} channels ({CHANNEL_NAMES.get(album.channels, 'multichannel')})")
    out += field("Average bit rate", f"{album.average_bitrate} kb/s")
    out += field("Bit rate mode", album.bitrate_mode)
    out += field("Encoder", album.encoder)
    incomplete = any(t.missing_tags for t in album.tracks)
    out += field("Tags", f"{'Incomplete' if incomplete else 'Yes'} ({album.tag_format})")
    out += field("Embedded cover", album.embedded_cover)
    if album.front_cover:
        size = image_size(album.front_cover)
        out += field("Front cover", album.front_cover.name + (f" ({size[0]}x{size[1]})" if size else ""))
    out += field("ReplayGain", "Yes" if album.has_replaygain else "No")

    out += [""] + banner("TRACKLIST")
    current_disc = None
    for track in album.tracks:
        if album.disc_count > 1 and track.disc != current_disc:
            current_disc = track.disc
            out += ["", f"Disc {track.disc}"]
        artist = f"{track.artist} - " if track.artist else ""
        out.append(
            f"{track.number:02d}. {artist}{track.title} [{human_size(track.size)}] [{format_duration(track.duration)}]"
        )
    out += [""]
    out += field("Tracks", len(album.tracks))
    out += field("Playing time", format_duration(album.duration))
    out += field("Audio size", human_size(album.audio_size))
    out += field("Files", len(album.files))
    out += field("Total size", human_size(album.total_size))

    if album.extra_files:
        out += [""] + banner("OTHER FILES")
        for path in album.extra_files:
            size = image_size(path) if path.suffix.lower() in (".jpg", ".jpeg", ".png") else None
            dims = f" [{size[0]}x{size[1]}]" if size else ""
            out.append(f"{album.relative(path)}{dims} [{human_size(path.stat().st_size)}]")

    credits = meta.get("credits", "").strip()
    description = meta.get("description", "").strip()
    if description:
        out += [""] + banner("DESCRIPTION") + [""] + description.splitlines()
    if credits:
        credits = re.sub(r"\n{3,}", "\n\n", credits)
        out += [""] + banner("CREDITS") + [""] + credits.splitlines()

    out += ["", RULE]
    return "\n".join(line.rstrip() for line in out) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate the C411 NFO of a music album folder.")
    parser.add_argument("folder", help="Release folder (audio files, cover, Artwork/)")
    add_release_args(parser)
    add_reference_args(parser)
    parser.add_argument("-o", "--output", help="Output folder (default: the release folder's parent)")
    parser.add_argument("--stdout", action="store_true", help="Print the NFO instead of writing a file")
    args = parser.parse_args()

    album = Album(args.folder)
    release = album.release_name(args.tag, args.source, args.edition)
    resolve_reference_args(args, album)
    nfo = build_nfo(album, release, album.source_label(args.source, args.platform),
                    args.source_url, args.musicbrainz, args.discogs)

    for warning in album.warnings + album.check_rules():
        print(f"Warning: {warning}", file=sys.stderr)
    if album.folder.name != release:
        print(f"Warning: folder name differs from the release name\n  folder:  {album.folder.name}\n"
              f"  release: {release}", file=sys.stderr)

    if args.stdout:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdout.write(nfo)
        return
    out_dir = Path(args.output) if args.output else album.folder.parent
    out_path = out_dir / f"{release}.nfo"
    out_path.write_text(nfo, encoding="utf-8", newline="\n")
    print(f"Release: {release}")
    print(f"NFO written: {out_path}")


if __name__ == "__main__":
    main()

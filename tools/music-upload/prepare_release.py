#!/usr/bin/env python3
"""Build a C411-compliant release folder from a downloaded album folder.

Follows the "II. L'organisation des fichiers torrents" rules of docs/c411-wiki/md/cat-audio.md:
  - the folder is named after the release (Artiste.Album.Annee.Codec.[Qualite]-TAG),
  - tracks are renamed "01 - Title.flac" (2-digit track number, then the title),
  - the front cover is copied to the root as cover.jpg / cover.png (the largest front image,
    else the picture embedded in the tracks),
  - the other images go to Artwork/,
  - the cover embedded in the tracks is shrunk to 1400x1400 (lossless) / 1000x1000 (lossy)
    and re-embedded as JPEG when it is larger (audio data is not touched),
  - other files (.cue, .log, .m3u...) are copied as they are; forbidden ones (Thumbs.db, .nfo,
    archives, shortcuts...) are not,
  - info.txt is dropped and album.json is kept next to the folder as <release>.album.json,
    so the folder holds exactly what goes in the torrent.

The source folder is left untouched: files are copied.

Usage:
  python tools/music-upload/prepare_release.py "<downloads>/Super Mario 64 Original Soundtrack (1996)"
"""

import argparse
import io
import re
import shutil
import sys
from pathlib import Path

import mutagen
from mutagen.flac import Picture
from mutagen.id3 import APIC
from PIL import Image

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from album_meta import (  # noqa: E402
    AUDIO_EXTENSIONS, EMBEDDED_COVER_MAX, FORBIDDEN_EXTENSIONS, FORBIDDEN_NAMES, IMAGE_EXTENSIONS,
    SIDECAR_FILES, Album, add_release_args, album_json_path, picture_data,
)
from common.config import ROOT  # noqa: E402

JPEG_QUALITY = 90


def track_file_name(name):
    """ "01. Title.flac" / "1 Title.flac" -> "01 - Title.flac"; other names are kept."""
    match = re.match(r"(\d{1,3})[\s._-]+(.+)$", name)
    return f"{int(match.group(1)):02d} - {match.group(2)}" if match else name


def pick_front_cover(images):
    """The front cover among the album images: the largest one named cover / folder / *front*
    (e.g. "00 Front.jpg", "07 Front digital.png"), booklet pages excluded."""
    candidates = [p for p in images
                  if re.sub(r"^\d+[\s._-]*", "", p.stem.lower()) in ("cover", "folder")
                  or ("front" in p.stem.lower() and "booklet" not in p.stem.lower())]
    def area(path):
        width, height = Image.open(path).size
        return width * height
    return max(candidates, key=area, default=None)


def shrunk_jpeg(data, limit):
    """JPEG bytes of the image, scaled down to fit limit x limit."""
    image = Image.open(io.BytesIO(data)).convert("RGB")
    image.thumbnail((limit, limit), Image.LANCZOS)
    out = io.BytesIO()
    image.save(out, "JPEG", quality=JPEG_QUALITY)
    return out.getvalue(), image.size


def embed_cover(path, data, size):
    """Replace the embedded cover of an audio file. Returns False for unsupported formats."""
    audio = mutagen.File(path)
    kind = type(audio).__name__
    if kind == "FLAC":
        picture = Picture()
        picture.type, picture.mime, picture.desc = 3, "image/jpeg", "Cover"
        picture.width, picture.height, picture.depth = size[0], size[1], 24
        picture.data = data
        audio.clear_pictures()
        audio.add_picture(picture)
    elif kind == "MP3":
        audio.tags.delall("APIC")
        audio.tags.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=data))
    else:
        return False
    audio.save()
    return True


def main():
    parser = argparse.ArgumentParser(description="Build a C411-compliant release folder from an album folder.")
    parser.add_argument("source_folder", help="Downloaded album folder (audio files, images/, album.json)")
    add_release_args(parser)
    parser.add_argument("-o", "--output", default=str(ROOT / "torrents-creation"),
                        help="Folder in which the release folder is created (default: torrents-creation/)")
    args = parser.parse_args()

    src = Path(args.source_folder)
    album = Album(src)
    release = album.release_name(args.tag, args.source, args.edition)
    dest = Path(args.output) / release
    if dest.exists():
        sys.exit(f"Already exists, delete it first: {dest}")
    if not album_json_path(src).exists():
        print("Warning: no album.json, the NFO and prez will miss the catalog number, platforms, credits...\n"
              "  Get it with VideoGameMusicDownloader: python main.py <album url> --info-only", file=sys.stderr)

    audio, images, others, skipped = [], [], [], []
    for path in album.files:
        if path.name.lower() in FORBIDDEN_NAMES or path.suffix.lower() in FORBIDDEN_EXTENSIONS:
            skipped.append(path)
        elif path.suffix.lower() in AUDIO_EXTENSIONS:
            audio.append(path)
        elif path.suffix.lower() in IMAGE_EXTENSIONS:
            images.append(path)
        else:  # .cue, .log, .toc, .m3u... kept where they are
            others.append(path)
    front = pick_front_cover(images)

    dest.mkdir(parents=True)
    for path in audio:
        relative = path.relative_to(src)
        target = dest / relative.parent / track_file_name(path.name)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    front_label = front.relative_to(src) if front else "NONE"
    if front:
        shutil.copy2(front, dest / f"cover{front.suffix.lower().replace('.jpeg', '.jpg')}")
    else:  # no front image: use the picture embedded in the first track
        data, _ = picture_data(mutagen.File(audio[0]))
        if data:
            extension = "png" if data.startswith(b"\x89PNG") else "jpg"
            (dest / f"cover.{extension}").write_bytes(data)
            front_label = "picture embedded in the tracks"
    for path in images:
        if path != front:
            (dest / "Artwork").mkdir(exist_ok=True)
            shutil.copy2(path, dest / "Artwork" / path.name)
    for path in others:
        (dest / path.relative_to(src)).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest / path.relative_to(src))
    meta_path = album_json_path(src)
    if meta_path.exists():
        shutil.copy2(meta_path, dest.parent / f"{release}.album.json")

    # Embedded covers: shrink the ones over the size limit, embed the front cover where missing
    limit = EMBEDDED_COVER_MAX[album.lossless]
    shrunk, unsupported = {}, []
    for path in sorted(p for p in dest.rglob("*") if p.suffix.lower() in AUDIO_EXTENSIONS):
        data, _ = picture_data(mutagen.File(path))
        missing = data is None
        if missing and front:
            data = front.read_bytes()
        if data is None:
            continue
        if not missing and max(Image.open(io.BytesIO(data)).size) <= limit:
            continue
        key = hash(data)
        if key not in shrunk:
            shrunk[key] = shrunk_jpeg(data, limit)
        if not embed_cover(path, *shrunk[key]):
            unsupported.append(path.name)

    print(f"Release folder: {dest}")
    print(f"  {len(audio)} tracks, front cover: {front_label}, "
          f"{len(images) - bool(front)} image(s) in Artwork/")
    for data, size in shrunk.values():
        print(f"  Embedded cover set to {size[0]}x{size[1]} JPEG ({len(data) // 1024} KiB)")
    for path in skipped:
        print(f"  Not copied: {path.relative_to(src)}")
    if unsupported:
        print(f"Warning: cannot re-embed the cover in {', '.join(unsupported)}", file=sys.stderr)

    for problem in Album(dest).check_rules():
        print(f"Warning: {problem}", file=sys.stderr)
    print("\nNext: make_nfo.py, make_prez.py and make_torrent.py on the release folder.")


if __name__ == "__main__":
    main()

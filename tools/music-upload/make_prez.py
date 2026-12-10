#!/usr/bin/env python3
"""Generate the C411 BBCode presentation (French) of a music album folder.

Covers the fields the C411 wiki requires for Audio uploads: cover image, description,
artist / album / year, track count, total size, source, codec, bit depth and sampling
rate, full tracklist with durations.

Images must be hosted on a host C411 accepts (imgbox, pixhost, zupimages, casimages...):
pass their URLs with --cover-url / --scan-url. Without --cover-url a placeholder is left.

The French description is generated from album.json (game, platforms, developer, catalog
number, composers). Replace it with your own text with --synopsis <file>.

Release tag: --tag, else RELEASE_TAG from the environment / the repo's .env, else NOTAG.

Usage:
  python tools/music-upload/make_prez.py "torrents-creation/<album folder>" --tag COPE --cover-url https://...
"""

import argparse
import sys
from pathlib import Path
from urllib.parse import quote, quote_plus

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from album_meta import Album, format_duration, image_size  # noqa: E402
from common.config import env  # noqa: E402
from common.units import human_size  # noqa: E402

# BBCode look. Check the rendering with C411's "Aperçu" and adjust here.
ACCENT = "#a855f7"  # C411 accent violet, readable on the light and dark themes
SIZE_TITLE = 6
SIZE_SUBTITLE = 4
SIZE_SECTION = 4
COVER_PLACEHOLDER = "URL_DE_LA_COVER"

ALBUM_TYPES_FR = {
    "soundtrack": "Bande originale",
    "arrangement": "Album d'arrangements",
    "remix": "Album de remixes",
    "gamerip": "Gamerip (musiques extraites du jeu)",
    "compilation": "Compilation",
    "single": "Single",
    "vocal": "Album vocal",
}
GENRES_FR = {"soundtrack": "Bande originale", "classical": "Classique", "electronic": "Électronique"}
CHANNELS_FR = {1: "1.0 (mono)", 2: "2.0 (stéréo)"}


def fr_number(text):
    return text.replace(".", ",")


def fr_size(size):
    return fr_number(human_size(size)).replace("iB", "io")


def fr_join(names):
    names = [n for n in names if n]
    if len(names) < 2:
        return "".join(names)
    return ", ".join(names[:-1]) + " et " + names[-1]


def section(title):
    return ["", f"[color={ACCENT}][b][size={SIZE_SECTION}]{title}[/size][/b][/color]", ""]


def field(label, value):
    if value in (None, "", []):
        return []
    if isinstance(value, (list, tuple)):
        value = ", ".join(value)
    return [f"[b]{label} :[/b] {value}"]


def auto_synopsis(album):
    meta = album.meta
    kind = ALBUM_TYPES_FR.get((meta.get("album_type") or "soundtrack").lower(), "Album")
    text = f"{kind} du jeu vidéo [b]{album.game}[/b]"
    if meta.get("platforms"):
        text += f" ({', '.join(meta['platforms'])})"
    developers, publishers = meta.get("developers", []), meta.get("publishers", [])
    if developers and developers == publishers:
        text += f", développé et édité par {fr_join(developers)}"
    else:
        if developers:
            text += f", développé par {fr_join(developers)}"
        if publishers:
            text += f"{' et' if developers else ','} édité par {fr_join(publishers)}"
    text += "."
    if album.year:
        text += f" L'album est paru en {album.year}"
        if album.catalog_number:
            text += f" sous la référence {album.catalog_number}"
        text += "."
    if album.composers:
        text += f" Musique composée par [b]{fr_join(album.composers)}[/b]."
    # Track artists who are not composers: voice actors, performers...
    guests = {}
    for track in album.tracks:
        if track.artist and track.artist not in album.composers and track.artist != album.artist:
            guests.setdefault(track.artist, []).append(f"{track.number:02d}")
    if guests:
        parts = [f"{name} (piste{'s' if len(nums) > 1 else ''} {', '.join(nums)})" for name, nums in guests.items()]
        text += f" Avec la participation de {fr_join(parts)}."
    return text


def reference_links(album):
    if album.catalog_number:
        query = album.catalog_number
        return [
            ("VGMdb", f"https://vgmdb.net/search?q={quote_plus(query)}"),
            ("MusicBrainz", f"https://musicbrainz.org/search?query={quote('catno:' + query)}&type=release&method=advanced"),
            ("Discogs", f"https://www.discogs.com/search/?q={quote_plus(query)}&type=release"),
        ]
    query = f"{album.artist} {album.title}"
    return [
        ("VGMdb", f"https://vgmdb.net/search?q={quote_plus(album.title)}"),
        ("MusicBrainz", f"https://musicbrainz.org/search?query={quote_plus(query)}&type=release"),
        ("Discogs", f"https://www.discogs.com/search/?q={quote_plus(query)}&type=release"),
    ]


def build_prez(album, source, cover_url, scan_urls, synopsis):
    meta = album.meta
    quality = f"{album.bits} bits / {fr_number(f'{album.sample_rate / 1000:g}')} kHz" if album.lossless \
        else f"{album.average_bitrate} kb/s"
    track_count = len(album.tracks)

    out = ["[center]", f"[img]{cover_url or COVER_PLACEHOLDER}[/img]", ""]
    out.append(f"[size={SIZE_TITLE}][b]{album.title}[/b][/size]")
    out.append(f"[size={SIZE_SUBTITLE}]{album.artist} • {album.year}[/size]")
    for alt in album.alternative_titles:
        out.append(f"[i]{alt}[/i]")
    out += ["", f"[b][color={ACCENT}]{album.codec}[/color][/b] • {quality} • {source} • {track_count} pistes"
                f" • {format_duration(album.duration)} • {fr_size(album.total_size)}", "[/center]"]

    out += section("Présentation")
    out += synopsis.strip().splitlines()
    if meta.get("description"):
        out += ["", "[quote]" + meta["description"].strip() + "[/quote]"]

    out += section("Informations")
    out += field("Artiste", album.artist)
    out += field("Album", album.title)
    out += field("Titre original", " / ".join(album.alternative_titles))
    out += field("Année", album.year)
    out += field("Genre", GENRES_FR.get(album.genre.lower(), album.genre))
    out += field("Label", album.label)
    out += field("Référence catalogue", album.catalog_number)
    out += field("Plateforme(s)", meta.get("platforms"))
    out += field("Développeur", meta.get("developers"))
    out += field("Éditeur", meta.get("publishers"))
    out += field("Compositeur(s)", album.composers)

    out += section("Caractéristiques techniques")
    out += field("Source", source)
    out += field("Format", f"{album.codec} ({'sans perte' if album.lossless else 'avec perte'})")
    if album.lossless:
        out += field("Profondeur", f"{album.bits} bits")
    out += field("Fréquence d'échantillonnage", f"{fr_number(f'{album.sample_rate / 1000:g}')} kHz")
    out += field("Canaux", CHANNELS_FR.get(album.channels, f"{album.channels} canaux"))
    out += field("Débit moyen", f"{album.average_bitrate} kb/s")
    out += field("Nombre de pistes", track_count)
    out += field("Durée totale", format_duration(album.duration))
    out += field("Taille totale", fr_size(album.total_size))

    out += section("Liste des pistes")
    current_disc = None
    for track in album.tracks:
        if album.disc_count > 1 and track.disc != current_disc:
            current_disc = track.disc
            out += ["", f"[u]Disque {track.disc}[/u]"]
        guest = f" — {track.artist}" if track.artist and track.artist != album.artist else ""
        out.append(f"[b]{track.number:02d}.[/b] {track.title}{guest} [i]({format_duration(track.duration)})[/i]")

    out += section("Contenu du torrent")
    out.append(f"• {track_count} fichiers {album.codec} ({fr_size(album.audio_size)})")
    for path in album.extra_files:
        size = image_size(path)
        dims = f", {size[0]}x{size[1]}" if size else ""
        out.append(f"• {album.relative(path)} ({fr_size(path.stat().st_size)}{dims})")
    if scan_urls:
        out += ["", "[center]"] + [f"[img]{url}[/img]" for url in scan_urls] + ["[/center]"]

    if album.composers or meta.get("credits"):
        out += section("Crédits")
        out += field("Composition", fr_join(album.composers))
        if meta.get("credits"):
            credits = "\n".join(line.rstrip() for line in meta["credits"].strip().splitlines())
            while "\n\n\n" in credits:
                credits = credits.replace("\n\n\n", "\n\n")
            out += ["", f"[quote]{credits}[/quote]"]

    out += section("Liens")
    out.append(" • ".join(f"[url={url}]{name}[/url]" for name, url in reference_links(album)))

    out += ["", "[center][i]Bonne écoute ! Merci de rester en seed après votre téléchargement :)[/i][/center]"]
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate the C411 BBCode presentation of a music album folder.")
    parser.add_argument("folder", help="Album folder (audio files, images/, album.json)")
    parser.add_argument("--tag", default=env("RELEASE_TAG") or "NOTAG",
                        help="Release tag (default: RELEASE_TAG env var, else NOTAG)")
    parser.add_argument("--source", default="WEB", help="Source shown in the prez (default: WEB)")
    parser.add_argument("--cover-url", help="Hosted cover image URL (imgbox, pixhost...)")
    parser.add_argument("--scan-url", action="append", default=[], help="Hosted scan URL (repeatable)")
    parser.add_argument("--synopsis", help="UTF-8 text file replacing the generated French description")
    parser.add_argument("-o", "--output", help="Output folder (default: the album folder's parent)")
    parser.add_argument("--stdout", action="store_true", help="Print the prez instead of writing a file")
    args = parser.parse_args()

    album = Album(args.folder)
    release = album.release_name(args.tag)
    synopsis = Path(args.synopsis).read_text(encoding="utf-8") if args.synopsis else auto_synopsis(album)
    prez = build_prez(album, args.source, args.cover_url, args.scan_url, synopsis)

    for warning in album.warnings:
        print(f"Warning: {warning}", file=sys.stderr)
    if not args.cover_url:
        print(f"Warning: no --cover-url, replace {COVER_PLACEHOLDER} in the prez", file=sys.stderr)

    if args.stdout:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdout.write(prez)
        return
    out_dir = Path(args.output) if args.output else album.folder.parent
    out_path = out_dir / f"{release}.prez.txt"
    out_path.write_text(prez, encoding="utf-8", newline="\n")
    print(f"Release: {release}")
    print(f"Prez written: {out_path}")


if __name__ == "__main__":
    main()

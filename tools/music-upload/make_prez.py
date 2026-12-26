#!/usr/bin/env python3
"""Generate the C411 BBCode presentation (French) of a music album folder.

Follows the layout of C411's own music template (the banners and the tracklist table of the
"Recherche musicale" prez), with the content the C411 Audio rules require
(docs/c411-wiki/md/cat-audio.md, "III. La présentation"):

  header        title, artist • year, original title, codec • quality • source • tracks • duration • size
  cover         --cover-url, else the Cover Art Archive front of the --musicbrainz release
  Informations  artist, album, year, genre, type, label, catalog number, barcode, platforms,
                developer, publisher, composers, reference links (MusicBrainz | Discogs)
  Détails       source (with the store page link), format, depth, sampling rate, channels,
                average bit rate and mode, track count, total duration, spectrograms
  Pistes        [table] tracklist with durations and a TOTAL row
  Téléchargement  release name, number of files, total size

Images must be hosted on a host C411 accepts (imgbox, pixhost, Cover Art Archive...).

Usage:
  python tools/music-upload/make_prez.py "torrents-creation/<release folder>" \\
      --musicbrainz https://musicbrainz.org/release/<mbid> --discogs https://www.discogs.com/release/<id>
"""

import argparse
import sys
from pathlib import Path

# Make the repo's common/ package importable when this script is run directly
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from album_meta import (  # noqa: E402
    Album, add_reference_args, add_release_args, format_duration, musicbrainz_id, resolve_reference_args,
)
from common.units import human_size  # noqa: E402

# BBCode look. Check the rendering with C411's "Aperçu" and adjust here.
ACCENT = "#a855f7"  # C411 accent violet, readable on the light and dark themes
BANNER = "/images/banners/{}.webp"  # C411's section banners (relative to c411.org)
BANNERS = {
    "info": "c411-informations",
    "tech": "c411-details-techniques",
    "tracks": "pistes",
    "download": "c411-telechargement",
}
COVER_PLACEHOLDER = "URL_DE_LA_COVER"
COVER_ART_ARCHIVE = "https://coverartarchive.org/release/{}/front-1200"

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
    """274,24 Mio (header)."""
    return fr_number(human_size(size)).replace("iB", "io")


def fr_size_short(size):
    """274,2 Mo (download section, as in C411's template)."""
    for unit in ("o", "Ko", "Mo", "Go", "To"):
        if size < 1024 or unit == "To":
            return f"{size} {unit}" if unit == "o" else fr_number(f"{size:.1f} {unit}")
        size /= 1024


def short_duration(seconds):
    """0:04, 3:31, 1:02:03 (tracklist table)."""
    seconds = round(seconds)
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}" if hours else f"{minutes}:{secs:02d}"


def banner(key):
    return ["", f"[img]{BANNER.format(BANNERS[key])}[/img]", ""]


def field(label, value):
    if value in (None, "", []):
        return []
    if isinstance(value, (list, tuple)):
        value = ", ".join(value)
    return [f"[b]{label} :[/b] {value}"]


def row(*cells):
    return "[tr]" + "".join(f"[td]{cell}[/td]" for cell in cells) + "[/tr]"


def tracklist_table(album):
    """One-line [table]: line breaks inside a table would render as blank lines."""
    rows = []
    for track in album.tracks:
        number = f"{track.disc}.{track.number:02d}" if album.disc_count > 1 else str(track.number)
        title = track.title
        if album.release_artist == "VA" and track.artist:
            title = f"{track.artist} - {title}"
        rows.append(row(number, title, short_duration(track.duration)))
    rows.append(row("[b]TOTAL[/b]", "", f"[b]{short_duration(album.duration)}[/b]"))
    return "[table]" + "".join(rows) + "[/table]"


def build_prez(album, release, source, platform, source_url, musicbrainz, discogs, cover_url, spectrogram_urls):
    meta = album.meta
    khz = fr_number(f"{album.sample_rate / 1000:g}")
    quality = f"{album.bits} bits / {khz} kHz" if album.lossless else f"{album.average_bitrate} kb/s"
    track_count = len(album.tracks)
    web_platform = platform if source == "WEB" and platform else None
    source_short = f"{source} ({web_platform})" if web_platform else source
    if web_platform and source_url:
        source_long = f"{source} ([url={source_url}]{web_platform}[/url])"
    else:
        source_long = f"{source_short} ([url={source_url}]{source_url}[/url])" if source_url else source_short

    out = [f"[center][b]{album.title}[/b]", f"{album.artist} • {album.year}"]
    out += [f"[i]{alt}[/i]" for alt in album.alternative_titles]
    out.append(f"[color={ACCENT}][b]{album.codec}[/b][/color] • {quality} • {source_short} • {track_count} pistes"
               f" • {format_duration(album.duration)} • {fr_size(album.total_size)}[/center]")
    out += ["", f"[img]{cover_url or COVER_PLACEHOLDER}[/img]"]

    out += banner("info")
    out += field("Artiste", album.artist)
    out += field("Album", album.title)
    out += field("Titre original", " / ".join(album.alternative_titles))
    out += field("Année", album.year)
    out += field("Genre", GENRES_FR.get(album.genre.lower(), album.genre))
    out += field("Type", ALBUM_TYPES_FR.get(album.album_type.lower(), album.album_type))
    out += field("Label", album.label)
    out += field("Référence catalogue", album.catalog_number)
    out += field("Code-barres", album.barcode)
    out += field("Plateforme(s)", meta.get("platforms"))
    out += field("Développeur", meta.get("developers"))
    out += field("Éditeur", meta.get("publishers"))
    out += field("Compositeur(s)", album.composers)
    links = [f"[url={url}]{name}[/url]" for name, url in (("MusicBrainz", musicbrainz), ("Discogs", discogs)) if url]
    out += field("Lien de référence", " | ".join(links))

    out += banner("tech")
    out += field("Source", source_long)
    out += field("Format", f"{album.codec} ({'sans perte' if album.lossless else 'avec perte'})")
    if album.lossless:
        out += field("Profondeur", f"{album.bits} bits")
    out += field("Fréquence d'échantillonnage", f"{khz} kHz")
    out += field("Canaux", CHANNELS_FR.get(album.channels, f"{album.channels} canaux"))
    out += field("Débit moyen", f"{album.average_bitrate} kb/s ({album.bitrate_mode})")
    out += field("Nombre de pistes", track_count)
    out += field("Durée totale", format_duration(album.duration))
    if spectrogram_urls:
        out += ["", "[center][b]Spectrogramme[/b]"] + [f"[img]{url}[/img]" for url in spectrogram_urls]
        out[-1] += "[/center]"

    out += banner("tracks")
    out.append(tracklist_table(album))

    out += banner("download")
    out += field("Release", release)
    out += field("Nombre de fichier(s)", len(album.files))
    out += field("Poids total", fr_size_short(album.total_size))

    out += ["", "[center][i]Bonne écoute ! Merci de rester en seed après votre téléchargement :)[/i][/center]"]
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate the C411 BBCode presentation of a music album folder.")
    parser.add_argument("folder", help="Release folder (audio files, cover, Artwork/)")
    add_release_args(parser)
    add_reference_args(parser)
    parser.add_argument("--cover-url", help="Hosted cover image URL (default: the Cover Art Archive front of the "
                                            "--musicbrainz release)")
    parser.add_argument("--spectrogram-url", action="append", default=[],
                        help="Hosted spectrogram URL (repeatable), recommended for hi-res releases")
    parser.add_argument("-o", "--output", help="Output folder (default: the release folder's parent)")
    parser.add_argument("--stdout", action="store_true", help="Print the prez instead of writing a file")
    args = parser.parse_args()

    album = Album(args.folder)
    release = album.release_name(args.tag, args.source, args.edition)
    resolve_reference_args(args, album)
    source_url = args.source_url
    cover_url = args.cover_url
    if not cover_url and args.musicbrainz:
        cover_url = COVER_ART_ARCHIVE.format(musicbrainz_id(args.musicbrainz))
    prez = build_prez(album, release, args.source, args.platform or album.platform, source_url,
                      args.musicbrainz, args.discogs, cover_url, args.spectrogram_url)

    warnings = album.warnings + album.check_rules()
    if not cover_url:
        warnings.append(f"no --cover-url nor --musicbrainz, replace {COVER_PLACEHOLDER} in the prez")
    elif not args.cover_url:
        warnings.append("cover taken from the Cover Art Archive: check the release has a front image there")
    if not (args.musicbrainz or args.discogs):
        if args.source == "WEB":
            warnings.append("no --musicbrainz / --discogs link: recommended, C411 uses them to identify the release")
        else:
            warnings.append(f"no --musicbrainz / --discogs link: mandatory for a {args.source} source "
                            "(the exact release, with the right pressing)")
    if args.source == "WEB" and not source_url:
        warnings.append("no --source-url: the store page is the reference link of a WEB release")
    if album.hi_res and not args.spectrogram_url:
        warnings.append("hi-res release, a spectrogram of 2 full tracks is recommended (--spectrogram-url)")
    for warning in warnings:
        print(f"Warning: {warning}", file=sys.stderr)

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

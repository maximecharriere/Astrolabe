"""Read an album folder for the C411 release tools, and check it against the C411 Audio rules.

Combines three sources:
  - the audio files themselves (stream info + tags, via mutagen),
  - album.json written by VideoGameMusicDownloader (catalog number, platforms, credits...),
    found in the folder or next to it as "<folder name>.album.json",
  - the files present in the folder (what will end up in the torrent).

Rules: docs/c411-wiki/md/cat-audio.md.
"""

import argparse
import io
import json
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import mutagen

from common.config import env

AUDIO_EXTENSIONS = {".flac", ".mp3", ".m4a", ".ogg", ".opus", ".wav", ".aif", ".aiff", ".wv"}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}
# Downloader sidecar files: read by these tools, but not shipped in the torrent
SIDECAR_FILES = {"info.txt", "album.json"}
LOSSLESS_CODECS = {"FLAC", "ALAC", "WAV", "AIFF", "WavPack"}
CODEC_NAMES = {
    "FLAC": "FLAC (Free Lossless Audio Codec)",
    "ALAC": "ALAC (Apple Lossless Audio Codec)",
    "MP3": "MP3 (MPEG-1 Audio Layer III)",
    "AAC": "AAC (Advanced Audio Coding)",
    "Vorbis": "Ogg Vorbis",
    "Opus": "Ogg Opus",
    "WAV": "WAV (PCM)",
    "AIFF": "AIFF (PCM)",
    "WavPack": "WavPack",
}

# --source values -> mention in the release title (only rips are named there)
SOURCES = {
    "WEB": None,
    "CD": "CD-Rip",
    "Vinyle": "Vinyle-Rip",
    "SACD": None,
    "DVD-Audio": None,
    "Blu-ray Audio": None,
    "CD DTS": None,
}
# album.json "source" -> platform name shown with a WEB source
PLATFORMS = {"khinsider": "KHInsider"}

# C411 Audio rules
FRONT_COVER_NAMES = {"cover", "front", "folder"}
COVER_MIN = 500
EMBEDDED_COVER_MAX = {True: 1400, False: 1000}  # by lossless
LOSSY_MIN_KBPS = {"MP3": 128, "AAC": 256, "Opus": 128, "Vorbis": 192, "WMA": 256}
FORBIDDEN_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}
FORBIDDEN_EXTENSIONS = {".url", ".lnk", ".exe", ".rar", ".zip", ".7z", ".nfo"}
REQUIRED_TAGS = {
    "artist": "artist",
    "album": "album",
    "title": "title",
    "track number": "tracknumber",
    "year": "date",
    "genre": "genre",
    "album artist": ("albumartist", "album artist", "album_artist"),
}


@dataclass
class Track:
    path: Path
    size: int
    duration: float
    codec: str
    sample_rate: int
    bits: int | None
    channels: int
    bitrate: int  # bit/s, audio stream only when the format allows it
    mode: str  # MP3 bitrate mode (CBR, VBR, ABR), else ""
    number: int
    disc: int
    title: str
    artist: str
    picture: str  # embedded cover, e.g. "1400x1400 JPG", or ""
    picture_size: tuple | None
    tag_format: str
    missing_tags: list


def tag(audio, *keys):
    """First non-empty value among tag keys (case-insensitive for Vorbis comments)."""
    tags = audio.tags if audio is not None else None
    if not tags:
        return ""
    for key in keys:
        try:
            values = tags[key]
        except (KeyError, ValueError):
            continue
        if isinstance(values, (list, tuple)):
            values = values[0] if values else ""
        value = str(values).strip()
        if value:
            return value
    return ""


def first_int(value, default=0):
    match = re.match(r"\s*(\d+)", value or "")
    return int(match.group(1)) if match else default


def codec_of(audio):
    kind = type(audio).__name__
    if kind == "MP4":
        return "ALAC" if "alac" in (getattr(audio.info, "codec", "") or "") else "AAC"
    return {"OggVorbis": "Vorbis", "OggOpus": "Opus", "WAVE": "WAV"}.get(kind, kind)


def tag_format_of(audio):
    kind = type(audio).__name__
    if kind in ("FLAC", "OggVorbis", "OggOpus", "OggFLAC"):
        return "Vorbis comments"
    if kind == "MP3":
        version = getattr(audio.tags, "version", None)
        return f"ID3v2.{version[1]}" if version else "ID3"
    if kind == "MP4":
        return "MP4 (iTunes)"
    if kind in ("WavPack", "MonkeysAudio"):
        return "APEv2"
    return type(audio.tags).__name__ if audio.tags is not None else ""


def picture_data(audio):
    """(bytes, mime) of the first embedded picture, or (None, None)."""
    pictures = getattr(audio, "pictures", None)
    if pictures:
        return pictures[0].data, pictures[0].mime
    tags = audio.tags
    if tags is not None:
        for key in tags.keys():
            if str(key).startswith("APIC"):
                return tags[key].data, tags[key].mime
        if "covr" in tags and tags["covr"]:
            return bytes(tags["covr"][0]), ""
    return None, None


def picture_of(audio):
    """("1400x1400 JPG", (1400, 1400)) for the embedded cover, ("", None) without one."""
    data, mime = picture_data(audio)
    if data is None:
        return "", None
    size = image_size(data)
    kind = "PNG" if data.startswith(b"\x89PNG") else "JPG" if data.startswith(b"\xff\xd8") else \
        (mime or "?").split("/")[-1].upper()
    return (f"{size[0]}x{size[1]} {kind}" if size else kind), size


def unquote_title(title):
    """Some rips wrap titles in quotes ("It's A Me, Mario!"): drop them."""
    if len(title) > 1 and title[0] == title[-1] and title[0] in "\"'":
        return title[1:-1].strip()
    return title


def image_size(source):
    """(width, height) of a PNG or JPEG file (path) or data (bytes), read from its header."""
    with (io.BytesIO(source) if isinstance(source, bytes) else open(source, "rb")) as file:
        head = file.read(26)
        if head.startswith(b"\x89PNG"):
            return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")
        if not head.startswith(b"\xff\xd8"):
            return None
        file.seek(2)
        while True:
            marker = file.read(4)
            if len(marker) < 4 or marker[0] != 0xFF:
                return None
            length = int.from_bytes(marker[2:4], "big")
            # SOF0-SOF15 frame headers hold the size (C4/C8/CC are not frames)
            if 0xC0 <= marker[1] <= 0xCF and marker[1] not in (0xC4, 0xC8, 0xCC):
                data = file.read(5)
                return int.from_bytes(data[3:5], "big"), int.from_bytes(data[1:3], "big")
            file.seek(length - 2, 1)


def read_track(path):
    audio = mutagen.File(path)
    if audio is None:
        raise ValueError(f"Unsupported audio file: {path}")
    easy = mutagen.File(path, easy=True) or audio
    info = audio.info
    picture, picture_size = picture_of(audio)
    mode = str(getattr(info, "bitrate_mode", "")).rsplit(".", 1)[-1] if codec_of(audio) == "MP3" else ""
    missing = [label for label, keys in REQUIRED_TAGS.items()
               if not tag(easy, *(keys if isinstance(keys, tuple) else (keys,)))]
    return Track(
        path=path,
        size=path.stat().st_size,
        duration=info.length,
        codec=codec_of(audio),
        sample_rate=getattr(info, "sample_rate", 0),
        bits=getattr(info, "bits_per_sample", None) or None,
        channels=getattr(info, "channels", 0),
        bitrate=getattr(info, "bitrate", 0) or 0,
        mode="" if mode == "UNKNOWN" else mode,
        number=first_int(tag(easy, "tracknumber")),
        disc=first_int(tag(easy, "discnumber"), default=1),
        title=unquote_title(tag(easy, "title")) or path.stem,
        artist=tag(easy, "artist"),
        picture=picture,
        picture_size=picture_size,
        tag_format=tag_format_of(audio),
        missing_tags=missing,
    )


def ascii_fold(text):
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()


def dotted(text):
    """C411 naming: dots as the only separator, no accents or special characters."""
    text = ascii_fold(text).replace("&", " and ")
    return re.sub(r"[^A-Za-z0-9]+", ".", text).strip(".")


def khz(sample_rate):
    return f"{sample_rate / 1000:g}kHz"


def format_duration(seconds):
    seconds = round(seconds)
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}" if hours else f"{minutes:02d}:{secs:02d}"


def most_common(values):
    values = [v for v in values if v]
    return Counter(values).most_common(1)[0][0] if values else None


def add_release_args(parser):
    """Options shared by the scripts that compute the release name."""
    parser.add_argument("--tag", default=env("RELEASE_TAG") or "NOTAG",
                        help="Release tag (default: RELEASE_TAG env var, else NOTAG)")
    parser.add_argument("--source", default="WEB", choices=SOURCES,
                        help="Source of the files (default: WEB). CD and Vinyle are named in the title")
    parser.add_argument("--platform", help="WEB platform shown with the source "
                                           "(default: from album.json, e.g. KHInsider)")
    parser.add_argument("--edition", help='Special edition, e.g. "Remaster 2017" -> (Remaster.2017) in the title')


MBID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.IGNORECASE)


def musicbrainz_url(value):
    """argparse type: MusicBrainz release URL or MBID -> release URL."""
    match = MBID_RE.search(value)
    if "release-group" in value or not match:
        raise argparse.ArgumentTypeError("expected a MusicBrainz release URL or ID (not a release group)")
    return value if value.startswith("http") else f"https://musicbrainz.org/release/{match.group(0).lower()}"


def discogs_url(value):
    """argparse type: Discogs release URL or ID (613185, r613185) -> release URL."""
    match = re.search(r"/release/(\d+)", value) or re.fullmatch(r"r?(\d+)", value.strip())
    if "/master/" in value or not match:
        raise argparse.ArgumentTypeError("expected a Discogs release URL or ID (never a master release)")
    return value if value.startswith("http") else f"https://www.discogs.com/release/{match.group(1)}"


def musicbrainz_id(url):
    return MBID_RE.search(url).group(0).lower() if url else None


def discogs_id(url):
    return "r" + re.search(r"/release/(\d+)", url).group(1) if url else None


def add_reference_args(parser):
    """Reference links shared by the NFO and prez scripts."""
    parser.add_argument("--source-url", help="Page the files come from, e.g. the store page for WEB "
                                             "(default: album.json url)")
    parser.add_argument("--musicbrainz", type=musicbrainz_url, metavar="URL",
                        help="Exact MusicBrainz release, URL or MBID (default: saved by find_release.py)")
    parser.add_argument("--discogs", type=discogs_url, metavar="URL",
                        help="Exact Discogs release, URL or ID, never a master release "
                             "(default: saved by find_release.py)")


def resolve_reference_args(args, album):
    """Fill --musicbrainz / --discogs / --source-url defaults from album.json."""
    args.musicbrainz = args.musicbrainz or (album.musicbrainz_url and musicbrainz_url(album.musicbrainz_url))
    args.discogs = args.discogs or (album.discogs_url and discogs_url(album.discogs_url))
    args.source_url = args.source_url or album.reference_url


def album_json_path(folder):
    """album.json inside the folder, else "<folder name>.album.json" next to it."""
    inside = folder / "album.json"
    return inside if inside.exists() else folder.parent / f"{folder.name}.album.json"


class Album:
    def __init__(self, folder):
        self.folder = Path(folder)
        if not self.folder.is_dir():
            raise ValueError(f"Not a folder: {self.folder}")
        meta_path = album_json_path(self.folder)
        self.meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

        self.files = sorted(
            p for p in self.folder.rglob("*")
            if p.is_file()
            and not (p.parent == self.folder and p.name in SIDECAR_FILES)
        )
        audio_paths = [p for p in self.files if p.suffix.lower() in AUDIO_EXTENSIONS]
        if not audio_paths:
            raise ValueError(f"No audio files in {self.folder}")
        self.tracks = sorted((read_track(p) for p in audio_paths), key=lambda t: (t.disc, t.number, t.path.name))
        self.extra_files = [p for p in self.files if p.suffix.lower() not in AUDIO_EXTENSIONS]
        self._first = mutagen.File(self.tracks[0].path, easy=True)
        self.warnings = []
        self._check_consistency()

    def _album_tag(self, *keys):
        return tag(self._first, *keys)

    def _check_consistency(self):
        for label, values in (
            ("codec", {t.codec for t in self.tracks}),
            ("bit depth", {t.bits for t in self.tracks}),
            ("sample rate", {t.sample_rate for t in self.tracks}),
        ):
            if len(values) > 1:
                self.warnings.append(f"Mixed {label} across tracks: {sorted(map(str, values))}")
        numbers = [(t.disc, t.number) for t in self.tracks]
        if len(set(numbers)) != len(numbers) or 0 in (n for _, n in numbers):
            self.warnings.append("Missing or duplicated track numbers in tags")

    # --- descriptive metadata -------------------------------------------------

    @property
    def title(self):
        return self.meta.get("name") or self._album_tag("album") or self.folder.name

    @property
    def artist(self):
        album_artist = self._album_tag("albumartist", "album artist", "album_artist")
        if album_artist:
            return album_artist
        composers = self.composers
        if len(composers) == 1:
            return composers[0]
        if composers:
            return "Various Artists"
        return most_common(t.artist for t in self.tracks) or "Unknown Artist"

    @property
    def release_artist(self):
        """Artist in the release title: VA when there are several main artists."""
        if self.artist.lower() in ("various artists", "various", "va"):
            return "VA"
        if not self._album_tag("albumartist", "album artist", "album_artist") and len(self.composers) > 1:
            return "VA"
        return self.artist

    @property
    def composers(self):
        return self.meta.get("composers") or [c for c in [self._album_tag("composer")] if c]

    @property
    def year(self):
        return str(self.meta.get("year") or self._album_tag("date", "year"))[:4]

    @property
    def alternative_titles(self):
        return self.meta.get("alternative_titles", [])

    @property
    def genre(self):
        return self._album_tag("genre")

    @property
    def label(self):
        return self._album_tag("label", "organization", "publisher")

    @property
    def catalog_number(self):
        return self.meta.get("catalog_number") or self._album_tag("catalognumber", "catalog #", "catalog", "labelno")

    @property
    def barcode(self):
        return self.meta.get("barcode") or self._album_tag("barcode", "upc", "ean")

    @property
    def musicbrainz_url(self):
        """Exact MusicBrainz release, saved in album.json by find_release.py."""
        return self.meta.get("musicbrainz")

    @property
    def discogs_url(self):
        """Exact Discogs release, saved in album.json by find_release.py."""
        return self.meta.get("discogs")

    @property
    def album_type(self):
        return self.meta.get("album_type") or ""

    @property
    def reference_url(self):
        """Page the files come from (album.json url), the prez's reference link for a WEB release."""
        return self.meta.get("url", "")

    @property
    def platform(self):
        source = self.meta.get("source", "")
        return PLATFORMS.get(source, source)

    @property
    def game(self):
        """Album name without the trailing "Original Soundtrack" / "OST" wording."""
        name = re.sub(r"[\s:\-]*(original\s+)?(game\s+)?(sound\s*track|ost)\s*$", "", self.title, flags=re.I)
        return name.strip() or self.title

    # --- technical properties -------------------------------------------------

    @property
    def codec(self):
        return most_common(t.codec for t in self.tracks)

    @property
    def lossless(self):
        return self.codec in LOSSLESS_CODECS

    @property
    def hi_res(self):
        return (self.bits or 0) > 16 or (self.sample_rate or 0) > 48000

    @property
    def bits(self):
        return most_common(t.bits for t in self.tracks)

    @property
    def sample_rate(self):
        return most_common(t.sample_rate for t in self.tracks)

    @property
    def channels(self):
        return most_common(t.channels for t in self.tracks)

    @property
    def duration(self):
        return sum(t.duration for t in self.tracks)

    @property
    def audio_size(self):
        return sum(t.size for t in self.tracks)

    @property
    def total_size(self):
        return sum(p.stat().st_size for p in self.files)

    @property
    def average_bitrate(self):
        """Duration-weighted average of the per-track audio bitrates, in kb/s."""
        weighted = sum(t.bitrate * t.duration for t in self.tracks)
        return round(weighted / self.duration / 1000) if self.duration else 0

    @property
    def bitrate_mode(self):
        """CBR or VBR (lossless codecs are variable by nature)."""
        if self.lossless:
            return "VBR"
        mode = most_common(t.mode for t in self.tracks)
        if mode:
            return "VBR" if mode == "ABR" else mode
        return "CBR" if len({round(t.bitrate / 1000) for t in self.tracks}) == 1 else "VBR"

    @property
    def tag_format(self):
        return most_common(t.tag_format for t in self.tracks) or ""

    @property
    def has_replaygain(self):
        return all(tag(mutagen.File(t.path, easy=True), "replaygain_track_gain") for t in self.tracks)

    @property
    def embedded_cover(self):
        pictures = {t.picture for t in self.tracks}
        if pictures == {""}:
            return "none"
        return pictures.pop() if len(pictures) == 1 else "mixed"

    @property
    def front_cover(self):
        """The front cover file at the root (cover / front / folder .jpg / .png), or None."""
        for path in self.files:
            if path.parent == self.folder and path.stem.lower() in FRONT_COVER_NAMES \
                    and path.suffix.lower() in IMAGE_EXTENSIONS:
                return path
        return None

    @property
    def encoder(self):
        if self.codec == "FLAC":
            vendor = getattr(mutagen.File(self.tracks[0].path).tags, "vendor", "")
            match = re.match(r"reference libFLAC ([\d.]+)(?: (\d{8}))?", vendor or "")
            if match:
                return f"libFLAC {match.group(1)}" + (f" ({match.group(2)})" if match.group(2) else "")
            return vendor
        return self._album_tag("encodedby", "encoder")

    @property
    def disc_count(self):
        return len({t.disc for t in self.tracks})

    @property
    def quality_tag(self):
        """Bracketed quality of the release name: [16bit.44.1kHz], or [320kbps] (average for VBR)."""
        if self.lossless:
            return f"[{self.bits}bit.{khz(self.sample_rate)}]"
        return f"[{self.average_bitrate}kbps]"

    def release_name(self, release_tag, source="WEB", edition=None):
        """C411 music naming: Artiste.Album.(Edition).Annee.Source.Codec.[Qualite]-TAG"""
        parts = [dotted(self.release_artist), dotted(self.title)]
        if edition:
            parts.append(f"({dotted(edition)})")
        parts += [self.year, SOURCES.get(source), self.codec, self.quality_tag]
        return ".".join(p for p in parts if p) + f"-{release_tag}"

    def source_label(self, source, platform=None):
        """Source as shown in the prez and NFO: CD, Vinyle, "WEB - Qobuz"..."""
        platform = platform or self.platform
        return f"{source} - {platform}" if source == "WEB" and platform else source

    def relative(self, path):
        return path.relative_to(self.folder).as_posix()

    # --- C411 Audio rules -----------------------------------------------------

    def check_rules(self):
        """Problems against the C411 Audio rules (docs/c411-wiki/md/cat-audio.md)."""
        problems = []
        front = self.front_cover
        if not front:
            problems.append("No front cover at the root (cover/front/folder .jpg or .png): mandatory")
        else:
            size = image_size(front)
            if size and min(size) < COVER_MIN:
                problems.append(f"Front cover {front.name} is {size[0]}x{size[1]}, minimum {COVER_MIN}x{COVER_MIN}")

        limit = EMBEDDED_COVER_MAX[self.lossless]
        no_cover = [t for t in self.tracks if not t.picture]
        if no_cover:
            problems.append(f"{len(no_cover)} track(s) without an embedded cover: mandatory")
        big = [t for t in self.tracks if t.picture_size and max(t.picture_size) > limit]
        if big:
            problems.append(f"Embedded cover {big[0].picture} in {len(big)} track(s): "
                            f"maximum {limit}x{limit} for {'lossless' if self.lossless else 'lossy'}")

        for label in REQUIRED_TAGS:
            missing = [t for t in self.tracks if label in t.missing_tags]
            if missing:
                problems.append(f"Tag '{label}' missing in {len(missing)} track(s), e.g. {missing[0].path.name}")
        if self.disc_count > 1 and any(not tag(mutagen.File(t.path, easy=True), "discnumber") for t in self.tracks):
            problems.append("Multi-disc release: disc number tags are mandatory")

        badly_named = [t for t in self.tracks if not re.match(r"(\d+-)?\d{2}\D", t.path.name)]
        if badly_named:
            problems.append(f"Track file names must start with the 2-digit track number, "
                            f"e.g. '01 - Title{badly_named[0].path.suffix}': {badly_named[0].path.name}")

        for path in self.files:
            if path.name.lower() in FORBIDDEN_NAMES or path.suffix.lower() in FORBIDDEN_EXTENSIONS:
                problems.append(f"Forbidden file in the release: {self.relative(path)}")

        if not self.lossless:
            minimum = LOSSY_MIN_KBPS.get(self.codec)
            if self.codec == "MP3" and self.bitrate_mode == "CBR" and self.average_bitrate < 320:
                problems.append(f"MP3 CBR under 320 kbps is forbidden ({self.average_bitrate} kbps)")
            elif minimum and self.average_bitrate < minimum:
                problems.append(f"{self.codec} under the {minimum} kbps minimum ({self.average_bitrate} kbps)")
        return problems

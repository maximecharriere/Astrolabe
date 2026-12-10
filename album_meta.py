"""Read an album folder for the C411 NFO and prez generators.

Combines three sources:
  - the audio files themselves (stream info + tags, via mutagen),
  - album.json written by VideoGameMusicDownloader (catalog number, platforms, credits...),
  - the files present in the folder (what will end up in the torrent).
"""

import json
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import mutagen

AUDIO_EXTENSIONS = {".flac", ".mp3", ".m4a", ".ogg", ".opus", ".wav", ".aif", ".aiff", ".wv"}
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
    number: int
    disc: int
    title: str
    artist: str
    picture: str  # embedded cover, e.g. "1919x1919 PNG", or ""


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


def picture_of(audio):
    pictures = getattr(audio, "pictures", None)
    if pictures:
        pic = pictures[0]
        kind = pic.mime.split("/")[-1].upper().replace("JPEG", "JPG")
        return f"{pic.width}x{pic.height} {kind}" if pic.width else kind
    if audio.tags is not None and any(str(k).startswith("APIC") for k in audio.tags.keys()):
        return "yes"
    if audio.tags is not None and "covr" in audio.tags:
        return "yes"
    return ""


def unquote_title(title):
    """Some rips wrap titles in quotes ("It's A Me, Mario!"): drop them."""
    if len(title) > 1 and title[0] == title[-1] and title[0] in "\"'":
        return title[1:-1].strip()
    return title


def image_size(path):
    """(width, height) of a PNG or JPEG file, read from its header; None if unknown."""
    with open(path, "rb") as file:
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
    return Track(
        path=path,
        size=path.stat().st_size,
        duration=info.length,
        codec=codec_of(audio),
        sample_rate=getattr(info, "sample_rate", 0),
        bits=getattr(info, "bits_per_sample", None) or None,
        channels=getattr(info, "channels", 0),
        bitrate=getattr(info, "bitrate", 0) or 0,
        number=first_int(tag(easy, "tracknumber")),
        disc=first_int(tag(easy, "discnumber"), default=1),
        title=unquote_title(tag(easy, "title")) or path.stem,
        artist=tag(easy, "artist"),
        picture=picture_of(audio),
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


def format_size(size):
    for unit in ("B", "KiB", "MiB", "GiB"):
        if size < 1024 or unit == "GiB":
            return f"{size} B" if unit == "B" else f"{size:.2f} {unit}"
        size /= 1024


def most_common(values):
    values = [v for v in values if v]
    return Counter(values).most_common(1)[0][0] if values else None


class Album:
    def __init__(self, folder):
        self.folder = Path(folder)
        if not self.folder.is_dir():
            raise ValueError(f"Not a folder: {self.folder}")
        meta_path = self.folder / "album.json"
        self.meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

        self.files = sorted(
            p for p in self.folder.rglob("*")
            if p.is_file()
            and not p.name.startswith(".")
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
        if 0 < len(composers) <= 2:
            return " & ".join(composers)
        if composers:
            return "Various Artists"
        return most_common(t.artist for t in self.tracks) or "Unknown Artist"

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
        """Bracketed quality of the release name, e.g. FLAC[16bit.44.1kHz] or MP3[320kbps]."""
        if self.lossless:
            return f"{self.codec}[{self.bits}bit.{khz(self.sample_rate)}]"
        bitrates = {round(t.bitrate / 1000) for t in self.tracks}
        if len(bitrates) == 1:
            return f"{self.codec}[{bitrates.pop()}kbps]"
        return f"{self.codec}[VBR]"

    def release_name(self, release_tag):
        """C411 music naming: Artiste.Nom.Annee.Codec[Bitrate.Frequence]-TAG"""
        parts = [dotted(self.artist), dotted(self.title), self.year]
        return ".".join(p for p in parts if p) + f".{self.quality_tag}-{release_tag}"

    def relative(self, path):
        return path.relative_to(self.folder).as_posix()

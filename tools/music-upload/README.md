# music-upload

Prepare a music album for upload on C411, following the C411 Audio rules
([docs/c411-wiki/md/cat-audio.md](../../docs/c411-wiki/md/cat-audio.md)):

| Script | Makes |
|--------|-------|
| `prepare_release.py` | The release folder: C411 layout, file names and embedded cover |
| `find_release.py` | The exact MusicBrainz release and its Discogs link |
| `make_nfo.py` | The NFO (English, plain text) |
| `make_prez.py` | The presentation (French, BBCode) |

The `.torrent` itself is made by [c411-make-torrent](../c411-make-torrent/).

Made for video game soundtracks downloaded with VideoGameMusicDownloader (KHInsider), but works
with any album folder.

## Workflow

```powershell
# 1. Download the album (VideoGameMusicDownloader writes the audio, images/, info.txt, album.json)
python main.py https://downloads.khinsider.com/game-soundtracks/album/<album> --format flac

# 2. Build the release folder in torrents-creation/
python tools/music-upload/prepare_release.py "<downloads>/<album folder>"

# 3. Find the exact MusicBrainz / Discogs release and save the links next to the folder
python tools/music-upload/find_release.py "torrents-creation/<release>" --save

# 4. NFO, prez and torrent, written next to the release folder
python tools/music-upload/make_nfo.py "torrents-creation/<release>"
python tools/music-upload/make_prez.py "torrents-creation/<release>"
python tools/c411-make-torrent/make_torrent.py "torrents-creation/<release>"
```

With the IDs in the NFO, C411's "Recherche musicale" finds the right release in the upload form.

Then upload `<release>.torrent` with the NFO and prez on C411 (category Audio, sub-category
Musique), download the `.torrent` C411 gives back (it holds your passkey) and add it to
qBittorrent with `torrents-creation/` as save path, so it seeds the release folder as is.

Every script prints warnings for what breaks the C411 rules. Fix them before uploading.

## The release name

`Artiste.Album.(Edition).Année.Source.Codec.[Qualité]-TAG`, e.g.
`Koji.Kondo.Super.Mario.64.Original.Soundtrack.1996.FLAC.[16bit.44.1kHz]-COPE`.

- The artist is the album artist tag, else the composer. Several main artists → `VA`.
- Quality: `[16bit.44.1kHz]` for lossless, the average bit rate `[320kbps]` for lossy.
- The source only appears for rips: `CD-Rip`, `Vinyle-Rip`.
- Accents and special characters are dropped (`Björk` → `Bjork`).

Options shared by all three scripts, to pass identically to each:

| Option | Default | Description |
|--------|---------|-------------|
| `--tag` | `RELEASE_TAG` from `.env`, else `NOTAG` | Release tag. C411 allows a personal tag only on your own creations; a repost keeps the original tag or uses `NOTAG`. |
| `--source` | `WEB` | `WEB`, `CD`, `Vinyle`, `SACD`, `DVD-Audio`, `Blu-ray Audio`, `CD DTS` |
| `--platform` | from `album.json` (`KHInsider`) | Shown with a WEB source: `WEB - KHInsider` |
| `--edition` | | Special edition, e.g. `"Remaster 2017"` → `(Remaster.2017)` |

## prepare_release.py

Copies the album into `torrents-creation/<release name>/` (the source folder is not changed):

- Tracks renamed `01 - Title.flac` (2-digit track number, then the title).
- Front cover copied to the root as `cover.jpg` / `cover.png`: the largest image named
  cover / folder / *front* (booklet pages excluded), else the picture embedded in the tracks.
  The other images go to `Artwork/`.
- The embedded cover is shrunk to 1400×1400 (lossless) or 1000×1000 (lossy) and re-embedded as
  JPEG when it is larger, or the front cover is embedded when there is none. Only the tags
  change: the audio data stays identical. FLAC and MP3 only.
- `info.txt` is dropped and `album.json` is copied next to the folder as
  `<release>.album.json`, so the folder holds exactly the torrent content.
- Other files (`.cue`, `.log`, `.m3u`...) are copied as they are. Forbidden files (`Thumbs.db`,
  `.DS_Store`, `.nfo`, archives, shortcuts...) are not copied.

| Option | Default | Description |
|--------|---------|-------------|
| `-o`, `--output` | `torrents-creation/` | Where the release folder is created |

## find_release.py

Searches MusicBrainz by barcode, catalog number (album.json or tags) and title (and the
alternative titles), then looks up each candidate and compares it with the files: track count and
mean track duration difference (2 s tolerance). Candidates are printed best first, with date,
country, format, label and catalog number, barcode, cover art availability, and the Discogs link
stored on MusicBrainz.

It picks a candidate on its own only when exactly one matches the barcode or catalog number
**and** the tracklist. Otherwise, check the candidates (label, country, cover) and choose with
`--pick N`. Different pressings often share the title and tracklist: for Mario 64, the catalog
number tells the Japanese CD (PCCG-00357) from the US one.

`--save` writes `musicbrainz`, `discogs` (and `barcode` when it was unknown) to
`<release>.album.json` next to the folder; `make_nfo.py` and `make_prez.py` then use them as
defaults. It refuses an `album.json` inside the folder (a raw download folder): run
`prepare_release.py` first.

| Option | Description |
|--------|-------------|
| `--pick N` | Choose candidate N instead of the automatic pick |
| `--save` | Save the chosen links to `<release>.album.json` |

Uses the public MusicBrainz API: no account, 1 request per second, retries when the server is
busy (503). MusicBrainz requires a contact URL in the User-Agent: set `MUSICBRAINZ_CONTACT` in
`.env` (your repo or MusicBrainz profile URL); without it a placeholder URL is used. When
MusicBrainz has no Discogs link, search Discogs by hand (Discogs' own API needs an account
token, so the tool does not query it).

## make_nfo.py / make_prez.py

Write `<release>.nfo` / `<release>.prez.txt` next to the release folder. Never put the NFO inside
it: C411 forbids `.nfo` files in the torrent.

The NFO holds release name, artist, album, year, genre, type, source, reference link, codec,
quality, bit depth, sampling rate, channels, average bit rate and mode (CBR/VBR), tag format,
embedded cover, front cover size, ReplayGain, tracklist with sizes and durations, number of
files, total size, description and credits, plus `ID MusicBrainz` / `ID Discogs`: the labels
C411's music search reads in the NFO.

The prez follows the layout of C411's own music template (validated by the C411 team on the
Mario 64 upload):

| Part | Content |
|------|---------|
| Header | Title, artist • year, original title, codec • quality • source • tracks • duration • size |
| Cover | `--cover-url`, else the Cover Art Archive front of the `--musicbrainz` release |
| `c411-informations` banner | Artist, album, year, genre, type, label, catalog number, barcode, platforms, developer, publisher, composers, reference links (MusicBrainz \| Discogs) |
| `c411-details-techniques` banner | Source with the store page link, format, depth, sampling rate, channels, average bit rate and mode, tracks, duration, spectrograms |
| `pistes` banner | Tracklist `[table]` with durations and a TOTAL row (one line: line breaks in a table render as blank lines) |
| `c411-telechargement` banner | Release name, number of files, total size |

Track titles come from the file tags; for a VA release they are prefixed with the track artist.

| Option | Script | Description |
|--------|--------|-------------|
| `--musicbrainz` | both | Exact MusicBrainz release, URL or MBID (not a release group). Default: saved by `find_release.py` |
| `--discogs` | both | Exact Discogs release, URL or ID (`613185`, `r613185`), never a "master release". Default: saved by `find_release.py` |
| `--source-url` | both | Page the files come from, the store page for WEB. Default: the `album.json` url |
| `--cover-url` | prez | Hosted cover image URL. Default: Cover Art Archive (`front-1200`) of the `--musicbrainz` release, else the placeholder `URL_DE_LA_COVER` |
| `--spectrogram-url` | prez | Hosted spectrogram URL, repeatable. Recommended for hi-res (24 bits, > 48 kHz) |
| `-o`, `--output` | both | Output folder (default: the release folder's parent) |
| `--stdout` | both | Print instead of writing a file |

A MusicBrainz or Discogs link is mandatory for a physical source (CD, vinyl...); for WEB the
store page is the reference and MusicBrainz / Discogs are recommended. Images must be hosted on
a host C411 accepts (imgbox, pixhost, Cover Art Archive...).

## Rule checks

The scripts warn about:

- No front cover at the root, or smaller than 500×500.
- Tracks without an embedded cover, or one over 1400×1400 (lossless) / 1000×1000 (lossy).
- Missing tags: artist, album, title, track number, year, genre, album artist (and disc number
  for multi-disc releases).
- Track file names not starting with the 2-digit track number.
- Forbidden files: `.DS_Store`, `Thumbs.db`, `desktop.ini`, shortcuts, executables, archives, `.nfo`.
- Mixed codecs, bit depths or sample rates; missing or duplicated track numbers.
- Lossy below the minimums (MP3 CBR under 320 kbps, AAC 256, Opus 128, Vorbis 192).
- No MusicBrainz / Discogs link, no source page for WEB, no cover, hi-res without spectrogram
  (prez only).

Not checked, but required by C411: the source rules (a CD-Rip needs its `.log`, `.cue` and back
cover; WEB means a store or streaming service), duplicates, the genre tag matching the upload
form, and the 20-minute minimum for singles.

## Input folder

`album_meta.py` reads three sources:

- **The audio files** (FLAC, MP3, M4A, Ogg, Opus, WAV, AIFF, WavPack), via mutagen: codec,
  bit depth, sample rate, durations, tags.
- **`album.json`** (written by VideoGameMusicDownloader), in the folder or next to it as
  `<folder>.album.json`: album name, alternative titles, year, catalog number, platforms,
  developers, publishers, composers, description, credits, source page; plus `musicbrainz`,
  `discogs` and `barcode` once `find_release.py --save` has run.
- **The other files** in the folder (covers, scans...), listed with their size and dimensions.

## Customizing

The prez look (accent colour, banners) is set by the constants at the top of `make_prez.py`,
the NFO width and label column at the top of `make_nfo.py`.

## Reference

[Audio category](../../docs/c411-wiki/md/cat-audio.md),
[description & NFO](../../docs/c411-wiki/md/description-nfo.md),
[torrent creation](../../docs/c411-wiki/md/creation-torrent.md).

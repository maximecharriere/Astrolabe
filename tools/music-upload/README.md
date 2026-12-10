# music-upload

Generate the files needed to upload a music album on C411:

- `make_nfo.py`: the NFO (English, plain text), in the layout of the C411 wiki's music NFO example.
- `make_prez.py`: the presentation (French, BBCode), with the fields the C411 wiki requires
  for Audio uploads.

Both also compute the release name following the C411 naming rules:
`Artiste.Nom.Annee.Codec[Bitrate.Frequence]-TAG`, e.g.
`Koji.Kondo.Super.Mario.64.Original.Soundtrack.1996.FLAC[16bit.44.1kHz]-COPE`.

Made for video game soundtracks downloaded with VideoGameMusicDownloader, but works with any
album folder.

## Usage

Put the album folder in `torrents-creation/` (gitignored), then:

```powershell
python tools/music-upload/make_nfo.py "torrents-creation/<album folder>"
```

```powershell
python tools/music-upload/make_prez.py "torrents-creation/<album folder>" --cover-url https://imgbox.com/...
```

This writes `<release name>.nfo` and `<release name>.prez.txt` next to the album folder.
Paste the prez into C411's description field and check it with *Aperçu*.

Warnings go to stderr: mixed codec/bit depth/sample rate across tracks, missing or duplicated
track numbers, a folder name that differs from the release name, a missing cover URL.

## Options

Common to both scripts:

| Option | Default | Description |
|--------|---------|-------------|
| `folder` | | Album folder |
| `--tag` | `RELEASE_TAG` from `.env`, else `NOTAG` | Release tag |
| `--source` | `WEB` | Source shown in the NFO / prez |
| `-o`, `--output` | the album folder's parent | Output folder |
| `--stdout` | off | Print instead of writing a file |

`make_prez.py` only:

| Option | Description |
|--------|-------------|
| `--cover-url` | Hosted cover image URL. Without it, `URL_DE_LA_COVER` is left as a placeholder. |
| `--scan-url` | Hosted scan URL, repeatable |
| `--synopsis` | UTF-8 text file replacing the generated French description |

Images must be hosted on a host C411 accepts (imgbox, pixhost, zupimages, casimages...).

## Input folder

`album_meta.py` reads three sources:

- **The audio files** (FLAC, MP3, M4A, Ogg, Opus, WAV, AIFF, WavPack), via mutagen: codec,
  bit depth, sample rate, durations, tags (title, artist, track/disc number, album artist,
  composer, label, catalog number...).
- **`album.json`**, when present (written by VideoGameMusicDownloader): album name, alternative
  titles, year, catalog number, platforms, developers, publishers, composers, description, credits.
- **The other files** in the folder (scans, covers...), listed in the NFO and prez with their size
  and image dimensions.

`album.json` and `info.txt` (at the folder's top level) are downloader sidecars: they are read
but not meant to ship in the torrent, so they are left out of the file lists and sizes.

## Customizing

The prez look (accent colour, title sizes) is set by the constants at the top of `make_prez.py`.
The NFO width and label column are set at the top of `make_nfo.py`.

## Reference

The C411 rules these files follow are in the offline wiki copy:
[naming](../../docs/c411-wiki/md/nommage.md),
[description & NFO](../../docs/c411-wiki/md/description-nfo.md),
[Audio category](../../docs/c411-wiki/md/cat-audio.md).

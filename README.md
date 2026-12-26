# Astrolabe

A pirate's instruments for finding the way: a collection of small command-line tools for
torrenting, mostly around the [C411](https://c411.org) tracker and qBittorrent.

## Tools

| Tool | What it does |
|------|--------------|
| [c411-smallest-torrents](tools/c411-smallest-torrents/) | Find the N smallest torrents of a C411 category and add them to qBittorrent (cheap seeds for ratio and Zen). |
| [c411-active-seeds](tools/c411-active-seeds/) | Export all your C411 active seeds to CSV: size, seeding time, seeders, upload, category and daily Zen. |
| [music-upload](tools/music-upload/) | Prepare a music album for C411: compliant release folder, MusicBrainz / Discogs links, NFO and BBCode presentation. |
| [c411-make-torrent](tools/c411-make-torrent/) | Create a private `.torrent` with the C411 piece size scale. |
| [c411-wiki-html2md](tools/c411-wiki-html2md/) | Convert saved C411 wiki pages to the Markdown copies in `docs/`. |
| [plex-playlist-to-collection](tools/plex-playlist-to-collection/) | Copy the movies of a Plex playlist into a Plex collection. |

Each tool folder has its own README with usage, options and notes.

## Setup

Python 3.10+.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Then fill in `.env`. Every tool reads its settings from this single file at the repo root.
Real environment variables take precedence over it. `.env` holds your C411 session cookie,
qBittorrent password and Plex token: it is gitignored, keep it that way.

The C411 cookie expires: when the C411 tools answer `401 ... Please log in`, copy a fresh
`Cookie` header from a logged-in browser into `C411_COOKIE`.

Run the tools from the repo root, e.g.:

```powershell
python tools/c411-active-seeds/c411_active_seeds.py
```

## Layout

```
Astrolabe/
├── tools/                    one folder per tool, each with a README
│   ├── c411-smallest-torrents/
│   ├── c411-active-seeds/
│   ├── music-upload/
│   ├── c411-make-torrent/
│   ├── c411-wiki-html2md/
│   └── plex-playlist-to-collection/
├── common/                   code shared by the tools (.env loading, C411 API, formatting)
├── docs/
│   └── c411-wiki/            offline copy of the C411 uploader guide (HTML + Markdown)
├── output/                   files the tools generate (gitignored)
├── torrents-creation/        releases being prepared: folders, .nfo, .prez.txt, .torrent (gitignored)
├── .env.example              template of all settings
└── requirements.txt
```

## Docs

[docs/c411-wiki](docs/c411-wiki/md/README.md) is a snapshot of the C411 *Guide de l'Uploader*
(naming, NFO, presentation and per-category rules), kept as the reference for the upload tools.

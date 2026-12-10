# c411-smallest-torrents

Find the N smallest torrents of a C411 category and add them to qBittorrent.

Small torrents are cheap to seed: hundreds of ebooks take a few hundred MB of disk.
See [c411-active-seeds](../c411-active-seeds/) to check what they earn you.

## Usage

```powershell
# Dry run: list the 100 smallest movies and their total size
python tools/c411-smallest-torrents/c411_smallest_torrents.py -c movies -n 100

# Actually add them to qBittorrent
python tools/c411-smallest-torrents/c411_smallest_torrents.py -c movies -n 100 --go
```

It is a **dry run by default**: it prints the list and the total download size, and only
contacts qBittorrent with `--go`.

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `-c`, `--category` | `books` | C411 category, by id or name (see below) |
| `-n`, `--count` | `10` | Number of torrents |
| `--min-size` | `1` | Ignore torrents smaller than this many bytes |
| `--page-size` | `50` | Torrents per listing request (C411 caps it at 50) |
| `--delay` | `1.0` | Seconds between requests to C411 |
| `--paused` | off | Add the torrents paused |
| `--go` | off | Add to qBittorrent (otherwise dry run) |

Categories, with the qBittorrent category each torrent is added to:

| Id | Name |
|----|------|
| 1 | movies |
| 2 | books |
| 3 | music |
| 4 | software |
| 5 | games |
| 6 | emulation |
| 7 | gps |
| 9 | nulled |
| 10 | 3d |

The qBittorrent category decides the save path (Automatic Torrent Management), so create
these categories in qBittorrent with the paths you want. `QBIT_CATEGORY` / `QBIT_SAVEPATH`
override this for every torrent.

## Config

From the `.env` at the repo root (see [.env.example](../../.env.example)):
`C411_COOKIE`, `C411_USER_AGENT`, `QBIT_URL`, `QBIT_USER`, `QBIT_PASS`, and optionally
`QBIT_CATEGORY`, `QBIT_SAVEPATH`, `C411_DOWNLOAD_URL`.

Downloading `.torrent` files needs the logged-in browser cookie: the API key alone gets a 401.

## How it works

1. Lists the category with `/api/torrents` sorted by size, server-side, page by page.
2. With `--go`, asks qBittorrent once for the info hashes it already has.
3. For each new torrent, downloads the `.torrent` from `/api/torrents/{hash}/download` and
   adds it to qBittorrent.

Torrents already in qBittorrent are skipped by info hash **without downloading** anything,
so re-running with a larger `-n` only fetches the new ones. The listing itself is still paged
through each time (about 1 s per 50 torrents with the default delay).

Works with qBittorrent 4.x and 5.x.

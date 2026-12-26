# c411-make-torrent

Create the `.torrent` of a release folder (or single file) following the C411 torrent creation
guide ([docs/c411-wiki/md/creation-torrent.md](../../docs/c411-wiki/md/creation-torrent.md)).

## Usage

```powershell
python tools/c411-make-torrent/make_torrent.py "torrents-creation/<release>"
```

Writes `<release>.torrent` next to the folder and prints its info hash.

## What it sets

- **Private** torrent (the "Tracker privé" option of the guide).
- **Piece size** from the C411 scale, never "auto":

  | Content size | Piece size |
  |--------------|------------|
  | < 1 GiB | 1 MiB |
  | < 2 GiB | 2 MiB |
  | < 3 GiB | 4 MiB |
  | < 8 GiB | 8 MiB |
  | ≥ 8 GiB | 16 MiB |

- **Announce URL**: `--announce`, else `C411_ANNOUNCE_URL` from the `.env`, else none. The URL
  holds your passkey: keep it in `.env`, never share it.
- Junk files (`Thumbs.db`, `.DS_Store`, `desktop.ini`) are left out.

Without an announce URL, upload this `.torrent` on C411, then download the one C411 gives back
(it holds your passkey) and add that one to qBittorrent, with the folder's parent as save path.

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--announce` | `C411_ANNOUNCE_URL`, else none | Private announce URL |
| `--piece-size` | from the scale | Piece size in MiB, e.g. 2 for many small files |
| `-o`, `--output` | `<name>.torrent` next to the path | Output file |

# c411-active-seeds

Export all your C411 active seeds to a CSV file, with the Zen each one earns per day.

## Usage

```powershell
python tools/c411-active-seeds/c411_active_seeds.py
python tools/c411-active-seeds/c411_active_seeds.py -o seeds.csv --delay 0.2
```

Writes `output/active_seeds.csv` by default and prints a summary:

```
Wrote 1590 seeds to ...\output\active_seeds.csv (68.58 Zen/day, 92 without a value)
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `-o`, `--output` | `output/active_seeds.csv` | CSV file to write |
| `--page-size` | `50` | Seeds per request (C411 caps it at 50) |
| `--delay` | `1.0` | Seconds between requests to C411 |

## Columns

| Column | Example | Description |
|--------|---------|-------------|
| `name` | `L.Americain...-NOTAG` | Release name |
| `size` | `228836` | Size in bytes |
| `sizeHuman` | `223.47 KiB` | Size, human readable |
| `seedingTime` | `111279` | Total seeding time in seconds |
| `seedingTimeHuman` | `1d 06h 54m` | Seeding time in days, hours, minutes |
| `seeders` | `195` | Seeders on the torrent |
| `uploaded` | `147456` | What you uploaded, in bytes |
| `uploadedHuman` | `144.00 KiB` | Uploaded, human readable |
| `category` | `ebook` | C411 category slug |
| `zenPerDay` | `0.0118` | Zen per day earned by this torrent |

The raw columns stay numeric so they sort and sum in Excel; the `*Human` ones are text.

## Config

`C411_COOKIE` and `C411_USER_AGENT` from the `.env` at the repo root
(see [.env.example](../../.env.example)).

## About the Zen value

`zenPerDay` is the torrent's share of your **last daily Zen payout**, as computed by C411.
It comes from `/api/profile/releases-vtr` (`zenByTorrent`, keyed by torrent id), the same
call the profile page uses.

- **Empty**: C411 has no value for the torrent yet (e.g. added after the last payout).
- **`0`**: nothing was counted for it at the last payout (shared too briefly that day, or
  the whole day stayed under 0.5 Zen).

The exact value is computed server-side from time shared that day, seeding duration (up to
6 months), number of seeders and the torrent's size, so it cannot be reproduced locally.

For torrents without a value, the website shows an **estimate** (`≈`), which this tool
deliberately does not compute. For reference, the site's formula is:

```
zen/day ≈ vbrMap["<category slug>|<class foundation>"] / 100
          × size_coef × (1 + ponderationBonusBp / 10000) / 7

size_coef = floor((250e6 + size) × 1e4 / 4.25e9) / 1e4                       if size ≤ 4e9
          = floor((250e6 + 4e9 × (size / 4e9)^(1/8)) × 1e4 / 4.25e9) / 1e4   otherwise
```

`vbrMap` comes from `/api/tokens/vbr-map`. A 4 GB torrent has a size coefficient of 1;
small files much less. The estimate often differs a lot from the exact value.

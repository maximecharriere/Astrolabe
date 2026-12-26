# plex-playlist-to-collection

Copy the movies of a Plex playlist into a Plex collection.

## Usage

```powershell
# Dry run: list the movies that would be added
python tools/plex-playlist-to-collection/playlist_to_collection.py "The Best" "MoviesToKeep"

# Actually create or complete the collection
python tools/plex-playlist-to-collection/playlist_to_collection.py "The Best" "MoviesToKeep" --go
```

It is a **dry run by default**: it only reads from Plex without `--go`.

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `playlist` | required | Title of the source playlist (case-insensitive) |
| `collection` | required | Title of the target collection (case-insensitive) |
| `--go` | off | Change the collection (otherwise dry run) |

## Config

From the `.env` at the repo root (see [.env.example](../../.env.example)):

- `PLEX_URL`: address of the server, e.g. `https://plex.example.com`.
- `PLEX_TOKEN`: token of the **server owner's** account, which must also be the account that
  owns the playlist (playlists are private to each account). To find it, open a movie in Plex
  Web, then `...` > *Get Info* > *View XML*: it is the `X-Plex-Token` value at the end of the
  address of the page that opens. See
  [Plex's help page](https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/).
  It gives full access to the server: treat it like a password.

## Behavior

- The collection does not need to exist: Plex creates it with the first movies.
- Movies already in the collection are skipped, so the tool can be re-run after adding movies
  to the playlist.
- It only adds. A movie removed from the playlist stays in the collection, and the playlist
  itself is never changed.
- Episodes and other non-movie items are skipped with a warning.
- A collection belongs to one library. If the playlist spans several movie libraries, each
  one gets its own collection with that name.
- An existing *smart* collection with that name is refused, because Plex fills those from a
  filter.
- After writing, the collection is read back; the exit code is 1 if a movie is missing.

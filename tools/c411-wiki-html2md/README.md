# c411-wiki-html2md

Convert the saved C411 wiki pages of [docs/c411-wiki/html](../../docs/c411-wiki/html) to the
Markdown copies in [docs/c411-wiki/md](../../docs/c411-wiki/md).

## Usage

Save the page from your browser into `docs/c411-wiki/html/<page>.html` (the page name is the
end of its URL, e.g. `https://c411.org/wiki/cat-audio` → `cat-audio.html`), then:

```powershell
python tools/c411-wiki-html2md/html2md.py cat-audio description-nfo
```

`--all` converts every saved page. Careful: `upload-rules.md` and `creation-torrent.md` were
touched up by hand after conversion, and `--all` overwrites that.

Then update the dates in [docs/c411-wiki/md/README.md](../../docs/c411-wiki/md/README.md) and
review the change with `git diff`.

Needs [pandoc](https://pandoc.org/installing.html) on the PATH.

## What it does

Runs `pandoc -t gfm-raw_html --wrap=none`, plus fixes for the wiki's markup:

- A header row placed inside `<tbody>` becomes the real table header.
- Line breaks inside table cells are kept as `<br>` (pandoc would otherwise drop the whole
  table and write `[TABLE]`).
- A trailing line break inside a heading is dropped.
- Hard line breaks are written as two trailing spaces, and literal `\n` in code blocks
  (MediaInfo samples) as real newlines.
- Links to wiki pages that are saved point to the local `.md`; other links to the site become
  absolute `https://c411.org/...` URLs. Empty icon links are dropped.

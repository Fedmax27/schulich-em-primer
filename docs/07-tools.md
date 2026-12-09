# 7. The build scripts

`tools/` holds plain Python 3 scripts that use only the standard library. They write the Word files in `drafts/` directly as WordprocessingML (the XML inside a .docx). A shell script also makes PDF previews with LibreOffice.

## Rebuilding

```bash
sh tools/build_all.sh
```

This does three things:
- builds every docx in `drafts/`, set in Roboto Slab and Open Sans for Google Docs
- builds throwaway copies set in Noto Serif and Noto Sans
- converts those copies to the `(preview).pdf` files with headless LibreOffice

Noto ships with LibreOffice, and Noto Sans has the same letter widths as Open Sans, so the previews look the same on any computer.

After rebuilding:
- If you changed `build_plan.py`, run `python3 tools/export_index.py` to refresh [03-index.md](03-index.md).
- A rebuild rewrites every docx even when nothing changed, because the zip timestamps differ. If the content didn't change, discard those files with `git checkout -- drafts/`.

## How the scripts build on each other

Each version imports the one before it and replaces only what changed.

| Script | What it adds | What it builds when run |
|---|---|---|
| `build_v8.py` | The base: the palette, `run()`, `P()`, and the `Doc` class (markup parser `runs()`, `lines()`, tables `tbl()`/`tc()`/`tr()`, `note()`, `save()` with styles, numbering and footer). Also the MDCalc link constants (`HEART`, `PERC`, `WELLS`, `ADDRS`) | v8 template, sample and contents draft |
| `build_v9.py` | `set_fonts()`, which rebuilds the style sheet for a font pair; `tbl()` with vertical rules and spacing; `tcb()` cells with borders; `header_tab()`, `bottom_line()`, `steps()`, `workup()` | v9 |
| `build_v11.py` | `bottom()`, `diff()`, `assessment()`, `dispo()`, `sites()`, and the spacing tweak in `set_fonts()`. v10 was copied into this file, so there's no `build_v10.py` | v11 |
| `build_v12.py` | The `^^muted^^` markup, a `differential()` built from system rows, `management()` | v12 |
| `build_v13.py` | `opener()`, `hx_exam()`, `differential()`, `tests()`, `management()`, `disposition()`, plus `chest_pain()` and `blank()` | **the current template and the 2.1 sample** |
| `build_plan.py` | The index data (`FRONT`, `SYSTEMS`, `BACK`, `WEST`, `COVER`, `CHECK_LEFT`/`CHECK_RIGHT`, `CHANGES`) and page text (`BOTTOM`, `GOT`, `KEPT`, `MORE`, `ORDER`, `SOURCES` and so on). Its layout methods are `contents()`, `checklist()`, `matrix()`, `rules()` and `changes()`, and it runs a `check()` before building | **the index** |
| `export_index.py` | Writes `docs/03-index.md` from `build_plan.py`'s data | |

Each builder takes two output folders: `python3 tools/build_v13.py OUT_DIR PREVIEW_DIR`. The first folder gets Roboto Slab and Open Sans; the second gets Noto.

## Markup inside text strings

| Write | You get |
|---|---|
| `**text**` | Bold. Use it only for the key fact |
| `%%text%%` | Text in the label colour: purple, or berry in the differential and exam |
| `^^text^^` | Muted grey, used for the clues in the differential |
| `[[text]]` | A grey italic placeholder in brackets: `[[timing]]` becomes [timing] |
| `{{label\|url}}` | A hyperlink |
| `~text~` | Subscript: `SpO~2~` gives SpO₂ |

Markup can be nested, as in `**%%ACS%%** ^^(exertional pressure, sweating)^^`. In `build_v13.py`, `LOCAL` is shorthand for `%%At our sites%%`.

## Palette (from `build_v8.py`)

| Name | Hex | Used for |
|---|---|---|
| `INK` | `#2B2633` | body text |
| `MUTED` | `#8C8597` | notes, placeholders, clues |
| `PLUM` | `#4B2E83` | titles and headings |
| `PURPLE` | `#6B54A6` | labels and links |
| `LILAC` | `#A99BD3` | step numerals |
| `LAV` | `#F1EDF8` | box fill |
| `LAV_MID` | `#D9CFF0` | moderate tile, shaded cells |
| `LINE` | `#DCD3EE` | dividers and outlines |
| `BERRY` | `#9B2D55` | emergent causes, management header |
| `BERRY_TINT` / `BERRY_LINE` | `#F7E8EE` / `#EDD0DB` | management rows and their lines |
| `GREY_ROW` | `#F5F3F8` | group labels |

- **Page:** US Letter with 0.65-inch side margins, so the content is 10,368 twips (7.2 in) wide.
- **Text sizes:** body text is 8.5 pt (`sz 17`). Setting the environment variable `BODY18` makes it 9 pt, which overflows the chest pain page.

## The index's self-check

`build_plan.py` runs `check()` first and stops if any of these is wrong:
- there are exactly 30 presentations
- the coverage table matches the pages
- Western's set is 17 pages, all inside the book
- every section number on page 2 exists
- the checklist holds exactly 72 items (17 + 5 + 8 + 5 + 5 + 2 + 20 + 10)

## Adding a page in code

Make a new script, for example `tools/build_pages.py`:

```python
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V    # noqa: E402
import build_v11 as E   # noqa: E402
import build_v13 as D   # noqa: E402


def headache():
    d = D.Doc("3.1 Headache", "Schulich EM Clerkship Primer  ·  3.1 Headache  ·  draft, not reviewed  ·  More: [2–3 sources]")
    d.header_tab("3.1", "Neurology", "Headache",
                 "[[CTAS level]]   ·   Written by [[name]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month YYYY]]")
    d.opener("[[bottom line]]", "[[first test]]   ·   [[monitoring]]   ·   call staff: **[[findings]]**")
    d.hx_exam(["**[[the splitting question]]**", "..."], ["**[[the key finding]]**", "...", "%%Watch out%%  [[exam trap]]"])
    d.differential("^^by [[system]];^^ **%%emergent causes in red%%** ^^with the clue that points to them^^",
                   [("[[Group]]", "**%%[[Emergent diagnosis]]%%** ^^([[clue]])^^   ·   [[diagnosis]]")])
    d.tests(["**[[first test]]**, [[when to repeat]]"], ["[[imaging]]", "%%Rules%%   {{Ottawa SAH Rule|https://...}}"])
    d.management([("[[Emergent diagnosis]]", "[[first steps]]")],
                 ["%%Watch out%%   [[trap]]", f"{D.LOCAL}   [[pathway]]"])
    d.disposition([("[[Low]]", "[[what to do]]"), ("[[Medium]]", "[[what to do]]"), ("[[High]]", "[[what to do]]")],
                  ["%%Always admit or consult%%   [[diagnoses]]"], by="by [[score or rule]]")
    return d


def build(out, head, body):
    E.set_fonts(head, body)   # rebuilds the style sheet for this font pair
    V.STYLES = V.STYLES.replace('<w:sz w:val="52"/><w:szCs w:val="52"/>', '<w:sz w:val="46"/><w:szCs w:val="46"/>')  # 23 pt title
    os.makedirs(out, exist_ok=True)
    headache().save(os.path.join(out, "Schulich EM Primer - 3.1 Headache.docx"))


if __name__ == "__main__":
    build(sys.argv[1], "Roboto Slab", "Open Sans")
    build(sys.argv[2], "Noto Serif", "Noto Sans")
```

Then:
1. Add a line for it to `build_all.sh`, next to the `build_v13.py` line.
2. Rebuild.
3. Check the preview is exactly one page:

   ```bash
   python3 -c "import pymupdf; print(pymupdf.open('drafts/Schulich EM Primer - 3.1 Headache (preview).pdf').page_count)"
   ```

## Things to watch

- Stick to characters that Noto has. Arrows and some other symbols switch to a different font in the previews.
- Commit each docx together with its preview PDF.
- `build_all.sh` uses a throwaway LibreOffice profile, so it works even while LibreOffice is open.
- The v13 template's footer still says "page template v8", a leftover.

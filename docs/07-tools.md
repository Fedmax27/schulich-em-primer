# 7. The build scripts

`tools/` holds plain Python 3 scripts that use only the standard library. They write the Word files in `drafts/` directly as WordprocessingML (the XML inside a .docx). A shell script also makes PDF previews with LibreOffice.

## Rebuilding

```bash
sh tools/build_all.sh
```

This does three things:
- builds every docx in `drafts/` for Google Docs: the template and sample in Open Sans, the index in Roboto Slab and Open Sans
- builds throwaway copies set in Noto Sans (and Noto Serif for the index)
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
| `build_v13.py` | `opener()`, `hx_exam()`, `differential()`, `tests()`, `management()`, `disposition()`, plus `chest_pain()` and `blank()` | v13 (no longer run by `build_all.sh`) |
| `build_v14.py` | The calmer v14 look: `set_font()` (one font for everything), its own `runs()` (adds `@@purple@@` for local labels, drops bold and grey markup), `header()`, `bottom_line()`, `box()`, `pair()`, `differential()`, `tests()`, `management()`, `disposition()`, plus `chest_pain()` and `blank()`. Imports only `build_v8` and `build_v9` | **the current template and the 2.1 sample** |
| `build_plan.py` | The index data (`FRONT`, `SYSTEMS`, `BACK`, `WEST`, `COVER`, `CHECK_LEFT`/`CHECK_RIGHT`, `CHANGES`) and page text (`BOTTOM`, `GOT`, `KEPT`, `MORE`, `ORDER`, `SOURCES` and so on). Its layout methods are `contents()`, `checklist()`, `matrix()`, `rules()` and `changes()`, and it runs a `check()` before building | **the index** |
| `export_index.py` | Writes `docs/03-index.md` from `build_plan.py`'s data | |

Each builder takes two output folders: `python3 tools/build_v14.py OUT_DIR PREVIEW_DIR`. The first folder gets the Google Docs fonts (Open Sans for v14); the second gets Noto.

## Markup inside text strings

These are the v14 rules (`runs()` in `build_v14.py`). v14 has no bold or grey markup in body text: headings are bold on their own.

| Write | You get |
|---|---|
| `%%text%%` | Berry text, for can't-miss causes and labels like `%%Watch out:%%` and `%%Always admit:%%` |
| `@@text@@` | Purple text, for `@@At our sites:@@` |
| `[[text]]` | A placeholder in brackets: `[[timing]]` becomes [timing]. Grey in body text; inside a label, heading or dark tile it takes that colour |
| `{{label\|url}}` | A hyperlink |
| `~text~` | Subscript: `SpO~2~` gives SpO₂ |

Markup can be nested, as in `%%[[Emergent cause]]:%% [[its clue]]`. The v8–v13 builders also had `**bold**` and `^^muted^^`.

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
- **Text sizes (v14):** body text is 8.5 pt (`BODY = 17`), step headings 10 pt, the title 20 pt. 9 pt body text pushed the chest pain page onto a second page.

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
import build_v14 as D   # noqa: E402

LEGEND = "      %%Can't-miss causes in red%%, other causes on the right"


def headache():
    d = D.Doc("3.1 Headache", "Schulich EM Clerkship Primer    3.1 Headache, draft, not reviewed    More reading on [2 or 3 sources]")
    d.header("3.1", "Headache", "Neurology, [[CTAS level]]",
             "Written by [[name]], reviewed by [[faculty reviewer]], updated [[month YYYY]]")
    d.bottom_line("[[The dangers to rule out first, and the rule that decides who goes home]]")
    d.box("1   First 10 minutes", ["[[first test]]", "[[monitoring]]", "Get your staff now for [[findings]]"], fill=D.LAV_MID)
    d.pair(("2   History", ["[[the splitting question]]", "..."]),
           ("3   Exam", ["[[the key finding]]", "...", "%%Watch out:%% [[exam trap]]"]))
    d.differential("4   Differential by [[system]]", LEGEND,
                   [("[[Group]]", ["%%[[Emergent cause]]:%% [[clue]]"], "[[Other causes]]")])
    d.tests("5   Tests", ["[[first test, and when to repeat it]]"],
            ["CT head if [[...]], guided by {{Ottawa SAH Rule|https://...}}", "@@At our sites:@@ [[local protocol]]"])
    d.management("6   Management of the can't-miss causes", [("[[Emergent cause]]", "[[first steps]]")],
                 ["%%Watch out:%% [[trap]]", "@@At our sites:@@ [[pathway]]"])
    d.disposition("7   Disposition by [[score or rule]]",
                  [("[[Low risk]]", "[[what to do]]"), ("[[Moderate risk]]", "[[what to do]]"), ("[[High risk]]", "[[what to do]]")],
                  ["%%Always admit:%% [[diagnoses]]"])
    return d


def build(out, font):
    D.set_font(font)   # one font for the whole page
    os.makedirs(out, exist_ok=True)
    headache().save(os.path.join(out, "Schulich EM Primer - 3.1 Headache.docx"))


if __name__ == "__main__":
    build(sys.argv[1], "Open Sans")
    build(sys.argv[2], "Noto Sans")
```

Then:
1. Add a line for it to `build_all.sh`, next to the `build_v14.py` line.
2. Rebuild.
3. Check the preview is exactly one page:

   ```bash
   python3 -c "import pymupdf; print(pymupdf.open('drafts/Schulich EM Primer - 3.1 Headache (preview).pdf').page_count)"
   ```

## Things to watch

- Stick to characters that Noto has. Arrows and some other symbols switch to a different font in the previews.
- Commit each docx together with its preview PDF.
- `build_all.sh` uses a throwaway LibreOffice profile, so it works even while LibreOffice is open.

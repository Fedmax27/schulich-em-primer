# Schulich EM Clerkship Primer: briefing for Claude (or anyone new)

This repo holds a student-led emergency medicine (EM) primer for third-year clerks at the Schulich School of Medicine & Dentistry, Western University, London, Ontario. Read this file first, then `docs/` in order. Everything here is a draft, and no faculty member has reviewed any of it.

## The project in five lines

- **What:** one Letter-size page for each of 30 common ED presentations, plus sections on working in the ED, procedures, reading tests and decision rules. The plan is to publish it later as a website and a PDF.
- **Who:** two clerks. Max is the digital lead and owns this repo; Noor is the content lead. A faculty reviewer hasn't been found yet.
- **Models:** the proposal names the Saskatchewan EM Primer as its model. For how dense a page should be, Max's benchmark is the Ottawa Handbook, with one rule: "DON'T COPY IT, the goal is to make it better."
- **Must cover:** three documents arrived on 9 Dec 2026: Western's EM clerkship objectives, a checklist of 20 decision rules, and a list of 10 clerk-advice topics. The index maps every item in them to a section of the primer.
- **Status on 9 Dec 2026:** planning and design are done: a draft proposal, a resource library, page template v13 (v14 since 13 Dec), a sample chest pain page, and index v2 with 30 presentations. No real pages are written yet.

## Read in this order

| # | File | What it tells you |
|---|---|---|
| 1 | [docs/01-project.md](docs/01-project.md) | Why the primer exists, the team, the audience, the format plan, what has happened so far |
| 2 | [docs/02-status-and-next-steps.md](docs/02-status-and-next-steps.md) | What exists, what to do next, open questions |
| 3 | [docs/03-index.md](docs/03-index.md) | The book itself: 11 sections, 30 presentations, where every requirement is covered, source coverage (generated) |
| 4 | [docs/04-curriculum-requirements.md](docs/04-curriculum-requirements.md) | The three requirement documents, summarized item by item |
| 5 | [docs/05-writing-a-page.md](docs/05-writing-a-page.md) | How to write a presentation page |
| 6 | [docs/06-design-history.md](docs/06-design-history.md) | How the look was chosen, with Max's feedback on each version |
| 7 | [docs/07-tools.md](docs/07-tools.md) | The Python scripts that generate the Word files |

Also: [resources/README.md](resources/README.md) lists every source, says where to get it and what we may reuse. [history/README.md](history/README.md) covers the earlier versions. [RESOURCES.md](RESOURCES.md) lists the online resources, with links.

## Repo map

```
CLAUDE.md       this briefing
README.md       front page
RESOURCES.md    online resources: links and reuse terms
docs/           handoff notes, read in order
drafts/         current Word files plus PDF previews: page template, 2.1 chest pain sample, index
tools/          Python builders for drafts/, plus export_index.py, which writes docs/03-index.md
resources/      the 7 openly licensed source PDFs (the other sources are linked, see resources/README.md)
history/        earlier template and index versions
```

## Rules that always apply

1. **This repo is public.** Never commit Schulich or Western internal documents or "cite only" (copyrighted) PDFs. That covers the three requirement documents, the proposal, the clerkship handout, the Saskatchewan EM Primer, and 32 cite-only PDFs from the library. Max keeps them in the team's folder; ask him if you need one. In this repo, summarize internal documents in our own words, as `docs/04` does.
2. **Write our own words.** Learn from other primers but don't copy them.
   - Cite-only sources: no copied text, tables or figures.
   - CC BY-NC-SA sources may be adapted with credit, and then the primer must carry the same licence.
   - CC BY-NC-ND sources may be shared unchanged, never adapted.
   - Never add a copy of Rosen's textbook. It's paid, so use library access.
3. **Don't invent local details.** Hospital-specific facts (troponin timing, the STEMI pathway, who to call, how to book a clinic) stay as `At our sites [placeholder]` until someone confirms them.
4. **Clinical content is unreviewed.** Every page says "not reviewed" until a faculty reviewer signs it off. Check facts against current Canadian guidelines. If you're unsure, flag it rather than guess.
5. **No Schulich or Western logos or branding** on primer pages. The proposal says branding would need approval from Schulich Communications.
6. **Keep the look:**
   - soft, boxed and minimal
   - one colour family (plum to lavender), with berry used only for emergent causes and their warnings
   - one font, Open Sans, with bold only for headings (v14; Max found v13's Roboto Slab and scattered bold "very stylish but extreme")
   - plain punctuation and one fact per line, with a colour-coded box for each step
   - one Letter page per presentation
   - no web-style flourishes (pills, uppercase spaced-out labels, numbered circles, dark mode) and no letterhead-style solid bars

   See [docs/06-design-history.md](docs/06-design-history.md).
7. **Ask Max before** you publish or share anything, make big structural changes, or add pages beyond the 30.

## How work flows

- **Drafting:** pages are written in Google Docs. Upload a `.docx` from `drafts/` to Drive and open it with Docs. Edits made in Docs don't flow back into the scripts.
- **Building:** the scripts in `tools/` build the template, the sample page and the index. Rebuild everything with `sh tools/build_all.sh` (needs Python 3 and LibreOffice). After changing `tools/build_plan.py`, also run `python3 tools/export_index.py`.
- **Logging:** when something changes, update [docs/02-status-and-next-steps.md](docs/02-status-and-next-steps.md) so whoever comes next can pick up where you left off.
- **Committing:** commit to `main`. The repo's local git config uses Max's GitHub noreply address.
- **Max's style:** plain words, short sentences, tables and graphics rather than walls of text.

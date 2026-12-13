# 2. Status and next steps

Last updated 13 December 2026. This file is the handoff log: update it whenever something changes.

## What exists

| Piece | State | Where |
|---|---|---|
| Proposal | Draft. Names, dates, sponsor and budget are still placeholders | Not in this repo (co-written, carries university logos); summarized in [01-project.md](01-project.md) |
| Resource library | 40 PDFs (3 Dec), plus the 3 requirement documents and the Saskatchewan primer (9 Dec) | The 7 openly licensed PDFs are in `resources/`; everything else is listed in [resources/README.md](../resources/README.md) |
| Page template | v14, the calmer look Max asked for on 13 Dec (one font, plain lines, a coloured box per step) | `drafts/Schulich EM Primer - Page Template.docx` |
| 2.1 Chest pain | A sample written to test the layout; clinical content not reviewed. Rebuilt 13 Dec in the v14 look (`tools/build_v14.py`), with some detail cut so it reads easily | `drafts/Schulich EM Primer - 2.1 Chest Pain (example).docx` |
| Index | v2: 11 sections and 30 presentations, with every requirement mapped | `drafts/Schulich EM Primer - Index and Cardinal Presentations.docx` and [03-index.md](03-index.md) |
| Presentation pages | None of the 30 written yet, apart from the 2.1 sample | |
| Sections 1, 9, 10, 11 | Topics chosen, nothing written | [03-index.md](03-index.md) |
| Website and PDF pipeline | Not started (Quarto suggested) | |
| Faculty reviewer | Not chosen | |
| Licence | Not chosen, so all rights reserved for now | |

## Next steps

The index suggests this writing order:
1. **Wave 1, 17 pages:** Western's complaints (marked ● in the index), commonest first: chest pain (turn the sample into a real page), abdominal pain, fever, headache and shortness of breath.
2. **Alongside wave 1:** 1.2 Sick or not sick, 1.6 Presenting to your staff, 1.8 End-of-shift handover and 1.9 Writing a good ED note, plus the first five rules in 11.1: Canadian CT Head Rule, Wells criteria for PE, PERC rule, Canadian C-Spine Rule and HEART score.
3. **Wave 2, 13 pages:** the rest, system by system. Then sections 9 and 10, and the other 15 rules in the checklist's order.

A suggested routine for each page (not formally agreed yet):
1. Copy the template in Google Docs.
2. Draft it in our own words from the sources ([05-writing-a-page.md](05-writing-a-page.md)).
3. Check that it covers everything the index maps to that page.
4. Noor reviews it, then the faculty reviewer.
5. Replace "not reviewed" with the reviewer's name.

## Open questions

| # | Question | Who decides | Notes |
|---|---|---|---|
| 1 | Who will be faculty reviewer and sponsor? | Max and Noor | The EM London undergraduate page lists the EM undergraduate director |
| 2 | Which sites go in 1.1, and what local details fill each "At our sites" placeholder? | The team, with faculty | Troponin timing, POCUS, the STEMI pathway, booking the chest pain clinic, interpreter devices at Vic Emerg; community EM in Sarnia |
| 3 | What licence should the primer have? | Max and Noor | CC BY-NC-SA 4.0 fits, because the plan adapts NC-SA sources (CanadiEM, LITFL, the USask imaging textbook) |
| 4 | Which website platform, hosting and domain? | Max | Quarto was suggested; the proposal has budget lines for hosting and a domain |
| 5 | Should there be more than 30 pages? | Max and Noor | If so, split 5.3 into arm/hand and leg/foot first, then 7.2 into poisoning and withdrawal. The first brand-new page would be heat and cold injury |
| 6 | Should the Saskatchewan primer become a 10th source? | Max | Max's copy turned up on 9 Dec. The index still uses the USask syllabus in its place |
| 7 | When will the proposal be finished? | Max and Noor | Its header has Western and Schulich logos, plus a Western Science department letterhead that looks left over from another document |

## What isn't in this repo, and why

This repo is public, so it only holds our own work and openly licensed files.

| Kept out | Why | Where it is |
|---|---|---|
| The three requirement documents | Internal to Western | Team folder; summarized in [04-curriculum-requirements.md](04-curriculum-requirements.md) |
| The proposal | Co-written draft with university logos | Team folder; summarized in [01-project.md](01-project.md) |
| Clerkship handout (2029 class) | Internal to Schulich | Team folder |
| Saskatchewan EM Primer | Not public (University of Saskatchewan) | Max's files |
| 32 cite-only PDFs (Ottawa, UofT, MUN, CDEM, the USask syllabus, CJEM 2013, Davenport, CTAS ×2, Choosing Wisely, 22 TREKK bottom lines) | Copyrighted | Linked from [resources/README.md](../resources/README.md); copies in the team folder |
| Rosen's Emergency Medicine, 10th ed. | Paid textbook | Library access (ClinicalKey) |

## Small known issues

- The index's source note says the Saskatchewan primer "is not public". That's still true, but we now have a copy.
- `build_v10.py` and the v1–v7 builders weren't kept; `build_v11.py` began as a copy of v10. Their output is in `history/`.

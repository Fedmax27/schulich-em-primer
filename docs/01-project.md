# 1. The project

## In one paragraph

The Schulich EM Clerkship Primer is a practical guide written for Schulich clerks on their emergency medicine rotation. Each common presentation gets one page that reads top to bottom in the order you see the patient. Short sections explain how our EDs work: presenting a case, calling a consult, handover, writing notes, PowerChart and interpreters. The plan is a searchable website plus a downloadable PDF, mapped to Western's EM clerkship objectives and reviewed by a faculty member before release.

## Why

Max and Noor's proposal (1 Dec 2026, still a draft) makes this case:
- Before each block, clerks get a list of resources. None is specific to Schulich, and none covers the practical side of working in our emergency departments: site workflows, consults, what's expected in notes.
- Other schools fill this gap with a rotation primer. The **Saskatchewan EM Primer** is the model. Max has a copy, revised May 2026; it isn't public, so it isn't in this repo.

The proposal's three objectives:
1. Help clerks prepare before their first shift.
2. Give them a quick reference for common presentations during shifts.
3. Orient them to Schulich EM sites, workflows and expectations.

## Who's involved

| Role | Who | Responsibilities (from the proposal) |
|---|---|---|
| Project lead, content | Noor | Content scope, section template, recruiting contributors |
| Project lead, digital | Max | Website and PDF design and development; owns this repo |
| Faculty reviewer | not chosen yet | Reviews clinical accuracy and gives final approval |
| Contributors | not recruited yet | Draft individual sections |

Max and Noor collaborate in Google Docs. For building the website, the proposal points to Max's experience with the POM2 study website he made.

## The audience

The audience is third-year Schulich clerks. Some facts shape the content:
- **Rotation length.** EM is 2 weeks inside the 4-week Acute Care rotation; the other 2 weeks are anaesthesia.
- **Paediatrics.** Clerks also do 2 weeks of paediatric emergency inside Paediatrics, so the primer has a paediatrics section.
- **Sites.** The 2029 class's clerkship handout says community EM happens only in Sarnia. The clerk-advice list mentions Victoria Hospital's ED ("Vic Emerg"), and London's other adult ED is at University Hospital. Which sites section 1.1 covers is still to be confirmed.
- **Seminars.** Western's Division of Emergency Medicine teaches clerkship seminars on radiology, toxicology and drugs of abuse ([EM London: Undergraduate](https://emlondon.ca/undergraduate/)). That page also names the EM undergraduate director, a likely faculty sponsor.

## The format plan

- **Now:** the Python scripts in `tools/` generate the drafts as Word files, which are uploaded to Google Docs for writing and comments.
- **Later:** one source that builds both the website and the PDF. On 3 Dec, Quarto was suggested for this. It isn't installed, and nothing is decided.
- **Look:** settled after 13 versions. See [06-design-history.md](06-design-history.md).

## What the proposal commits to

The proposal is still a template. Names, dates, the faculty sponsor, the website platform and the budget are all placeholders. What it commits to:
- Every section is mapped to the Schulich EM clerkship objectives. This is done in the index: [03-index.md](03-index.md).
- Content: common presentations, each with an approach, can't-miss diagnoses, first investigations, first management and disposition. Also practical ED tips (notes, presenting, consults), an overview of each Schulich EM site, and quick references (ECG basics, decision rules, common medications).
- A faculty member reviews all clinical content before release.
- A pilot with one EM block, evaluated with a short survey of clerks before and after, plus website usage data and feedback from preceptors.
- A yearly update by a faculty reviewer and student editors, with a student group recruiting new editors each year.
- If the primer carries Schulich or Western branding, it follows Schulich brand standards and needs Communications approval.
- It asks for an endorsement, a place on the pre-block resource list for EM clerks, a clinical reviewer, and possibly funding or hosting.

## How we got here

| Date (2026) | What happened |
|---|---|
| 1 Dec | Proposal drafted |
| 3 Dec | Resource library built: 40 PDFs in 7 folders, plus an index with reuse terms ([resources/README.md](../resources/README.md)) |
| 3 Dec | Page template taken through 11 versions in one day, from a polished web page to a soft, boxed Google Doc |
| 4 Dec | Template v12 (differential by system), then v13 (steps in the order you see the patient) |
| 4 Dec | First index: 39 presentations in 9 systems, chosen using 9 sources (`history/index/`) |
| 4 Dec | This GitHub repo created |
| 9 Dec | Three requirement documents arrived. Index v2 cut the list to 30 presentations so that every requirement has a home |
| 13 Dec | Template v14: the same steps made calmer and easier to follow (one font, plain lines, a coloured box per step), the current version |
| 9 Dec | Handoff notes added (`CLAUDE.md`, `docs/`), with the earlier versions and the openly licensed PDFs. Internal documents stay out of this public repo |

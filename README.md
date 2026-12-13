# Schulich EM Clerkship Primer

Working drafts for a student-led emergency medicine primer for clerks at Schulich. Each presentation gets one page that reads top to bottom in the order you see the patient. The finished primer is planned as a website and a PDF.

> **Draft, not for patient care.** This is a student project, not an official publication of the Schulich School of Medicine & Dentistry or Western University. No faculty member has reviewed the clinical content yet.

**New here, or an AI assistant picking this up? Start with [CLAUDE.md](CLAUDE.md), then read [`docs/`](docs) in order.** Between them they cover what the project is, where it stands, the full index, what it must cover, how to write a page, why it looks the way it does, and how the scripts work.

## What's here

| Folder or file | What's in it |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | A one-page briefing: the project, reading order, rules |
| [`docs/`](docs) | The handoff notes: [project](docs/01-project.md) · [status and next steps](docs/02-status-and-next-steps.md) · [index](docs/03-index.md) · [requirements](docs/04-curriculum-requirements.md) · [writing a page](docs/05-writing-a-page.md) · [design history](docs/06-design-history.md) · [tools](docs/07-tools.md) |
| [`drafts/`](drafts) | The current drafts, each a Word file to open in Google Docs plus a PDF preview (see below) |
| [`resources/`](resources) | The 7 openly licensed source PDFs, and a [list of every source](resources/README.md) showing where to get it |
| [`history/`](history) | Earlier versions of the page template and the index |
| [`tools/`](tools) | The Python scripts that generate `drafts/` and `docs/03-index.md` |
| [`RESOURCES.md`](RESOURCES.md) | Online handbooks, papers, podcasts and guidelines, with links and what each one lets us reuse |

This repo is public, so internal Schulich and Western documents and copyrighted PDFs aren't in it. [docs/02](docs/02-status-and-next-steps.md#what-isnt-in-this-repo-and-why) lists what's missing and where it is.

| Draft | Files |
|---|---|
| Page template | [Word](drafts/Schulich%20EM%20Primer%20-%20Page%20Template.docx) · [PDF](drafts/Schulich%20EM%20Primer%20-%20Page%20Template%20%28preview%29.pdf) |
| 2.1 Chest pain, a worked example | [Word](drafts/Schulich%20EM%20Primer%20-%202.1%20Chest%20Pain%20%28example%29.docx) · [PDF](drafts/Schulich%20EM%20Primer%20-%202.1%20Chest%20Pain%20%28example%29%20%28preview%29.pdf) |
| Index and cardinal presentations | [Word](drafts/Schulich%20EM%20Primer%20-%20Index%20and%20Cardinal%20Presentations.docx) · [PDF](drafts/Schulich%20EM%20Primer%20-%20Index%20and%20Cardinal%20Presentations%20%28preview%29.pdf) · [Markdown](docs/03-index.md) |

## The plan: 11 sections, 30 presentations in 7 systems

| Section | Contents |
|---|---|
| **1 Working in the ED** | Your first shift and our sites · sick or not sick · high-risk patients · common clerk mistakes · time management · presenting to your staff · consults · handover · the ED note · PowerChart · patients who don't speak English · families and nursing homes · professionalism and privacy · advocating for your patient · special situations |
| **2 Cardiorespiratory** | 2.1 Chest pain · 2.2 Shortness of breath · 2.3 Syncope · 2.4 Palpitations and dysrhythmias · 2.5 Shock · 2.6 Cardiorespiratory arrest |
| **3 Neurology** | 3.1 Headache · 3.2 Stroke and focal weakness · 3.3 Seizure · 3.4 Dizziness and vertigo · 3.5 Altered level of consciousness |
| **4 Abdomen, pelvis and genitourinary** | 4.1 Abdominal pain · 4.2 Gastrointestinal bleeding · 4.3 Flank pain, urinary and scrotal problems · 4.4 Vaginal bleeding and pelvic pain |
| **5 Trauma and musculoskeletal** | 5.1 Major trauma · 5.2 Head and neck injury · 5.3 Limb injuries · 5.4 Cuts, bites and burns · 5.5 Back pain · 5.6 Red, hot or swollen limb |
| **6 General medical, eyes and ENT** | 6.1 Fever and sepsis · 6.2 Allergic reaction and anaphylaxis · 6.3 Eyes, ears, nose and throat |
| **7 Mental health and substance use** | 7.1 Mental health crisis · 7.2 Poisoning and substance use |
| **8 Paediatrics** | 8.1 Fever in a child · 8.2 Child with breathing difficulty · 8.3 Child with vomiting or abdominal pain · 8.4 Limping or injured child |
| **9 Procedures** | Wound cleaning and local anaesthetic · suturing · airway basics, oxygen and pulse oximetry · CPR · plaster splints |
| **10 Reading the tests** | ECG: recognizing a heart attack · rhythms · chest X-ray · extremity and C-spine X-rays · urinalysis |
| **11 Decision rules and quick reference** | 20 decision rules · ACLS · electrolytes and acid–base · common ED medications |

Sections 1, 9, 10 and 11 sit outside the 30. The [index](docs/03-index.md) does three things:
- maps every curriculum objective, decision rule and practical-advice topic to the section that covers it
- shows which of 9 sources cover each presentation, among them Rosen's 10th edition and the 2013 Canadian consensus on EM clerkship competencies
- lists what changed from the first, 39-page plan

## How a page is laid out

Every presentation fits on one Letter page. It opens with a short bottom line, then seven steps:

1. First 10 minutes
2. History
3. Exam
4. Differential, grouped by system, with emergent causes highlighted
5. Tests
6. Management of emergent causes
7. Disposition

Details that differ by hospital, such as troponin timing or the STEMI pathway, sit inside the step that uses them. They stay as placeholders until we confirm them. The full guide is [docs/05-writing-a-page.md](docs/05-writing-a-page.md).

The look uses one colour family (plum `#4B2E83`, purple `#6B54A6`, lavender `#F1EDF8`) plus a berry accent (`#9B2D55`) kept for emergent causes. Every step sits in its own colour-coded box. Pages use one font, Open Sans, which Google Docs has, with bold only for headings.

## Writing a page

Upload a `.docx` from `drafts/` to Google Drive and open it with Google Docs. Edits made in Docs don't flow back into the scripts; the scripts are only for changing the layout itself.

## Rebuilding the drafts

You need Python 3 (no extra packages) and LibreOffice for the PDF previews. From the repository folder:

```bash
sh tools/build_all.sh
```

This rewrites every Word file and PDF preview in `drafts/`. The previews are made from copies set in Noto Sans (and Noto Serif for the index), which come with LibreOffice, so they look the same on any computer. The scripts import each other (`build_v14.py` and `build_plan.py` build on the earlier `build_v*.py` files), so keep them together.

If you change the index (`tools/build_plan.py`), also refresh its Markdown copy:

```bash
python3 tools/export_index.py
```

## Licence

None chosen yet, so all rights are reserved for now. The PDFs in `resources/` keep their own Creative Commons licences.

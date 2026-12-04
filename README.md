# Schulich EM Clerkship Primer

Working drafts for a student-led emergency medicine primer for clerks at Schulich. Each presentation gets one page that reads top to bottom in the order you see the patient. The finished primer is planned as a website and a PDF.

> **Draft, not for patient care.** This is a student project, not an official publication of the Schulich School of Medicine & Dentistry or Western University. The clinical content has not been reviewed by faculty yet.

## What's here

**[`drafts/`](drafts)** holds the current drafts, each as a Word file to open in Google Docs plus a PDF preview:

| Draft | Files |
|---|---|
| Page template | [Word](drafts/Schulich%20EM%20Primer%20-%20Page%20Template.docx) · [PDF](drafts/Schulich%20EM%20Primer%20-%20Page%20Template%20%28preview%29.pdf) |
| 2.1 Chest pain, a worked example | [Word](drafts/Schulich%20EM%20Primer%20-%202.1%20Chest%20Pain%20%28example%29.docx) · [PDF](drafts/Schulich%20EM%20Primer%20-%202.1%20Chest%20Pain%20%28example%29%20%28preview%29.pdf) |
| Cardinal presentations plan | [Word](drafts/Schulich%20EM%20Primer%20-%20Cardinal%20Presentations%20Plan.docx) · [PDF](drafts/Schulich%20EM%20Primer%20-%20Cardinal%20Presentations%20Plan%20%28preview%29.pdf) |

**[`tools/`](tools)** has the Python scripts that generate those files.

**[`RESOURCES.md`](RESOURCES.md)** lists the handbooks, papers, podcasts and guidelines we're drawing on, with links and what each one lets us reuse.

## The plan: 39 presentations in 9 systems

| System | Presentations |
|---|---|
| **2 Cardiorespiratory** | 2.1 Chest pain · 2.2 Shortness of breath · 2.3 Syncope · 2.4 Palpitations · 2.5 Red or swollen leg · 2.6 Shock and low blood pressure · 2.7 Cardiac arrest |
| **3 Neurology** | 3.1 Headache · 3.2 Stroke symptoms · 3.3 Seizure · 3.4 Dizziness and vertigo · 3.5 Altered mental status |
| **4 Abdomen and genitourinary** | 4.1 Abdominal pain · 4.2 Vomiting and diarrhea · 4.3 Gastrointestinal bleeding · 4.4 Flank, urinary and scrotal problems |
| **5 Obstetrics and gynaecology** | 5.1 Bleeding or pain in early pregnancy · 5.2 Pelvic pain and vaginal bleeding, not pregnant |
| **6 Eyes, ears, nose and throat** | 6.1 Red or painful eye · 6.2 Nosebleed · 6.3 Sore throat |
| **7 Trauma and musculoskeletal** | 7.1 Major trauma · 7.2 Head and neck injury · 7.3 Arm and hand injuries · 7.4 Leg and foot injuries · 7.5 Cuts, bites and burns · 7.6 Back pain · 7.7 Hot swollen joint |
| **8 General medical** | 8.1 Fever and sepsis · 8.2 Allergic reaction and anaphylaxis · 8.3 High or low blood sugar · 8.4 Falls and weakness in older adults |
| **9 Mental health and substance use** | 9.1 Mental health crisis · 9.2 Overdose and poisoning · 9.3 Intoxication and withdrawal |
| **10 Paediatrics** | 10.1 Fever in a child · 10.2 Child with breathing difficulty · 10.3 Child with vomiting or abdominal pain · 10.4 Limping or injured child |

Section 1 (Working in the ED) and section 11 (Quick reference) sit outside the 39. The plan explains how the list was chosen, shows which of 9 sources cover each presentation (among them Rosen's 10th edition and the 2013 Canadian consensus on EM clerkship competencies), and lists what was left out and where it went.

## How a page is laid out

Every presentation fits on one Letter page. It opens with a short bottom line, then seven steps:

1. First 10 minutes
2. History
3. Exam
4. Differential, grouped by system, with emergent causes highlighted
5. Tests
6. Management of emergent causes
7. Disposition

Details that differ by hospital, such as troponin timing or the STEMI pathway, sit inside the step that uses them, as placeholders until we confirm them.

The look is one colour family (plum `#4B2E83`, purple `#6B54A6`, lavender `#F1EDF8`) plus a berry accent (`#9B2D55`) kept for emergent causes. Headings are set in Roboto Slab and body text in Open Sans; Google Docs has both.

## Writing a page

Upload a `.docx` from `drafts/` to Google Drive and open it with Google Docs. Edits made in Docs don't flow back into the scripts; the scripts are only for changing the layout itself.

## Rebuilding the drafts

You need Python 3 (no extra packages) and LibreOffice for the PDF previews. From the repository folder:

```bash
sh tools/build_all.sh
```

This rewrites every Word file and PDF preview in `drafts/`. The previews are made from copies set in Noto Serif and Noto Sans, which come with LibreOffice, so they look the same on any computer. The scripts import each other (`build_v13.py` and `build_plan.py` build on the earlier `build_v*.py` files), so keep them together.

## Licence

None chosen yet, so all rights are reserved for now.

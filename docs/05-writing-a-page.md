# 5. Writing a presentation page

Each presentation gets **one US Letter page** that reads top to bottom, in the order you see the patient. Start from the template, `drafts/Schulich EM Primer - Page Template.docx`. The worked sample is `drafts/Schulich EM Primer - 2.1 Chest Pain (example).docx`; look at its PDF preview before you write anything.

## The parts of a page

| Part | What goes in it | Rules (examples from 2.1 Chest pain) |
|---|---|---|
| Header tab | Section number, page title | Number it as the index does: "2.1", "Chest Pain" |
| Meta lines | Section and CTAS level, then who wrote, reviewed and updated it | Leave "reviewed by [faculty reviewer]" in place until someone actually reviews the page |
| **The bottom line** | One or two short sentences | The dangers to rule out, and the tool that decides disposition. "Think of ACS, PE and aortic dissection first. The HEART score decides who can go home." |
| **1 First 10 minutes** | Three bullets | The first test and its time target, monitoring and access, and "Get your staff now for..." |
| **2 History** | 4 short bullets | Open with the question that splits the causes ("Is the pain exertional or pleuritic?"). Then what points to an emergent cause, associated symptoms, risk factors |
| **3 Exam** | 3–4 short bullets | The key finding first ("BP in both arms and all pulses"), then findings that change management. End with one "Watch out:" exam trap |
| **4 Differential** | A table of 3–5 groups | Group the causes by system, location, mechanism or age, whichever suits the topic. Can't-miss causes go in the red middle column as "Cause: its clue", one per line. Other causes go on the right, comma-separated |
| **5 Tests** | Two columns of bullets | The first test and when to repeat it, labs, bedside tests (POCUS, urine), imaging and what to escalate to. Link each decision rule in the line that uses it. End with "At our sites:" |
| **6 Management of the can't-miss causes** | One row per can't-miss cause, in a berry box | First steps in short sentences: drugs, targets, procedures, who to call. Then a "Watch out:" line for the trap that changes management, and the local pathway |
| **7 Disposition** | Three tiles, set by a score or rule | Low, moderate and high, with what to do for each. Then an "Always admit:" line and the local follow-up clinic |
| Footer | Primer name, number and title, status, more reading | The status stays "not reviewed" until a faculty member signs off |

## Writing rules

These rules come from Max's feedback on 14 versions of the template ([06-design-history.md](06-design-history.md)).

**Content**
- **Easy to follow comes first.** On v13 Max said the page was "organized in a very stylish but extreme way where it's hard to even keep track of what's happening". Aim for Ottawa-level information, but if a page is crowded, cut the less useful detail (rare causes, procedure specifics, things every clerk already asks) before squeezing the layout. Cut repeated or decorative blocks first.
- **Group the differential the way a clinician thinks.** Max is "a systems guy". Highlight emergent diagnoses inside the groups instead of putting them in a separate "can't miss" list.
- **Follow the order of the encounter.** The page is a cheat sheet you read top to bottom during a shift.
- **Name drugs and targets, not full doses.** That's how the sample is written ("Nitro unless low BP, RV infarct or a PDE-5 inhibitor", "Beta-blocker to heart rate under 60, then systolic BP under 120"). Doses can go in 11.4 Common ED medications. This is a convention taken from the sample, not a formal decision.
- **Children:** section 8 has its own pages, and 2.3, 3.3, 3.5, 5.2, 5.4 and 6.2 each also need a line for children. TREKK and EM Cases cover those topics.

**Wording**
- **One fact per line, in plain words.** Short sentences or fragments are fine. Say each fact once.
- **Keep punctuation plain.** Commas and the odd colon after a label. No middle dots (·), semicolon chains, slashes or clues in brackets.
- **No bold in body text.** Headings are bold; colour does the rest (berry for can't-miss and "Watch out:", purple for "At our sites:").

**Local details and rules**
- **Local details go inside the step that uses them**, written as `At our sites: [placeholder]`. Never put them in a block of their own, and never fill them in with guesses.
- **Each decision rule is written once**, in 11.1, in the checklist's order. A page only names and links a rule, in the line where it's used ("For PE, Wells and PERC pick no test, D-dimer or CT"). The index says which rules belong to which page.

**Fit**
- **It must fit on one page.** The chest pain sample ends about 715 points down a 792-point page. Body text is 8.5 pt, because 9 pt overflowed.

## Check a page against the requirements

Before calling a page done, check it against everything the index maps to it ([03-index.md](03-index.md), section 2). For example, 2.1 Chest pain must:
- cover Western's chest pain objective
- use the HEART score (rule 5)
- link Wells and PERC (rules 2 and 3, which are written in 11.1 and used again in 2.2)
- point to 10.1 for recognizing a heart attack on the ECG

Every page also has to meet Western's five abilities ([04-curriculum-requirements.md](04-curriculum-requirements.md)):
- a focused history and exam (steps 2–3)
- telling life-threatening causes from less urgent ones (steps 1 and 4)
- resuscitation and stabilization, where relevant (step 6)
- the undifferentiated patient (the whole page)
- high-risk groups: immunocompromised, intoxicated, very young or very old

## Sources and reuse

[resources/README.md](../resources/README.md) lists every source and what it allows, and the coverage table in [03-index.md](03-index.md) shows which sources cover each presentation.

| Reuse terms | Sources | What we may do |
|---|---|---|
| Cite only | Ottawa, UofT, MUN, CDEM, TREKK, CTAS, Choosing Wisely, the journal articles, most guidelines | Read and cite them, and write in our own words. Don't copy tables or figures without permission |
| Adapt | CanadiEM primer, USask imaging textbook, LITFL, Radiopaedia cases, WikEM, the Calgary Guide, the IFEM curriculum | Adapt with credit. Using non-commercial share-alike (NC-SA) material means the primer takes that licence too |
| Share as-is | EM Cases Digest, ALiEM, REBEL EM, the CMEJ papers | Link to or share the original unchanged; don't adapt it |

- **Depth:** Rosen's 10th edition is the depth reference, through library access on ClinicalKey. The index lists its Section Two chapters for each presentation.
- **Footer:** name 2–3 sources in the "More:" field.
- **Currency:** check that guideline content is up to date (CAEP, Canadian Stroke Best Practices, Thrombosis Canada, Heart & Stroke, Surviving Sepsis). The UofT ABCs date from 2015, and several TREKK bottom lines are past their review date.

## Making a new page

- **In Google Docs (the normal way):** upload the template, use File > Make a copy, replace the grey placeholder text, then delete the "How to use" line.
- **In code:** see "Adding a page in code" in [07-tools.md](07-tools.md). This helps keep pages consistent and lets you build drafts in batches.

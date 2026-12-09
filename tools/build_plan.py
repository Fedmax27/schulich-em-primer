"""Index and cardinal presentations for the Schulich EM Clerkship Primer (same look as the v13 page template).
Version 2, December 2026: cut from 39 to 30 presentations and restructured so that every item in three new planning
documents has a home: Western's EM clerkship learning objectives, the decision-rule checklist (20 rules, in priority
order) and the clerk-advice list (10 topics).
Page 1: the whole book, sections 1-11, with the 30 presentations by system.
Page 2: every Western objective, decision rule and clerk-advice topic, and where it lives.
Page 3: who covers each presentation (Western's list plus the 9 sources from the first plan) and the selection rules.
Page 4: what changed from the 39-page plan, more pages if wanted, writing order, sources.
Usage: python3 build_plan.py OUT_DIR PREVIEW_DIR"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V  # noqa: E402
import build_v11 as E  # noqa: E402
import build_v13 as D  # noqa: E402
from build_v8 import P, CONTENT_W, PLUM, PURPLE, LILAC, LAV, LAV_MID, LINE, GREY_ROW, MUTED, HALVES  # noqa: E402

INK = E.INK
TAB = '<w:r><w:tab/></w:r>'
BREAK = '<w:r><w:br w:type="page"/></w:r>'
DOTS = '<w:r><w:rPr><w:color w:val="CFC6E6"/><w:sz w:val="14"/></w:rPr><w:tab/></w:r>'
SOFT = "C9C2D4"   # number colour for the sections that aren't counted

# ---------------------------------------------------------------- the book
FRONT = [
    ("1", "Working in the ED", [
        ("1.1", "Your first shift and our sites", ""),
        ("1.2", "Sick or not sick", "ABCDE, reassessing"),
        ("1.3", "High-risk patients", "extremes of age, immunosuppressed"),
        ("1.4", "Common clerk mistakes", ""),
        ("1.5", "Time management and patient flow", ""),
        ("1.6", "Presenting to your staff", "a sample 60–90-second case"),
        ("1.7", "Calling a consult", ""),
        ("1.8", "End-of-shift handover", "a sample SBAR handover"),
        ("1.9", "Writing a good ED note", "a sample note"),
        ("1.10", "PowerChart", "finding results, entering orders"),
        ("1.11", "Patients who don't speak English", "interpreters"),
        ("1.12", "Families, caregivers and nursing homes", ""),
        ("1.13", "Professionalism, privacy and confidentiality", ""),
        ("1.14", "Advocating for your patient", "pain, comfort, social needs"),
        ("1.15", "Special situations", "assault, abuse, end of life")]),
]

SYSTEMS = [
    ("2", "Cardiorespiratory", [
        ("2.1", "Chest pain", ""), ("2.2", "Shortness of breath", "cyanosis, hemoptysis"), ("2.3", "Syncope", ""),
        ("2.4", "Palpitations and dysrhythmias", ""), ("2.5", "Shock", "low blood pressure"),
        ("2.6", "Cardiorespiratory arrest", "")]),
    ("3", "Neurology", [
        ("3.1", "Headache", ""), ("3.2", "Stroke and focal weakness", "TIA"), ("3.3", "Seizure", ""),
        ("3.4", "Dizziness and vertigo", ""), ("3.5", "Altered level of consciousness", "low or high glucose")]),
    ("4", "Abdomen, pelvis and genitourinary", [
        ("4.1", "Abdominal pain", "vomiting, diarrhea, jaundice"), ("4.2", "Gastrointestinal bleeding", ""),
        ("4.3", "Flank pain, urinary and scrotal problems", ""), ("4.4", "Vaginal bleeding and pelvic pain", "pregnant or not")]),
    ("5", "Trauma and musculoskeletal", [
        ("5.1", "Major trauma", "major burns"), ("5.2", "Head and neck injury", "concussion"),
        ("5.3", "Limb injuries", "arm, hand, leg, foot"), ("5.4", "Cuts, bites and burns", ""), ("5.5", "Back pain", ""),
        ("5.6", "Red, hot or swollen limb", "DVT, cellulitis, hot joint")]),
    ("6", "General medical, eyes and ENT", [
        ("6.1", "Fever and sepsis", "dangerous rashes"), ("6.2", "Allergic reaction and anaphylaxis", ""),
        ("6.3", "Eyes, ears, nose and throat", "red eye, nosebleed")]),
    ("7", "Mental health and substance use", [
        ("7.1", "Mental health crisis", "suicidal, agitated, psychotic"),
        ("7.2", "Poisoning and substance use", "withdrawal")]),
    ("8", "Paediatrics", [
        ("8.1", "Fever in a child", "ear pain"), ("8.2", "Child with breathing difficulty", ""),
        ("8.3", "Child with vomiting or abdominal pain", ""), ("8.4", "Limping or injured child", "child abuse")]),
]

BACK = [
    ("9", "Procedures", [
        ("9.1", "Wound cleaning, local anaesthetic and dressings", ""), ("9.2", "Suturing a simple laceration", ""),
        ("9.3", "Airway basics, oxygen and pulse oximetry", ""), ("9.4", "CPR: chest compressions", ""),
        ("9.5", "Plaster splints", "arm and leg")]),
    ("10", "Reading the tests", [
        ("10.1", "ECG: recognizing a heart attack", "STEMI mimics"), ("10.2", "Rhythms on the monitor and ECG", ""),
        ("10.3", "Chest X-ray", "consolidation, edema, effusion, nodule"), ("10.4", "Extremity and C-spine X-rays", ""),
        ("10.5", "Urinalysis: dipstick and microscopy", "")]),
    ("11", "Decision rules and quick reference", [
        ("11.1", "The 20 decision rules", "in the checklist's order"), ("11.2", "ACLS algorithms", ""),
        ("11.3", "Electrolytes and acid–base", ""), ("11.4", "Common ED medications", "")]),
]

# The 17 complaints in Western's EM clerkship objectives, by the page that answers each (fever also has 8.1).
WEST = {"2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "3.1", "3.3", "3.4", "3.5", "4.1", "4.4", "5.1", "5.2", "6.1", "6.2", "7.2"}

# Evidence from the first plan. R = Rosen 10th ed chapter(s) and level (2 = cardinal presentation, 1 = critical-care or
# trauma chapter); C = % of 29 Canadian EM educators who said clerks must learn it (Penciner 2013, Table 3); s = the other
# sources with a chapter, page or objective. Merged pages carry the combined coverage of the pages they replace.
SRC = ["O", "K", "T", "M", "U", "TR", "EC"]
COVER = {
    "2.1": dict(R=("22", 2), C=100, s="O K T M U"),
    "2.2": dict(R=("21, 10, 20", 2), C=100, s="O K T M U"),
    "2.3": dict(R=("11", 2), C=97, s="O T U EC"),
    "2.4": dict(C=76, s="O T M"),
    "2.5": dict(R=("3", 1), C=97, s="O T M U"),
    "2.6": dict(R=("5", 1), C=93, s="O T M U"),
    "3.1": dict(R=("16", 2), C=93, s="O K T M U"),
    "3.2": dict(R=("9", 2), C=55, s="O K T M U"),
    "3.3": dict(R=("14", 2), C=93, s="O T M U TR EC"),
    "3.4": dict(R=("15", 2), C=79, s="O K U"),
    "3.5": dict(R=("12, 13", 2), C=100, s="O T M U TR EC"),
    "4.1": dict(R=("23–25, 27, 28", 2), C=97, s="O K T M U"),
    "4.2": dict(R=("26", 2), C=72, s="O T M"),
    "4.3": dict(C=69, s="O T M U"),
    "4.4": dict(R=("29, 30", 2), C=76, s="O K T M U"),
    "5.1": dict(R=("32", 1), C=68, s="O K T M U TR EC"),
    "5.2": dict(R=("33, 35, 36", 1), C=86, s="O K T M TR EC"),
    "5.3": dict(R=("42–45, 47–49", 1), C=93, s="O K T U EC"),
    "5.4": dict(R=("50, 52, 54", 1), C=66, s="O K T M U TR"),
    "5.5": dict(R=("31", 2), C=69, s="O K T U EC"),
    "5.6": dict(s="O K T M U"),
    "6.1": dict(R=("8", 2), C=79, s="O K T M U"),
    "6.2": dict(C=97, s="O T U TR"),
    "6.3": dict(R=("17–19", 2), C=72, s="O K T M"),
    "7.1": dict(C=86, s="O T M U"),
    "7.2": dict(C=72, s="O T M U"),
    "8.1": dict(s="O T TR EC", peds=True),
    "8.2": dict(s="T TR EC", peds=True),
    "8.3": dict(s="T TR EC", peds=True),
    "8.4": dict(s="O TR EC", peds=True),
}

# ---------------------------------------------------------------- page 2: where each item lives
# (item, home, also used on). Western items are paraphrased; the rules and the advice topics keep their documents' order.
CHECK_LEFT = [
    ("Western · the 17 complaints", [
        ("Chest pain", "2.1"), ("Shortness of breath", "2.2"), ("Syncope", "2.3"), ("Cardiac dysrhythmias", "2.4"),
        ("Shock", "2.5"), ("Cardiorespiratory arrest", "2.6"), ("Headache", "3.1"), ("Seizure", "3.3"),
        ("Dizziness and vertigo", "3.4"), ("Altered level of consciousness", "3.5"), ("Abdominal pain", "4.1"),
        ("Vaginal bleeding", "4.4"), ("Trauma", "5.1"), ("Head injury", "5.2"), ("Fever", "6.1", "8.1"),
        ("Anaphylaxis, severe allergic reaction", "6.2"), ("Poisonings and substance abuse", "7.2")], None),
    ("Western · how to see each patient", [
        ("Focused history and physical exam", "every page, steps 2–3"),
        ("Life-threatening, or less urgent?", "1.2", "steps 1 and 4"),
        ("Resuscitation and stabilization", "1.2", "2.5, 2.6, 5.1"),
        ("The undifferentiated patient", "every page"),
        ("High-risk groups: age, immune status, intoxication", "1.3")], None),
    ("Western · procedures", [
        ("Suture a simple laceration", "9.2", "5.4"), ("Local anaesthetic infiltration", "9.1", "5.4"),
        ("Wound cleaning and simple dressing", "9.1", "5.4"), ("Airway manoeuvres and bag-valve mask", "9.3", "2.6"),
        ("Oxygen: nasal prongs, non-rebreather", "9.3", "2.2"), ("Plaster splint for a limb", "9.5", "5.3"),
        ("Pulse oximetry", "9.3"), ("CPR: chest compressions", "9.4", "2.6")], None),
    ("Western · reading the tests", [
        ("Heart attack pattern on a 12-lead ECG", "10.1", "2.1"), ("Rhythm on the monitor and ECG", "10.2", "2.4"),
        ("Chest X-ray: the four key findings", "10.3", "2.2"), ("Extremity and C-spine X-rays", "10.4", "5.2, 5.3"),
        ("Urinalysis: dipstick and microscopy", "10.5", "4.3")], None),
]
CHECK_RIGHT = [
    ("Western · communicator", [
        ("Verbal reports and transitions of care", "1.6, 1.7, 1.8"), ("Finding and entering information in the chart", "1.10"),
        ("Clear written records", "1.9"), ("Professional communication", "1.13"),
        ("Privacy, data security, social media", "1.13")], None),
    ("Western · health advocate", [
        ("Comfort: pain control and basic needs", "1.14"), ("Social determinants behind the visit", "1.14")], None),
    ("Decision-rule checklist, in its order", [
        ("1  Canadian CT Head Rule", "5.2"), ("2  Wells criteria for PE", "2.2", "2.1"), ("3  PERC rule", "2.2", "2.1"),
        ("4  Canadian C-Spine Rule", "5.2"), ("5  HEART score", "2.1"), ("6  Glasgow Coma Scale", "3.5, 5.1"),
        ("7  SIRS criteria", "6.1"), ("8  qSOFA", "6.1"), ("9  Ottawa Ankle Rules", "5.3"),
        ("10  Wells criteria for DVT", "5.6"), ("11  PECARN", "5.2", "8.4"), ("12  Ottawa SAH Rule", "3.1"),
        ("13  Canadian Syncope Risk Score", "2.3"), ("14  Ottawa Knee Rule", "5.3"), ("15  CURB-65", "2.2"),
        ("16  NEXUS criteria", "5.2"), ("17  CIWA-Ar", "7.2"), ("18  COWS", "7.2"),
        ("19  Glasgow-Blatchford score", "4.2"), ("20  CHADS-65", "2.4")],
     "Each rule is written once, in 11.1, and linked from its page. SIRS and qSOFA support clinical judgment; "
     "neither diagnoses or excludes sepsis on its own."),
    ("Clerk-advice list", [
        ("1  Sick vs. not sick", "1.2"), ("2  Common mistakes clerks make", "1.4"), ("3  Presenting to staff", "1.6"),
        ("4  Doing a consult", "1.7"), ("5  End-of-shift handover", "1.8"), ("6  Patients who don't speak English", "1.11"),
        ("7  Families and nursing homes", "1.12"), ("8  PowerChart", "1.10"),
        ("9  Time management and patient flow", "1.5"), ("10  Writing a good ED note", "1.9")],
     "The advice list's local tip (interpreter devices at the Victoria Hospital ED triage desk) goes in 1.11."),
]

# ---------------------------------------------------------------- page 4: what changed from the 39-page plan
CHANGES = [
    ("Merged", "4.2 Vomiting and diarrhea", "4.1 Abdominal pain", "Same first steps; only 1 of the 7 other sources gave it a page"),
    ("Merged", "5.1 Bleeding or pain in early pregnancy; 5.2 Pelvic pain and bleeding, not pregnant",
     "4.4 Vaginal bleeding and pelvic pain", "Western lists vaginal bleeding as one complaint; the pregnancy test splits the page"),
    ("Merged", "6.1 Red eye; 6.2 Nosebleed; 6.3 Sore throat", "6.3 Eyes, ears, nose and throat",
     "Not on Western's list; mostly fast-track complaints with a few can't-miss causes"),
    ("Merged", "7.3 Arm and hand injuries; 7.4 Leg and foot injuries", "5.3 Limb injuries",
     "One approach (pulses and nerves, X-ray rules, splint), then a table by region"),
    ("Merged", "2.5 Red or swollen leg; 7.7 Hot swollen joint", "5.6 Red, hot or swollen limb",
     "One complaint at triage: DVT, cellulitis or a septic joint"),
    ("Merged", "9.2 Overdose and poisoning; 9.3 Intoxication and withdrawal", "7.2 Poisoning and substance use",
     "Western lists one complaint; CIWA-Ar and COWS go here"),
    ("Folded", "8.3 High or low blood sugar", "3.5 Altered level of consciousness",
     "A glucose check is the first step in any confused patient; DKA also appears in 4.1"),
    ("Moved", "8.4 Falls and weakness in older adults", "1.3 High-risk patients; falls in 5.2, weakness in 3.2",
     "Only 1 of the 7 other sources gave it a page; Western asks for extra care with older adults"),
    ("Renamed", "Altered mental status · Palpitations · Shock and low blood pressure · Cardiac arrest",
     "3.5 · 2.4 · 2.5 · 2.6", "To match Western's wording"),
    ("New", "A procedures toolkit in section 1; ECGs in the quick reference", "9 Procedures · 10 Reading the tests",
     "Western's 8 procedures and 5 interpretation skills each get a home"),
    ("Grew", "1 Working in the ED (6 topics)", "1 Working in the ED (15 topics)",
     "Adds the 10 clerk-advice topics and Western's communicator and advocate objectives"),
    ("Grew", "11 Quick reference", "11 Decision rules and quick reference", "All 20 checklist rules, in its order, each linked from its page"),
]

CJEM = "https://doi.org/10.2310/8000.2012.120686"
IFEM = "https://doi.org/10.1017/s1481803500011404"
OTTAWA = "https://emottawablog.com"

# ---------------------------------------------------------------- page text
# Kept here, not inside plan(), so tools/export_index.py can write the same words into docs/03-index.md.
# Markup: **bold**, %%label colour%%, ^^muted^^, [[placeholder]], {{text|url}} (see docs/07-tools.md).
BOTTOM = ("**30 presentations, one page each, in 7 systems, plus four sections that aren't counted: working in the ED, "
          "procedures, reading the tests, and decision rules.** All 17 complaints in Western's EM clerkship objectives have "
          "their own page (●). Every Western procedure, test-reading skill and communication objective, all 20 decision rules "
          "and all 10 clerk-advice topics have a home too: page 2 shows where.")
LEGEND = ("**Bold** = one of the 30 presentations.   ●  = one of the 17 complaints in Western's clerkship objectives.   "
          "+  = also covered on that page.   Sections 1, 9, 10 and 11 hold the skills, tests and rules, and aren't counted.")
CHECK_NOTE = ("Everything in the three new documents: Western's EM clerkship learning objectives (paraphrased), the decision-rule "
              "checklist (20 rules, in its order of priority) and the clerk-advice list (10 topics). Bold numbers are primer sections; "
              "a presentation page that also uses the item is in brackets.")
MATRIX_NOTE = ("Shaded = the source gives it a chapter, page or core objective.   **Western** ● = one of its 17 complaints.   "
               "**Rosen** dark = cardinal presentation chapter, light = critical-care or trauma chapter (10th edition).   "
               "**Consensus** = % of 29 Canadian EM educators who said clerks must learn it (dark 75% or more, light 50–74%).   "
               "**Total** = sources out of 9, Western not counted, consensus counted at 50% or more; paediatric pages out of 4. "
               "Merged pages combine the coverage of the pages they replace.")
GOT = ["It is one of the 17 complaints in Western's EM clerkship objectives (17 pages)",
       "Or the evidence from the first plan supports it: 75% or more in the 2013 national consensus, at least 4 of the 9 sources, "
       "or a Rosen cardinal presentation plus 2 other sources (9 pages)",
       "Paediatric pages: at least 3 of the 4 sources with paediatric chapters (4 pages)"]
KEPT = ["It shares the first steps of a page we already have (+ on page 1)",
        "It is a diagnosis you meet inside a presentation (PE, ACS, appendicitis)",
        "A clerk rarely sees it on a 2-week rotation (heat and cold injury)",
        "It is a skill, a test or a rule: those are sections 9, 10 and 11"]
RULES_FOOT = "Systems follow the CTAS triage complaint groups, merged into 6, plus Paediatrics."
MORE = ["**Split first:** 5.3 back into arm and hand, and leg and foot (each rated essential by 93% of educators), then 7.2 into "
        "poisoning and withdrawal (the London clerkship seminars teach both).",
        "**First new page:** heat and cold injury (4 sources; consensus 41% and 38%).",
        "Children also appear on 2.3, 3.3, 3.5, 5.2, 5.4 and 6.2, where TREKK and EM Cases cover them. Schulich clerks do 2 weeks of "
        "paediatric emergency as well as 2 weeks of adult EM."]
ORDER = ["**Wave 1, 17 pages:** Western's complaints (●), starting with the commonest: chest pain, abdominal pain, fever, headache "
         "and shortness of breath.",
         "**Alongside it:** 1.2 Sick or not sick, 1.6 Presenting, 1.8 Handover and 1.9 The ED note, and the first five rules in 11.1.",
         "**Wave 2, 13 pages:** the rest, system by system; then sections 9 and 10, and the other rules in the checklist's order."]
SOURCES = [
    "**New in this version:** Western's EM clerkship learning objectives (Medical Expert, Communicator, Health Advocate)   ·   "
    "Essential Clinical Decision Rules and Scoring Systems, development checklist (20 rules, in priority order)   ·   "
    "Emerg Clerk Advice (10 topics)",
    "**Rosen's Emergency Medicine**, 10th ed., Section Two, Signs, Symptoms, and Presentations, Ch 8–31, the 24 “cardinal presentations” "
    "(the 9th ed. has the same 24 as Ch 9–32)   ·   "
    f"**Consensus**: Penciner R et al. Core competencies for EM clerkships: a Canadian consensus initiative. CJEM 2013;15:24–33, Table 3, "
    f"{{{{doi|{CJEM}}}}}",
    f"**Ottawa** Handbook of Emergency Medicine, 6th ed., 2025 ({{{{emottawablog.com|{OTTAWA}}}}})   ·   **CanadiEM** Junior Learner Primer, "
    "1st ed., 2022   ·   **UofT** The ABCs of Emergency Medicine, 14th ed., 2015   ·   **MUN** EM Core Clerkship Handbook, 2019   ·   "
    "**USask** Year 3 syllabus, EM rotation, 2026–27, core presentation lists 1 and 2 (stands in for the Saskatchewan EM Primer, "
    "which is not public)   ·   **TREKK** Bottom Lines, 22 topics   ·   **EM Cases** Digest Vol. 1 (MSK and trauma) and Vol. 2 (paediatrics)",
    "Also read: CDEM Emergency Medicine Clerkship Primer, 2008; CTAS 2016 revisions (CEDIS complaint groups, frailty modifier); "
    "the London EM undergraduate page (clerkship seminars on toxicology and drugs of abuse). Not available in full: the IFEM model "
    f"curriculum (CJEM 2009, found via PubMed, {{{{doi|{IFEM}}}}}).",
]


# ---------------------------------------------------------------- layout
def tight(after=0, line=216, jc=None, extra="", mark=13):
    return (f'{extra}<w:spacing w:before="0" w:after="{after}" w:line="{line}" w:lineRule="auto"/>' + (f'<w:jc w:val="{jc}"/>' if jc else "")
            + (f'<w:rPr><w:sz w:val="{mark}"/><w:szCs w:val="{mark}"/></w:rPr>' if mark else ""))


class Doc(D.Doc):
    def ctbl(self, widths, rows_xml, mar=(22, 70), outer=LINE, divider=LINE, vlines=None, spacer=60):
        """Compact table: small cell margins, thin outline and row dividers."""
        o = "".join((f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="{outer}"/>' if outer else f'<w:{s} w:val="nil"/>')
                    for s in ("top", "left", "bottom", "right"))
        ins = (f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{divider}"/>' if divider else '<w:insideH w:val="nil"/>') \
            + (f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{vlines}"/>' if vlines else '<w:insideV w:val="nil"/>')
        tb, lr = mar
        self.parts.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="{CONTENT_W}" w:type="dxa"/><w:tblBorders>{o}{ins}</w:tblBorders>'
            f'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="{tb}" w:type="dxa"/><w:left w:w="{lr}" w:type="dxa"/>'
            f'<w:bottom w:w="{tb}" w:type="dxa"/><w:right w:w="{lr}" w:type="dxa"/></w:tblCellMar>'
            '<w:tblLook w:val="0000" w:firstRow="0" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="1" w:noVBand="1"/>'
            '</w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>" + rows_xml + "</w:tbl>")
        self.parts.append(f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="{spacer}" w:lineRule="exact"/></w:pPr></w:p>')

    def heading(self, text, note=None, new_page=True):
        self.parts.append(P((BREAK if new_page else "") + V.run(text, True, color=PLUM, size=24, serif=True), style="Heading2",
                            extra='<w:spacing w:before="0" w:after="30"/>'))
        if note:
            self.parts.append(P(self.runs(note, color=MUTED, size=15), style="Normal", extra='<w:spacing w:after="90"/>'))

    def bottom_line(self, text):
        inner = P(V.run("The bottom line   ", True, color=PLUM, size=19, serif=True) + self.runs(text, color=INK))
        self.tbl([CONTENT_W], self.tr([self.tcb(CONTENT_W, LAV, inner)]), spacer=100)

    # page 1 -------------------------------------------------------------
    def section_block(self, num, name, items, first, counted):
        head = (V.run(f"{num}  ", True, color=LILAC if counted else SOFT, size=23, serif=True)
                + V.run(name, True, color=PLUM, size=19, serif=True)
                + V.run(f"   {len(items)}" if counted else f"   {len(items)} topics", color=MUTED, size=15 if counted else 13))
        out = P(head, extra=f'<w:keepNext/><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="2" w:color="{LINE}"/></w:pBdr>'
                            f'<w:spacing w:before="{0 if first else 104}" w:after="40"/>')
        for n, title, plus in items:
            mark = V.run("  ●", True, color=PLUM, size=12) if n in WEST else ""
            out += P(V.run(n, True, color=PURPLE if counted else MUTED, size=16) + TAB
                     + V.run(title, counted, color=INK, size=17) + mark
                     + (V.run(f"   + {plus}", color=MUTED, size=15) if plus else ""),
                     extra='<w:tabs><w:tab w:val="left" w:pos="560"/></w:tabs><w:spacing w:before="0" w:after="18"/>'
                           '<w:ind w:left="560" w:hanging="560"/>')
        return out

    def contents(self, left, right, legend):
        cells = [self.tcb(HALVES[i], "FFFFFF", "".join(self.section_block(n, s, it, j == 0, c) for j, (n, s, it, c) in enumerate(col)))
                 for i, col in enumerate((left, right))]
        self.tbl(HALVES, self.tr(cells), vlines=LINE, spacer=70)
        self.note(legend, after=0)

    # page 2 -------------------------------------------------------------
    def check_group(self, title, rows, note, first):
        out = P(V.run(title, True, color=PLUM, size=17, serif=True) + V.run(f"   {len(rows)}", color=MUTED, size=14),
                extra=f'<w:keepNext/><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="2" w:color="{LINE}"/></w:pBdr>'
                      f'<w:spacing w:before="{0 if first else 130}" w:after="40"/>')
        pos = HALVES[0] - 2 * 150 - 10
        for row in rows:
            item, home, also = (row + ("",))[:3]
            where = (V.run(home, home[0].isdigit(), color=PURPLE, size=15 if home[0].isdigit() else 14)
                     + (V.run(f"  ({also})", color=MUTED, size=14) if also else ""))
            out += P(V.run(item, color=INK, size=15) + DOTS + where,
                     extra=f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{pos}"/></w:tabs>'
                           '<w:spacing w:before="0" w:after="12"/>')
        if note:
            out += P(self.runs(note, color=MUTED, size=13), extra='<w:spacing w:before="30" w:after="0"/>')
        return out

    def checklist(self, left, right):
        cells = [self.tcb(HALVES[i], "FFFFFF", "".join(self.check_group(t, r, n, j == 0) for j, (t, r, n) in enumerate(col)))
                 for i, col in enumerate((left, right))]
        self.tbl(HALVES, self.tr(cells), vlines=LINE, spacer=70)

    # page 3 -------------------------------------------------------------
    def matrix(self):
        W = [480, 2400, 700, 720, 840, 660, 800, 600, 580, 600, 640, 760, 588]
        heads = [("", ""), ("Presentation", ""), ("Western", "17"), ("Rosen", "10th ed"), ("Consensus", "CJEM 2013"), ("Ottawa", "2025"),
                 ("CanadiEM", "2022"), ("UofT", "2015"), ("MUN", "2019"), ("USask", "2026"), ("TREKK", "children"),
                 ("EM Cases", "Vol 1–2"), ("Total", "of 9")]
        hdr = []
        for i, (h, sub) in enumerate(heads):
            jc = None if i in (0, 1) else "center"
            inner = P(V.run(h, True, color=PLUM, size=12), extra=tight(jc=jc)) + P(V.run(sub, color=MUTED, size=11), extra=tight(jc=jc))
            hdr.append(self.tcb(W[i], "FFFFFF", inner, valign="bottom"))
        rows = [self.tr(hdr)]
        for num, name, items in SYSTEMS:
            rows.append(self.tr([self.tcb(CONTENT_W, GREY_ROW, P(V.run(f"{num}  {name}", True, color=PLUM, size=14), extra=tight()),
                                          span=len(W))]))
            for n, title, _ in items:
                c = COVER[n]
                srcs = c["s"].split()
                west = n in WEST
                cells = [self.tcb(W[0], "FFFFFF", P(V.run(n, True, color=PURPLE, size=14), extra=tight()), valign="center"),
                         self.tcb(W[1], "FFFFFF", P(V.run(title, color=INK, size=15), extra=tight()), valign="center"),
                         self.tcb(W[2], LAV_MID if west else "FFFFFF",
                                  P(V.run("●", True, color=PLUM, size=13) if west else "", extra=tight(jc="center")), valign="center")]
                total = len(srcs)
                if "R" in c:
                    ch, lvl = c["R"]
                    total += 1
                    cells.append(self.tcb(W[3], LAV_MID if lvl == 2 else LAV,
                                          P(V.run(ch, lvl == 2, color=PLUM if lvl == 2 else PURPLE, size=13), extra=tight(jc="center")),
                                          valign="center"))
                else:
                    cells.append(self.tcb(W[3], "FFFFFF", P("", extra=tight()), valign="center"))
                pct = c.get("C")
                if pct is None:
                    cells.append(self.tcb(W[4], "FFFFFF", P("", extra=tight()), valign="center"))
                else:
                    fill = LAV_MID if pct >= 75 else LAV if pct >= 50 else "FFFFFF"
                    total += pct >= 50
                    cells.append(self.tcb(W[4], fill, P(V.run(f"{pct}", pct >= 75, color=PLUM if pct >= 50 else MUTED, size=13),
                                                         extra=tight(jc="center")), valign="center"))
                for k, key in enumerate(SRC):
                    on = key in srcs
                    cells.append(self.tcb(W[5 + k], LAV_MID if on else "FFFFFF",
                                          P(V.run("•", True, color=PLUM, size=15) if on else "", extra=tight(jc="center")), valign="center"))
                label = f"{total}/4" if c.get("peds") else f"{total}"
                cells.append(self.tcb(W[12], "FFFFFF", P(V.run(label, True, color=INK, size=14), extra=tight(jc="center")), valign="center"))
                rows.append(self.tr(cells))
        self.ctbl(W, "".join(rows), mar=(14, 60), spacer=80)

    def rules(self, got, kept, foot):
        lhead = P(V.run("A presentation got its own page if", True, color=PLUM, size=19, serif=True), extra='<w:spacing w:after="40"/>')
        left = lhead + "".join(P(V.run(f"{i}  ", True, color=LILAC, size=17, serif=True) + self.runs(t),
                                 extra='<w:tabs><w:tab w:val="left" w:pos="250"/></w:tabs><w:ind w:left="250" w:hanging="250"/>')
                               for i, t in enumerate(got, 1))
        rhead = P(V.run("It was folded into another page if", True, color=PLUM, size=19, serif=True), extra='<w:spacing w:after="40"/>')
        right = rhead + "".join(P(self.runs(t), extra='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>') for t in kept)
        row = self.tr([self.tcb(5900, LAV, left), self.tcb(4468, "FFFFFF", right)])
        footrow = self.tr([self.tcb(CONTENT_W, "FFFFFF", P(self.runs(foot, color=MUTED, size=15)), span=2)])
        self.tbl([5900, 4468], row + footrow, divider=LINE, outer=LINE, spacer=40)

    # page 4 -------------------------------------------------------------
    def changes(self):
        W = [1000, 3420, 2700, 3248]
        hdr = self.tr([self.tcb(W[i], LAV, P(V.run(h, True, color=PLUM, size=15), extra=tight(line=228)))
                       for i, h in enumerate(("Change", "In the 39-page plan", "Now", "Why"))])
        rows = [hdr]
        for kind, before, now, why in CHANGES:
            rows.append(self.tr([self.tcb(W[0], "FFFFFF", P(V.run(kind, True, color=PURPLE, size=15), extra=tight(line=228))),
                                 self.tcb(W[1], "FFFFFF", P(V.run(before, color=MUTED, size=15), extra=tight(line=228))),
                                 self.tcb(W[2], "FFFFFF", P(V.run(now, True, color=INK, size=15), extra=tight(line=228))),
                                 self.tcb(W[3], "FFFFFF", P(self.runs(why, size=15), extra=tight(line=228)))]))
        self.ctbl(W, "".join(rows), mar=(30, 80), spacer=120)

    def two_boxes(self, left, right):
        def box(title, paras):
            return P(V.run(title, True, color=PLUM, size=19, serif=True), extra='<w:spacing w:after="40"/>') \
                + "".join(P(self.runs(t), extra='<w:spacing w:after="40"/>') for t in paras)
        self.tbl(HALVES, self.tr([self.tcb(HALVES[0], LAV, box(*left)), self.tcb(HALVES[1], "FFFFFF", box(*right))]),
                 outer=LINE, spacer=120)

    def sources(self, title, items):
        self.parts.append(P(V.run(title, True, color=PLUM, size=19, serif=True), style="Normal", extra='<w:keepNext/><w:spacing w:after="30"/>'))
        for t in items:
            self.parts.append(P(self.runs(t, color=MUTED, size=14, label=PURPLE), style="Normal",
                                extra='<w:spacing w:after="10" w:line="228" w:lineRule="auto"/>'))


# ---------------------------------------------------------------- document
def plan():
    d = Doc("Schulich EM Primer - Index and Cardinal Presentations",
            "Schulich EM Clerkship Primer  ·  Index and cardinal presentations  ·  draft version 2, December 2026")
    d.header_tab("30", "presentations", "Primer Index",
                 "The plan for the Schulich EM Clerkship Primer   ·   11 sections, 30 one-page presentations   ·   "
                 "mapped to Western's clerkship objectives, the decision-rule checklist and the clerk-advice list   ·   "
                 "version 2, December 2026")
    d.bottom_line(BOTTOM)
    left = [(n, s, it, False) for n, s, it in FRONT] + [(n, s, it, True) for n, s, it in SYSTEMS[:3]]
    right = [(n, s, it, True) for n, s, it in SYSTEMS[3:]] + [(n, s, it, False) for n, s, it in BACK]
    d.contents(left, right, LEGEND)

    d.heading("Where every objective, rule and tip lives", CHECK_NOTE)
    d.checklist(CHECK_LEFT, CHECK_RIGHT)

    d.heading("Who covers each presentation", MATRIX_NOTE)
    d.matrix()
    d.rules(GOT, KEPT, RULES_FOOT)

    d.heading("What changed from the 39-page plan")
    d.changes()
    d.two_boxes(("If you want more pages", MORE), ("Suggested writing order", ORDER))
    d.sources("Sources", SOURCES)
    return d


def check():
    """Counts, coverage keys and every section number referenced on page 2 must exist in the book."""
    total = sum(len(it) for _, _, it in SYSTEMS)
    assert total == 30, total
    pages = {n for _, _, it in SYSTEMS for n, _, _ in it}
    assert set(COVER) == pages and WEST <= pages and len(WEST) == 17
    known = pages | {n for _, _, it in FRONT + BACK for n, _, _ in it}
    for _, rows, _ in CHECK_LEFT + CHECK_RIGHT:
        for row in rows:
            for ref in re.findall(r"\b\d{1,2}\.\d{1,2}\b", " ".join(row[1:])):
                assert ref in known, (row, ref)
    items = sum(len(r) for _, r, _ in CHECK_LEFT + CHECK_RIGHT)
    assert items == 17 + 5 + 8 + 5 + 5 + 2 + 20 + 10, items
    return total, items


def build(out, head, body):
    E.set_fonts(head, body)
    V.STYLES = V.STYLES.replace('<w:sz w:val="52"/><w:szCs w:val="52"/>', '<w:sz w:val="46"/><w:szCs w:val="46"/>')
    os.makedirs(out, exist_ok=True)
    plan().save(os.path.join(out, "Schulich EM Primer - Index and Cardinal Presentations.docx"))


if __name__ == "__main__":
    n, items = check()
    build(sys.argv[1], "Roboto Slab", "Open Sans")
    build(sys.argv[2], "Noto Serif", "Noto Sans")
    print("built", n, "presentations,", items, "checklist items")

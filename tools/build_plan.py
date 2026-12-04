"""Cardinal presentations plan for the Schulich EM Clerkship Primer (same look as the v13 page template).
Page 1: the 39 presentations by system + how they were chosen.
Page 2: coverage matrix (which of the 9 sources cover each one).
Page 3: what was left out and where it went, sections 1 and 11, writing order, sources.
Usage: python3 build_plan.py OUT_DIR PREVIEW_DIR"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V  # noqa: E402
import build_v11 as E  # noqa: E402
import build_v13 as D  # noqa: E402
from build_v8 import P, CONTENT_W, PLUM, PURPLE, LILAC, LAV, LAV_MID, LINE, GREY_ROW, MUTED, HALVES  # noqa: E402

INK = E.INK
TAB = '<w:r><w:tab/></w:r>'
BREAK = '<w:r><w:br w:type="page"/></w:r>'

# ---------------------------------------------------------------- content
SYSTEMS = [
    ("2", "Cardiorespiratory", [
        ("2.1", "Chest pain", ""), ("2.2", "Shortness of breath", "cyanosis, hemoptysis"), ("2.3", "Syncope", ""),
        ("2.4", "Palpitations", ""), ("2.5", "Red or swollen leg", "DVT, cellulitis"),
        ("2.6", "Shock and low blood pressure", ""), ("2.7", "Cardiac arrest", "")]),
    ("3", "Neurology", [
        ("3.1", "Headache", ""), ("3.2", "Stroke symptoms", "TIA, focal weakness"), ("3.3", "Seizure", ""),
        ("3.4", "Dizziness and vertigo", ""), ("3.5", "Altered mental status", "confusion, coma")]),
    ("4", "Abdomen and genitourinary", [
        ("4.1", "Abdominal pain", "jaundice, constipation"), ("4.2", "Vomiting and diarrhea", ""),
        ("4.3", "Gastrointestinal bleeding", ""), ("4.4", "Flank, urinary and scrotal problems", "")]),
    ("5", "Obstetrics and gynaecology", [
        ("5.1", "Bleeding or pain in early pregnancy", ""), ("5.2", "Pelvic pain and vaginal bleeding, not pregnant", "")]),
    ("6", "Eyes, ears, nose and throat", [
        ("6.1", "Red or painful eye", "vision loss, double vision"), ("6.2", "Nosebleed", ""), ("6.3", "Sore throat", "")]),
    ("7", "Trauma and musculoskeletal", [
        ("7.1", "Major trauma", "major burns"), ("7.2", "Head and neck injury", "concussion"), ("7.3", "Arm and hand injuries", ""),
        ("7.4", "Leg and foot injuries", ""), ("7.5", "Cuts, bites and burns", ""), ("7.6", "Back pain", ""),
        ("7.7", "Hot swollen joint", "")]),
    ("8", "General medical", [
        ("8.1", "Fever and sepsis", "dangerous rashes"), ("8.2", "Allergic reaction and anaphylaxis", ""),
        ("8.3", "High or low blood sugar", ""), ("8.4", "Falls and weakness in older adults", "")]),
    ("9", "Mental health and substance use", [
        ("9.1", "Mental health crisis", "suicidal, agitated, psychotic"), ("9.2", "Overdose and poisoning", ""),
        ("9.3", "Intoxication and withdrawal", "")]),
    ("10", "Paediatrics", [
        ("10.1", "Fever in a child", "ear pain"), ("10.2", "Child with breathing difficulty", ""),
        ("10.3", "Child with vomiting or abdominal pain", ""), ("10.4", "Limping or injured child", "child abuse")]),
]

# Coverage: R = Rosen 10th ed chapter(s) and level (2 = cardinal presentation, 1 = critical-care or trauma chapter);
# C = % of 29 Canadian EM educators who said clerks must learn it (Penciner 2013, Table 3); the rest = has a chapter/page/objective.
SRC = ["O", "K", "T", "M", "U", "TR", "EC"]
COVER = {
    "2.1": dict(R=("22", 2), C=100, s="O K T M U"),
    "2.2": dict(R=("21, 10, 20", 2), C=100, s="O K T M U"),
    "2.3": dict(R=("11", 2), C=97, s="O T U EC"),
    "2.4": dict(C=76, s="O T M"),
    "2.5": dict(s="O K T M U"),
    "2.6": dict(R=("3", 1), C=97, s="O T M U"),
    "2.7": dict(R=("5", 1), C=93, s="O T M U"),
    "3.1": dict(R=("16", 2), C=93, s="O K T M U"),
    "3.2": dict(R=("9", 2), C=55, s="O K T M U"),
    "3.3": dict(R=("14", 2), C=93, s="O T M U TR EC"),
    "3.4": dict(R=("15", 2), C=79, s="O K U"),
    "3.5": dict(R=("12, 13", 2), C=100, s="O T M U"),
    "4.1": dict(R=("23, 24, 28", 2), C=97, s="O K T M U"),
    "4.2": dict(R=("25, 27", 2), C=69, s="U"),
    "4.3": dict(R=("26", 2), C=72, s="O T M"),
    "4.4": dict(C=69, s="O T M U"),
    "5.1": dict(R=("30", 2), C=76, s="O K T M U"),
    "5.2": dict(R=("29, 30", 2), C=48, s="O T M"),
    "6.1": dict(R=("18, 17", 2), C=72, s="O T M"),
    "6.2": dict(C=59, s="O K T M"),
    "6.3": dict(R=("19", 2), s="O T"),
    "7.1": dict(R=("32", 1), C=68, s="O K T M U TR EC"),
    "7.2": dict(R=("33, 35, 36", 1), C=86, s="O K T M TR EC"),
    "7.3": dict(R=("42–45", 1), C=93, s="O K T U EC"),
    "7.4": dict(R=("47–49", 1), C=93, s="O K T U EC"),
    "7.5": dict(R=("50, 52, 54", 1), C=66, s="O K T M U TR"),
    "7.6": dict(R=("31", 2), C=69, s="O K T U EC"),
    "7.7": dict(s="O K U"),
    "8.1": dict(R=("8", 2), C=79, s="O K T M U"),
    "8.2": dict(C=97, s="O T U TR"),
    "8.3": dict(s="O T M TR EC"),
    "8.4": dict(R=("9", 2), C=55, s="O"),
    "9.1": dict(C=86, s="O T M U"),
    "9.2": dict(C=72, s="O T M U"),
    "9.3": dict(C=66, s="T M U"),
    "10.1": dict(s="O T TR EC", peds=True),
    "10.2": dict(s="T TR EC", peds=True),
    "10.3": dict(s="T TR EC", peds=True),
    "10.4": dict(s="O TR EC", peds=True),
}

RESERVE = [
    ("Heat illness, cold injury", "Ottawa, UofT, MUN, USask; consensus 41% and 38%", "Uncommon on a 2-week rotation",
     "**Reserve:** first pick if you want a 40th page"),
    ("Vision loss, double vision", "Rosen 17, MUN; consensus 38%", "Few sources; overlaps the eye and stroke pages",
     "6.1, with sudden vision loss also in 3.2"),
    ("Cyanosis, hemoptysis", "Rosen 10, 20", "Same first steps as breathlessness", "2.2"),
    ("Jaundice, constipation", "Rosen 24, 28", "Same first steps as abdominal pain", "4.1"),
    ("Rash", "Consensus 24%", "Rated low for clerks", "Dangerous rashes in 8.1 and 8.2"),
    ("Ear pain", "Consensus 45%; TREKK", "Mostly children, low acuity", "10.1"),
    ("Foreign bodies", "Rosen 51, UofT; consensus 21%", "Mostly a procedure", "Section 1 toolkit"),
    ("Pregnancy over 20 weeks, postpartum", "Ottawa, UofT", "Often seen in obstetrical triage (the OTAS triage scale came from LHSC)",
     "“At our sites” line in 5.1; confirm the local rule"),
    ("High blood pressure", "Rosen 70 (a disease chapter)", "A finding more than a complaint", "Hypertensive emergencies in 2.1, 3.1, 3.2"),
    ("Electrolytes, acid–base", "Ottawa, UofT, MUN", "Lab results, not presentations", "Section 11 quick reference"),
    ("Acute pain", "Ottawa, CanadiEM, UofT, USask, TREKK, EM Cases", "Needed on every page", "Section 1 toolkit"),
    ("Procedures: sutures, abscess drainage, splints, nasal packing, sedation", "CanadiEM, UofT, TREKK, EM Cases; consensus skills list",
     "Skills, not presentations", "Section 1 toolkit"),
    ("Sexual assault, partner violence", "UofT, CanadiEM", "A pathway with its own local team", "Section 1, special situations"),
    ("End of life, goals of care", "Ottawa, UofT, CanadiEM", "A conversation, not a presentation", "Section 1"),
    ("Disease chapters: PE, ACS, heart failure, asthma, appendicitis, AAA", "Ottawa, UofT, MUN", "The clerk meets the symptom first",
     "Inside the presentation pages"),
]

CJEM = "https://doi.org/10.2310/8000.2012.120686"
IFEM = "https://doi.org/10.1017/s1481803500011404"
OTTAWA = "https://emottawablog.com"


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
        self.tbl([CONTENT_W], self.tr([self.tcb(CONTENT_W, LAV, inner)]), spacer=110)

    # page 1 -------------------------------------------------------------
    def system_block(self, num, name, items, first):
        out = P(V.run(f"{num}  ", True, color=LILAC, size=23, serif=True) + V.run(name, True, color=PLUM, size=19, serif=True)
                + V.run(f"   {len(items)}", color=MUTED, size=15),
                extra=f'<w:keepNext/><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="2" w:color="{LINE}"/></w:pBdr>'
                      f'<w:spacing w:before="{0 if first else 150}" w:after="50"/>')
        for n, title, plus in items:
            out += P(V.run(n, True, color=PURPLE, size=16) + TAB + V.run(title, True, color=INK, size=17)
                     + (V.run(f"   + {plus}", color=MUTED, size=15) if plus else ""),
                     extra='<w:tabs><w:tab w:val="left" w:pos="560"/></w:tabs><w:spacing w:before="0" w:after="26"/>'
                           '<w:ind w:left="560" w:hanging="560"/>')
        return out

    def system_list(self, left, right):
        cells = [self.tcb(HALVES[i], "FFFFFF", "".join(self.system_block(n, s, it, j == 0) for j, (n, s, it) in enumerate(col)))
                 for i, col in enumerate((left, right))]
        self.tbl(HALVES, self.tr(cells), vlines=LINE, spacer=70)
        self.note("+  also covered on that page", after=110)

    def rules(self, got, kept, foot):
        lhead = P(V.run("A presentation got its own page if", True, color=PLUM, size=19, serif=True), extra='<w:spacing w:after="40"/>')
        left = lhead + "".join(P(V.run(f"{i}  ", True, color=LILAC, size=17, serif=True) + self.runs(t),
                                 extra='<w:tabs><w:tab w:val="left" w:pos="250"/></w:tabs><w:ind w:left="250" w:hanging="250"/>')
                               for i, t in enumerate(got[:-1], 1)) \
            + P(self.runs(got[-1], color=MUTED, size=15), extra='<w:spacing w:before="40" w:after="0"/>')
        rhead = P(V.run("It stayed off the list if", True, color=PLUM, size=19, serif=True), extra='<w:spacing w:after="40"/>')
        right = rhead + "".join(P(self.runs(t), extra='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>') for t in kept)
        row = self.tr([self.tcb(5900, LAV, left), self.tcb(4468, "FFFFFF", right)])
        footrow = self.tr([self.tcb(CONTENT_W, "FFFFFF", P(self.runs(foot, color=MUTED, size=15)), span=2)])
        self.tbl([5900, 4468], row + footrow, divider=LINE, outer=LINE, spacer=40)

    # page 2 -------------------------------------------------------------
    def matrix(self):
        W = [480, 2880, 760, 860, 680, 800, 620, 600, 640, 660, 800, 588]
        heads = [("", ""), ("Presentation", ""), ("Rosen", "10th ed"), ("Consensus", "CJEM 2013"), ("Ottawa", "2025"),
                 ("CanadiEM", "2022"), ("UofT", "2015"), ("MUN", "2019"), ("USask", "2026"), ("TREKK", "children"),
                 ("EM Cases", "Vol 1–2"), ("Total", "")]
        hdr = []
        for i, (h, sub) in enumerate(heads):
            jc = None if i in (0, 1) else "center"
            inner = P(V.run(h, True, color=PLUM, size=13), extra=tight(jc=jc)) + P(V.run(sub, color=MUTED, size=12), extra=tight(jc=jc))
            hdr.append(self.tcb(W[i], "FFFFFF", inner, valign="bottom"))
        rows = [self.tr(hdr)]
        for num, name, items in SYSTEMS:
            rows.append(self.tr([self.tcb(CONTENT_W, GREY_ROW, P(V.run(f"{num}  {name}", True, color=PLUM, size=14), extra=tight()),
                                          span=len(W))]))
            for n, title, _ in items:
                c = COVER[n]
                srcs = c["s"].split()
                cells = [self.tcb(W[0], "FFFFFF", P(V.run(n, True, color=PURPLE, size=14), extra=tight()), valign="center"),
                         self.tcb(W[1], "FFFFFF", P(V.run(title, color=INK, size=15), extra=tight()), valign="center")]
                total = len(srcs)
                if "R" in c:
                    ch, lvl = c["R"]
                    total += 1
                    cells.append(self.tcb(W[2], LAV_MID if lvl == 2 else LAV,
                                          P(V.run(ch, lvl == 2, color=PLUM if lvl == 2 else PURPLE, size=13), extra=tight(jc="center")),
                                          valign="center"))
                else:
                    cells.append(self.tcb(W[2], "FFFFFF", P("", extra=tight()), valign="center"))
                pct = c.get("C")
                if pct is None:
                    cells.append(self.tcb(W[3], "FFFFFF", P("", extra=tight()), valign="center"))
                else:
                    fill = LAV_MID if pct >= 75 else LAV if pct >= 50 else "FFFFFF"
                    total += pct >= 50
                    cells.append(self.tcb(W[3], fill, P(V.run(f"{pct}", pct >= 75, color=PLUM if pct >= 50 else MUTED, size=13),
                                                         extra=tight(jc="center")), valign="center"))
                for k, key in enumerate(SRC):
                    on = key in srcs
                    cells.append(self.tcb(W[4 + k], LAV_MID if on else "FFFFFF",
                                          P(V.run("•", True, color=PLUM, size=15) if on else "", extra=tight(jc="center")), valign="center"))
                label = f"{total}/4" if c.get("peds") else f"{total}"
                cells.append(self.tcb(W[11], "FFFFFF", P(V.run(label, True, color=INK, size=14), extra=tight(jc="center")), valign="center"))
                rows.append(self.tr(cells))
        self.ctbl(W, "".join(rows), mar=(30, 60), spacer=80)

    # page 3 -------------------------------------------------------------
    def reserve(self):
        W = [2350, 2600, 2750, 2668]
        hdr = self.tr([self.tcb(W[i], LAV, P(V.run(h, True, color=PLUM, size=15), extra=tight(line=228)))
                       for i, h in enumerate(("Considered", "Sources", "Why it has no page", "Where it lives"))])
        rows = [hdr]
        for item, src, why, where in RESERVE:
            rows.append(self.tr([self.tcb(W[0], "FFFFFF", P(V.run(item, True, color=INK, size=15), extra=tight(line=228))),
                                 self.tcb(W[1], "FFFFFF", P(V.run(src, color=MUTED, size=15), extra=tight(line=228))),
                                 self.tcb(W[2], "FFFFFF", P(self.runs(why, size=15), extra=tight(line=228))),
                                 self.tcb(W[3], "FFFFFF", P(self.runs(where, size=15), extra=tight(line=228)))]))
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
    d = Doc("Schulich EM Primer - Cardinal Presentations Plan",
            "Schulich EM Clerkship Primer  ·  Cardinal presentations plan  ·  draft, December 2026")
    d.header_tab("39", "presentations", "Cardinal Presentations",
                 "The plan for the Schulich EM Clerkship Primer   ·   one page each, in 9 systems   ·   "
                 "built from 9 sources, including Rosen's 10th edition   ·   December 2026 draft")
    d.bottom_line("**39 presentations, one page each, in 9 systems.** Together they cover all 24 of Rosen's cardinal presentations "
                  "and all 17 presenting problems that Canadian EM educators rated essential for clerks. "
                  "Page 2 shows which sources cover each one; page 3 shows what was left out and where it went.")
    d.system_list(SYSTEMS[:5], SYSTEMS[5:])
    d.rules(["Canadian EM educators rated it essential for clerks: 75% or more in the 2013 national consensus (18 pages)",
             "At least 4 of the 9 sources cover it (the Total column on page 2)",
             "It is one of Rosen's 24 cardinal presentations and at least 2 other sources cover it",
             "Paediatric pages: at least 3 of the 4 sources with paediatric chapters cover it",
             "One exception: hot swollen joint has 3 sources, but a septic joint is time-critical and the clerk usually sees it first."],
            ["A clerk rarely sees it on a 2-week rotation (heat and cold injury)",
             "It is a diagnosis you meet inside a presentation (PE, ACS, appendicitis)",
             "It shares the first steps of a page we already have, so it is folded in (+)",
             "It is a skill, lab table or pathway: those go in section 1 or 11"],
            "Systems follow the triage complaint groups (CEDIS) that CTAS uses, merged into 8, plus Paediatrics. "
            "Sections 1 (Working in the ED) and 11 (Quick reference) are not counted in the 39.")

    d.heading("Who covers each presentation",
              "Shaded = the source gives it a chapter, page or core objective.   **Rosen**: dark = cardinal presentation chapter, "
              "light = critical-care or trauma chapter (numbers are 10th-edition chapters).   **Consensus**: % of 29 Canadian EM educators "
              "who said clerks must learn it; dark = 75% or more, light = 50–74%.   **Total**: sources out of 9, counting consensus at 50% or more; "
              "paediatric pages count only the 4 sources with paediatric chapters.")
    d.matrix()

    d.heading("What we left out, and where it went")
    d.reserve()
    d.two_boxes(("Also in the book, not in the 39", [
        "**1  Working in the ED**   your first shift, presenting to your staff, notes and consults, our sites, "
        "pain and procedures toolkit, special situations",
        "**11  Quick reference**   ECG, decision rules, ACLS, electrolytes, common ED medications",
        "Children also appear on 2.3, 3.3, 7.2, 7.5, 8.2 and 8.3, where TREKK and EM Cases cover them. "
        "Schulich clerks do 2 weeks of paediatric emergency as well as 2 weeks of adult EM."]),
        ("Suggested writing order", [
            "**Wave 1, 18 pages:** everything rated essential (dark in the Consensus column).",
            "**Wave 2, 21 pages:** the rest, system by system.",
            "Within a wave, start with the 7 commonest ED complaints: chest pain, abdominal pain, fever, back pain, headache, "
            "shortness of breath and vomiting (CDEM primer)."]))
    d.sources("Sources", [
        "**Rosen's Emergency Medicine**, 10th ed., Section Two, Signs, Symptoms, and Presentations, Ch 8–31, the 24 “cardinal presentations” "
        "(the 9th ed. has the same 24 as Ch 9–32)   ·   "
        f"**Consensus**: Penciner R et al. Core competencies for EM clerkships: a Canadian consensus initiative. CJEM 2013;15:24–33, Table 3, "
        f"{{{{doi|{CJEM}}}}}",
        f"**Ottawa** Handbook of Emergency Medicine, 6th ed., 2025 ({{{{emottawablog.com|{OTTAWA}}}}})   ·   **CanadiEM** Junior Learner Primer, "
        "1st ed., 2022   ·   **UofT** The ABCs of Emergency Medicine, 14th ed., 2015   ·   **MUN** EM Core Clerkship Handbook, 2019   ·   "
        "**USask** Year 3 syllabus, EM rotation, 2026–27, core presentation lists 1 and 2 (stands in for the Saskatchewan EM Primer, "
        "which is not public)   ·   **TREKK** Bottom Lines, 22 topics   ·   **EM Cases** Digest Vol. 1 (MSK and trauma) and Vol. 2 (paediatrics)",
        "Also read: CDEM Emergency Medicine Clerkship Primer, 2008 (skills chapters, no presentation chapters; source of the 7 commonest "
        "complaints); CTAS 2016 revisions (CEDIS complaint groups, frailty modifier); the London EM undergraduate page (clerkship seminars "
        f"on toxicology and drugs of abuse). Not available in full: the IFEM model curriculum (CJEM 2009, found via PubMed, {{{{doi|{IFEM}}}}}).",
    ])
    return d


def build(out, head, body):
    E.set_fonts(head, body)
    V.STYLES = V.STYLES.replace('<w:sz w:val="52"/><w:szCs w:val="52"/>', '<w:sz w:val="46"/><w:szCs w:val="46"/>')
    os.makedirs(out, exist_ok=True)
    plan().save(os.path.join(out, "Schulich EM Primer - Cardinal Presentations Plan.docx"))


if __name__ == "__main__":
    total = sum(len(it) for _, _, it in SYSTEMS)
    assert total == 39, total
    assert set(COVER) == {n for _, _, it in SYSTEMS for n, _, _ in it}
    build(sys.argv[1], "Roboto Slab", "Open Sans")
    build(sys.argv[2], "Noto Serif", "Noto Sans")
    print("built", total)

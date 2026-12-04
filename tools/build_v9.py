"""v9: handbook design patterns from TREKK, EM Cases Digest and Oxford handbooks.
- Section tab (thumb index) with the topic number, slab-serif title.
- "Bottom line" summary (TREKK) beside a "Pitfall" callout with a badge (EM Cases "Caution!").
- Big-numeral first-10-minute steps on white, can't-miss table, airy workup columns with thin rules,
  risk strip disposition, present/sites.
- Fonts: Roboto Slab headings + Open Sans body (the EM Cases Digest pairing), both in Google Docs.
  Preview PDFs are rendered with Noto Serif / Noto Sans stand-ins (Noto Sans shares Open Sans's metrics).
Usage: python3 build_v9.py OUT_DIR PREVIEW_DIR"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V  # noqa: E402
from build_v8 import (P, CONTENT_W, PLUM, PURPLE, LILAC, LAV, LAV_MID, LINE, BERRY, BERRY_TINT, BERRY_LINE,  # noqa: E402
                      GREY_ROW, MUTED, CM, THIRDS, HALVES, W4)

INK = "3A3542"
TAB_W = [1500, 8868]
BL_W = [6000, 260, 4108]          # bottom line | gap | pitfall


def set_fonts(head, body):
    V.SERIF, V.SANS = head, body
    serif = f'<w:rFonts w:ascii="{head}" w:hAnsi="{head}" w:eastAsia="{head}" w:cs="{head}"/>'
    NS = V.NS
    V.STYLES = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {NS}>'
                f'<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="{body}" w:hAnsi="{body}" w:eastAsia="{body}" w:cs="{body}"/>'
                f'<w:color w:val="{INK}"/><w:sz w:val="17"/><w:szCs w:val="17"/><w:lang w:val="en-CA"/></w:rPr></w:rPrDefault>'
                '<w:pPrDefault><w:pPr><w:spacing w:after="20" w:line="245" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
                '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
                '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
                f'<w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr><w:rPr>{serif}<w:b/><w:bCs/><w:color w:val="{PLUM}"/><w:sz w:val="52"/><w:szCs w:val="52"/></w:rPr></w:style>'
                '<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
                f'<w:pPr><w:spacing w:after="10"/></w:pPr><w:rPr><w:color w:val="{MUTED}"/><w:sz w:val="17"/><w:szCs w:val="17"/></w:rPr></w:style>'
                '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
                '<w:uiPriority w:val="9"/><w:unhideWhenUsed/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="40"/><w:outlineLvl w:val="1"/></w:pPr>'
                f'<w:rPr>{serif}<w:b/><w:bCs/><w:color w:val="{PLUM}"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr></w:style>'
                '<w:style w:type="paragraph" w:customStyle="1" w:styleId="BoxText"><w:name w:val="Box Text"/><w:basedOn w:val="Normal"/><w:qFormat/>'
                '<w:pPr><w:spacing w:before="0" w:after="14" w:line="236" w:lineRule="auto"/></w:pPr></w:style>'
                f'<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="{PURPLE}"/><w:u w:val="single"/></w:rPr></w:style>'
                '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/>'
                '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
                '</w:styles>')
    V.NUMBERING = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering {NS}>'
                   '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/>'
                   '<w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="220" w:hanging="180"/></w:pPr>'
                   f'<w:rPr><w:rFonts w:ascii="{body}" w:hAnsi="{body}"/><w:color w:val="{LILAC}"/></w:rPr></w:lvl></w:abstractNum>'
                   '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>')


class Doc(V.Doc):
    def tbl(self, widths, rows_xml, divider=None, outer=None, vlines=None, spacer=96):
        o = "".join((f'<w:{s} w:val="single" w:sz="6" w:space="0" w:color="{outer}"/>' if outer else f'<w:{s} w:val="nil"/>')
                    for s in ("top", "left", "bottom", "right"))
        ins = (f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{divider}"/>' if divider else '<w:insideH w:val="nil"/>') \
            + (f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{vlines}"/>' if vlines else '<w:insideV w:val="nil"/>')
        self.parts.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="{CONTENT_W}" w:type="dxa"/><w:tblBorders>{o}{ins}</w:tblBorders>'
            '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="150" w:type="dxa"/>'
            '<w:bottom w:w="60" w:type="dxa"/><w:right w:w="150" w:type="dxa"/></w:tblCellMar>'
            '<w:tblLook w:val="0000" w:firstRow="0" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="1" w:noVBand="1"/>'
            '</w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>" + rows_xml + "</w:tbl>")
        self.parts.append(f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="{spacer}" w:lineRule="exact"/></w:pPr></w:p>')

    @staticmethod
    def tcb(width, fill, inner, borders=None, span=1, valign=None):
        """Cell with optional per-side borders: borders = {'top': (sz, colour), ...} or 'none'."""
        tcpr = f'<w:tcW w:w="{width}" w:type="dxa"/>' + (f'<w:gridSpan w:val="{span}"/>' if span > 1 else "")
        if borders:
            sides = ("top", "left", "bottom", "right")
            tcpr += "<w:tcBorders>" + "".join(
                (f'<w:{s} w:val="single" w:sz="{borders[s][0]}" w:space="0" w:color="{borders[s][1]}"/>' if borders != "none" and s in borders
                 else f'<w:{s} w:val="nil"/>') for s in sides) + "</w:tcBorders>"
        if fill and fill != "FFFFFF":
            tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
        if valign:
            tcpr += f'<w:vAlign w:val="{valign}"/>'
        return f"<w:tc><w:tcPr>{tcpr}</w:tcPr>{inner}</w:tc>"

    def header_tab(self, num, section, name, meta):
        tab = (P(V.run(num, True, color="FFFFFF", size=40, serif=True), style="Normal", extra='<w:spacing w:after="0"/><w:jc w:val="center"/>')
               + P(self.runs(section.upper(), color="E4DCF5", label="E4DCF5", size=13, ph="E4DCF5"), style="Normal",
                   extra='<w:spacing w:after="0"/><w:jc w:val="center"/>'))
        right = (P(self.runs(name), style="Title")
                 + P(self.runs(meta, color=MUTED, size=15), style="Subtitle"))
        self.tbl(TAB_W, self.tr([self.tcb(TAB_W[0], PLUM, tab, valign="center"),
                                 self.tcb(TAB_W[1], "FFFFFF", right, valign="center")]), spacer=140)

    def bottom_line(self, text, pitfalls):
        left = P(V.run("The bottom line", True, color=PLUM, size=19, serif=True), extra='<w:spacing w:after="30"/>') \
            + P(self.runs(text, True, INK, size=18))
        badge = V.run("!  ", True, color="FFFFFF", size=18)
        right = P(V.run("Pitfalls", True, color=BERRY, size=19, serif=True), extra='<w:spacing w:after="30"/>') \
            + "".join(P(self.runs(t, label=BERRY), extra='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>') for t in pitfalls)
        self.tbl(BL_W, self.tr([self.tcb(BL_W[0], LAV, left), self.tcb(BL_W[1], None, "<w:p/>"),
                                self.tcb(BL_W[2], BERRY_TINT, right)]))
        del badge

    def steps(self, title, items):
        cells = []
        for i, s in enumerate(items):
            cells.append(self.tcb(THIRDS[i], "FFFFFF",
                                  P(V.run(str(i + 1) + "  ", True, color=LILAC, size=32, serif=True) + self.runs(s))))
        head = self.tr([self.tcb(CONTENT_W, "FFFFFF", P(V.run(title, True, color=PLUM, size=21, serif=True), style="Heading2"), span=3)])
        self.tbl(THIRDS, head + self.tr(cells), outer=None, vlines=LINE)

    def workup(self, cols, footer):
        rows = [self.tr([self.tcb(THIRDS[i], "FFFFFF", P(V.run(label, True, color=PLUM, size=21, serif=True), style="Heading2")
                                  + "".join(P(self.runs(t)) for t in body))
                         for i, (label, body) in enumerate(cols)])]
        rows.append(self.tr([self.tcb(CONTENT_W, GREY_ROW, P(self.runs(footer)), span=3,
                                      borders={"top": (4, LINE)})]))
        self.tbl(THIRDS, "".join(rows), vlines=LINE, outer=LINE)


def chest_pain(final=True):
    d = Doc("2.1 Chest Pain", "Schulich EM Clerkship Primer  ·  2.1 Chest Pain  ·  sample page, not yet reviewed")
    d.header_tab("2.1", "Cardio­respiratory", "Chest Pain",
                 "CTAS 2 with cardiac features   ·   Written by [[student name]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month 2027]]")
    d.bottom_line("It's ACS, PE or dissection until proven otherwise: ECG in 10 minutes, "
                  "check the six can't-miss causes, and let the HEART score decide who goes home.",
                  ["A normal first ECG or troponin does **not** rule out ACS",
                   "Chest wall tenderness does **not** rule out ACS"])
    d.steps("First 10 minutes", ["**ECG within 10 minutes**, and show it to your staff",
                                 "Monitor, IV, vitals; **BP in both arms** if the pain goes to the back",
                                 "Get your staff now for **low BP or SpO~2~, ST elevation, a new murmur**"])
    d.cant_miss([
        ["ACS", "Pressure, sweating; ECG may be normal", "ASA, serial ECG + troponin, STEMI pathway"],
        ["Pulmonary embolism", "Pleuritic pain, breathless, clot risks", "Wells/PERC, D-dimer or CT, anticoagulate"],
        ["Aortic dissection", "Tearing pain to back, arm BP difference", "CT aorta, vascular surgery, lower HR first"],
        ["Tension pneumothorax", "Low BP, absent breath sounds, trauma", "Needle decompression, then chest tube"],
        ["Tamponade", "Low BP, raised JVP, quiet heart sounds", "POCUS, fluids, pericardiocentesis"],
        ["Esophageal rupture", "Pain after vomiting, crackling under skin", "Nothing by mouth, antibiotics, surgery"]],
        "%%Also common%%   Cardiac: pericarditis   ·   Lung: pneumonia, pneumothorax   ·   GI: reflux, biliary colic   ·   Other: chest wall, panic (last)")
    d.workup([("History", ["%%Pain%%  **exertional or pleuritic?** Onset, radiation",
                           "%%With it%%  breathless, sweaty, syncope",
                           "%%Risks%%  **cardiac and clot risk factors**, cocaine"]),
              ("Exam", ["%%Vitals%%  **BP in both arms**, SpO~2~",
                        "%%Heart%%  new murmur, rub, muffled sounds, JVP",
                        "%%Lungs%%  equal breath sounds, crackles"]),
              ("Tests", ["%%Bedside%%  **ECG**, repeat if pain changes; POCUS",
                         "%%Labs%%  **high-sensitivity troponin** per local protocol; CBC, lytes; D-dimer only if PE risk is low",
                         "%%Imaging%%  chest X-ray; **CT if PE or dissection likely**"])],
             f"%%Decision rules%%   {{{{HEART|{V.HEART}}}}} who can go home   ·   {{{{PERC|{V.PERC}}}}} skip PE testing   ·   "
             f"{{{{Wells|{V.WELLS}}}}} PE probability   ·   {{{{ADD-RS|{V.ADDRS}}}}} dissection risk")
    d.disposition("HEART score",
                  [("0–3  low", "Home if serial troponins are negative"),
                   ("4–6  moderate", "Observe, repeat troponin, ask your staff"),
                   ("7–10  high", "Admit and call cardiology")],
                  ["- **Normal ECG** and the pain has settled", "- Follow-up with family doctor or chest pain clinic"],
                  ["- **STEMI, NSTEMI** or a rising troponin", "- PE with RV strain or hypoxia; **any dissection**"])
    d.columns([("Present it to your staff", PLUM, ["%%Who%%  58-year-old man, smoker with diabetes",
                                                   "%%Story%%  2 h central pressure to left arm, sweating",
                                                   "%%Findings%%  stable vitals; ST elevation in II, III, aVF",
                                                   "%%I think%%  **inferior STEMI**",
                                                   "%%I'd like to%%  STEMI pathway, ASA, right-sided leads"]),
               ("At our sites", PLUM, ["%%STEMI pathway%%  [[who to call at each site]]",
                                       "%%Troponin%%  [[local timing]]",
                                       "%%POCUS%%  [[where it is, who can scan]]",
                                       "%%Follow-up%%  [[how to book chest pain clinic]]"])], HALVES)
    d.note("Further reading:  {{LITFL ECG Library|https://litfl.com/ecg-library/}}   ·   "
           "{{CRACKCast, Rosen's chest pain chapter|https://canadiem.org/crackcast/}}   ·   {{EM Cases|https://emergencymedicinecases.com/}}")
    return d


def blank():
    d = Doc("Primer Page Template", "Schulich EM Clerkship Primer  ·  [topic number and name]  ·  page template v4")
    d.note("%%How to use%%   File > Make a copy, replace the grey text, keep it to one page, then delete this line. "
           "**Bold only the key fact in each line.**", after=100)
    d.header_tab("[[0.0]]", "[[Section]]", "[[Topic name]]",
                 "[[CTAS level and modifier]]   ·   Written by [[name, class year]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month YYYY]]")
    d.bottom_line("[[Two sentences a clerk should remember if they read nothing else: the danger, the first move, the decision tool.]]",
                  ["[[Common trap 1]]", "[[Common trap 2]]"])
    d.steps("First 10 minutes", ["[[First test or action, with its time target]]",
                                 "[[Monitoring, access, vitals, any special check]]",
                                 "[[Findings that mean: get your staff now]]"])
    d.cant_miss([["[[Diagnosis]]", "[[The clue that should make a clerk think of it]]", "[[First steps and who to call]]"]]
                + [["[[Diagnosis]]", "[[Clue]]", "[[First steps]]"]] * 3,
                "%%Also common%%   [[Group]]: [[2–3 causes]]   ·   [[Group]]: [[2–3 causes]]   ·   [[Group]]: [[2–3 causes]]")
    d.workup([("History", ["%%[[Main symptom]]%%  [[the feature that separates the causes]]",
                           "%%With it%%  [[associated symptoms]]", "%%Risks%%  [[risk factors, red flags]]"]),
              ("Exam", ["%%Vitals%%  [[which ones, any special technique]]",
                        "%%[[System]]%%  [[findings that change management]]", "%%[[System]]%%  [[findings that change management]]"]),
              ("Tests", ["%%Bedside%%  [[ECG, POCUS, glucose, urine]]",
                         "%%Labs%%  [[which ones, when to add the rest]]", "%%Imaging%%  [[first imaging, what to escalate to]]"])],
             "%%Decision rules%%   [[rule, linked]] [[what it decides]]   ·   [[rule, linked]] [[what it decides]]")
    d.disposition("[[Score or rule]]",
                  [("[[Low]]", "[[What to do]]"), ("[[Medium]]", "[[What to do]]"), ("[[High]]", "[[What to do]]")],
                  ["- [[Criterion]]", "- [[Follow-up plan]]"], ["- [[Criterion]]", "- [[When to ask your staff]]"])
    d.columns([("Present it to your staff", PLUM, ["%%Who%%  [[age, sex, key history]]", "%%Story%%  [[main symptom, timing, key features]]",
                                                   "%%Findings%%  [[vitals, exam, first results]]", "%%I think%%  [[most likely and most dangerous]]",
                                                   "%%I'd like to%%  [[your plan, as a suggestion]]"]),
               ("At our sites", PLUM, ["%%[[Workflow]]%%  [[who to call, by site]]", "%%[[Workflow]]%%  [[order set or protocol]]",
                                       "%%[[Workflow]]%%  [[where the equipment is]]"])], HALVES)
    d.note("Further reading:  [[2–3 sources, linked, most useful first]]")
    return d


def contents():
    d = Doc("Primer Contents", "Schulich EM Clerkship Primer  ·  contents, draft outline")
    d.header_tab("EM", "Clerkship primer", "Contents", "Draft outline for the team to edit   ·   one page per topic   ·   numbers match each page's tab")
    for i in range(0, len(V.CONTENTS), 2):
        d.columns([(f"{n}  {s}", PLUM, [f"%%{n}.{k}%%   {t}" for k, t in enumerate(ts, 1)]) for n, s, ts in V.CONTENTS[i:i + 2]], HALVES)
    return d


def build(out, head, body, suffix=""):
    set_fonts(head, body)
    os.makedirs(out, exist_ok=True)
    blank().save(os.path.join(out, f"Schulich EM Primer - Page Template{suffix}.docx"))
    chest_pain().save(os.path.join(out, f"Schulich EM Primer - 2.1 Chest Pain (example){suffix}.docx"))
    contents().save(os.path.join(out, f"Schulich EM Primer - Contents (draft){suffix}.docx"))


if __name__ == "__main__":
    build(sys.argv[1], "Roboto Slab", "Open Sans")
    build(sys.argv[2], "Noto Serif", "Noto Sans")
    print("built")

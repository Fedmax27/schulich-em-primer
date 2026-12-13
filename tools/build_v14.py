"""v14: the same seven steps as v13, made calmer and easier to follow (Max, 13 Dec: "very stylish but extreme").
- One font for everything (Open Sans; Noto Sans in the previews). No serif, no italics, no grey clue text.
- Bold only for headings. Body text is plain; can't-miss causes are berry text, not bold.
- Plain punctuation: no middle dots, semicolons or bracketed clues. One fact per line, bulleted.
- Every step is its own box, heading on top, colour-coded by section:
  stronger lavender to start, lavender for the workup, berry for the can't-miss causes, graded lavender for disposition.
- Less information: shorter differential lists, each decision rule linked where it is used, fewer "At our sites" lines.
Builds the page template and the 2.1 chest pain sample.
Usage: python3 build_v14.py OUT_DIR PREVIEW_DIR"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V  # noqa: E402
import build_v9 as N  # noqa: E402
from build_v8 import P, CONTENT_W, PLUM, PURPLE, LILAC, LAV, LAV_MID, LINE, BERRY, BERRY_TINT, BERRY_LINE, MUTED  # noqa: E402

INK = "33303A"
BODY = 17                      # 8.5 pt body text
HEAD = 20                      # 10 pt step headings
GAP = 200                      # white gap between side-by-side boxes
HALF = (CONTENT_W - GAP) // 2
PAIR = [HALF, GAP, CONTENT_W - GAP - HALF]
TAB_W = [1150, CONTENT_W - 1150]
DX_W = [1300, 5300, CONTENT_W - 1300 - 5300]   # system | can't miss | also consider
MX_W = [2350, CONTENT_W - 2350]                # cause | what to do
W3 = [3456, 3456, 3456]
BERRY_SOFT = "FBF3F6"
BULLET = '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'
TOKEN = re.compile(r"(%%.+?%%|@@.+?@@|\[\[.+?\]\]|\{\{.+?\|.+?\}\}|~.+?~)")


def set_font(font):
    """One typeface for the whole page."""
    V.SERIF = V.SANS = font
    rf = f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:eastAsia="{font}" w:cs="{font}"/>'
    V.STYLES = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {V.NS}>'
                f'<w:docDefaults><w:rPrDefault><w:rPr>{rf}'
                f'<w:color w:val="{INK}"/><w:sz w:val="{BODY}"/><w:szCs w:val="{BODY}"/><w:lang w:val="en-CA"/></w:rPr></w:rPrDefault>'
                '<w:pPrDefault><w:pPr><w:spacing w:after="20" w:line="245" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
                '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
                '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
                f'<w:pPr><w:spacing w:before="0" w:after="20"/></w:pPr><w:rPr><w:b/><w:bCs/><w:color w:val="{PLUM}"/><w:sz w:val="40"/><w:szCs w:val="40"/></w:rPr></w:style>'
                '<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
                f'<w:pPr><w:spacing w:after="0"/></w:pPr><w:rPr><w:color w:val="{MUTED}"/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr></w:style>'
                '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
                '<w:uiPriority w:val="9"/><w:unhideWhenUsed/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="24"/><w:outlineLvl w:val="1"/></w:pPr>'
                f'<w:rPr><w:b/><w:bCs/><w:color w:val="{PLUM}"/><w:sz w:val="{HEAD}"/><w:szCs w:val="{HEAD}"/></w:rPr></w:style>'
                '<w:style w:type="paragraph" w:customStyle="1" w:styleId="BoxText"><w:name w:val="Box Text"/><w:basedOn w:val="Normal"/><w:qFormat/>'
                '<w:pPr><w:spacing w:before="0" w:after="14" w:line="245" w:lineRule="auto"/></w:pPr></w:style>'
                f'<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="{PURPLE}"/><w:u w:val="single"/></w:rPr></w:style>'
                '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/>'
                '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
                '</w:styles>')
    V.NUMBERING = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering {V.NS}>'
                   '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/>'
                   '<w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="230" w:hanging="190"/></w:pPr>'
                   f'<w:rPr>{rf}<w:color w:val="{LILAC}"/></w:rPr></w:lvl></w:abstractNum>'
                   '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>')


class Doc(N.Doc):
    def runs(self, text, color=None, label=BERRY, size=None, bold=False):
        """Markup: %%x%% = berry (danger), @@x@@ = purple (local), [[x]] = placeholder, {{text|url}} = link, ~x~ = subscript.
        A placeholder is grey in body text and takes the colour of a label, heading or tile it sits in."""
        ph = color if color and color not in (INK, MUTED) else MUTED
        out = []
        for tok in TOKEN.split(text):
            if not tok:
                continue
            if tok.startswith("%%"):
                out.append(self.runs(tok[2:-2], label, label, size, bold))
            elif tok.startswith("@@"):
                out.append(self.runs(tok[2:-2], PURPLE, PURPLE, size, bold))
            elif tok.startswith("[["):
                out.append(V.run("[" + tok[2:-2] + "]", bold, color=ph, size=size))
            elif tok.startswith("{{"):
                lab, url = tok[2:-2].split("|", 1)
                rid = f"rId{20 + len(self.links)}"
                self.links.append((rid, url))
                out.append(f'<w:hyperlink r:id="{rid}" w:history="1">{V.run(lab, bold, link=True, size=size)}</w:hyperlink>')
            elif tok.startswith("~"):
                out.append(V.run(tok[1:-1], bold, color=color, size=size, sub=True))
            else:
                out.append(V.run(tok, bold, color=color, size=size))
        return "".join(out)

    def tbl(self, widths, rows_xml, divider=None, outer=None, vlines=None, spacer=110):
        super().tbl(widths, rows_xml, divider, outer, vlines, spacer)
        i = max(k for k, x in enumerate(self.parts) if x.startswith("<w:tbl>"))
        self.parts[i] = self.parts[i].replace('<w:top w:w="60" w:type="dxa"/>', '<w:top w:w="45" w:type="dxa"/>', 1) \
                                     .replace('<w:bottom w:w="60" w:type="dxa"/>', '<w:bottom w:w="45" w:type="dxa"/>', 1)

    @staticmethod
    def cell(width, fill, inner, span=1, borders=None, valign=None, mar=None):
        x = N.Doc.tcb(width, fill, inner, borders=borders, span=span, valign=valign)
        if mar is not None:
            x = x.replace("</w:tcPr>", f'<w:tcMar><w:left w:w="{mar}" w:type="dxa"/><w:right w:w="{mar}" w:type="dxa"/></w:tcMar></w:tcPr>', 1)
        return x

    def heading(self, text, color=PLUM):
        return P(self.runs(text, color, color, HEAD, True), style="Heading2")

    def lines(self, items, bullets=True):
        return "".join(P(self.runs(t), extra=BULLET if bullets else "") for t in items)

    # ---------- blocks, top to bottom ----------
    def header(self, num, title, line1, line2):
        tab = P(V.run(num, True, color="FFFFFF", size=36), style="Normal", extra='<w:spacing w:after="0"/><w:jc w:val="center"/>')
        right = P(self.runs(title, PLUM, PLUM, 40, True), style="Title") + P(self.runs(line1, MUTED), style="Subtitle") + P(self.runs(line2, MUTED), style="Subtitle")
        self.tbl(TAB_W, self.tr([self.cell(TAB_W[0], PLUM, tab, valign="center"),
                                 self.cell(TAB_W[1], "FFFFFF", right, valign="center", mar=260)]), spacer=110)

    def bottom_line(self, text):
        inner = P(self.runs("The bottom line   ", PLUM, PLUM, HEAD, True) + self.runs(text, size=18))
        self.tbl([CONTENT_W], self.tr([self.cell(CONTENT_W, LAV_MID, inner)]), spacer=110)

    def box(self, title, items, fill=LAV, color=PLUM, bullets=True):
        self.tbl([CONTENT_W], self.tr([self.cell(CONTENT_W, fill, self.heading(title, color) + self.lines(items, bullets))]), spacer=110)

    def pair(self, left, right, fill=LAV):
        (lt, li), (rt, ri) = left, right
        cells = [self.cell(PAIR[0], fill, self.heading(lt) + self.lines(li)),
                 self.cell(PAIR[1], "FFFFFF", "<w:p/>", mar=0),
                 self.cell(PAIR[2], fill, self.heading(rt) + self.lines(ri))]
        self.tbl(PAIR, self.tr(cells), spacer=110)

    def differential(self, title, legend, rows):
        """rows = [(system, [can't-miss lines], also-consider text)]. The can't-miss column is berry."""
        plain = self.runs(legend, MUTED, size=BODY).replace("<w:rPr>", '<w:rPr><w:b w:val="0"/><w:bCs w:val="0"/>')
        head = self.tr([self.cell(CONTENT_W, "FFFFFF", P(self.runs(title, PLUM, PLUM, HEAD, True) + plain, style="Heading2"), span=3)])
        body = "".join(self.tr([self.cell(DX_W[0], "FFFFFF", P(self.runs(system, PLUM))),
                                self.cell(DX_W[1], BERRY_SOFT, "".join(P(self.runs(t)) for t in cant) or P(" ")),
                                self.cell(DX_W[2], "FFFFFF", P(self.runs(also)))]) for system, cant, also in rows)
        self.tbl(DX_W, head + body, divider=LINE, outer=LINE, spacer=110)

    def tests(self, title, left, right):
        w = [CONTENT_W // 2, CONTENT_W - CONTENT_W // 2]
        blank = P(self.runs(" ", size=HEAD, bold=True), style="Heading2")   # lines the right column up with the left
        self.tbl(w, self.tr([self.cell(w[0], LAV, self.heading(title) + self.lines(left)),
                             self.cell(w[1], LAV, blank + self.lines(right))]), spacer=110)

    def management(self, title, rows, notes):
        head = self.tr([self.cell(CONTENT_W, BERRY_TINT, self.heading(title, BERRY), span=2)])
        body = "".join(self.tr([self.cell(MX_W[0], BERRY_TINT, P(self.runs(cause, BERRY))),
                                self.cell(MX_W[1], "FFFFFF", P(self.runs(todo)))]) for cause, todo in rows)
        foot = self.tr([self.cell(CONTENT_W, BERRY_TINT, self.lines(notes, bullets=False), span=2)])
        self.tbl(MX_W, head + body + foot, divider=BERRY_LINE, outer=BERRY_LINE, spacer=110)

    def disposition(self, title, tiles, notes):
        head = self.tr([self.cell(CONTENT_W, "FFFFFF", self.heading(title), span=3)])
        styles = [(LAV, PLUM, INK), (LAV_MID, PLUM, INK), (PLUM, "FFFFFF", "FFFFFF")]
        cells = [self.cell(w, fill, P(self.runs(h, hc, hc, bold=True)) + P(self.runs(b, bc, bc)))
                 for (fill, hc, bc), (h, b), w in zip(styles, tiles, W3)]
        foot = self.tr([self.cell(CONTENT_W, "FFFFFF", self.lines(notes, bullets=False), span=3)])
        self.tbl(W3, head + self.tr(cells) + foot, outer=LINE, spacer=60)


def chest_pain():
    d = Doc("2.1 Chest Pain", "Schulich EM Clerkship Primer    2.1 Chest Pain, sample page, not reviewed    More reading on LITFL, CRACKCast and EM Cases")
    d.header("2.1", "Chest Pain", "Cardiorespiratory, CTAS 2 with cardiac features",
             "Written by [[student name]], reviewed by [[faculty reviewer]], updated [[month 2027]]")
    d.bottom_line("Think of ACS, PE and aortic dissection first. The HEART score decides who can go home.")
    d.box("1   First 10 minutes", [
        "ECG within 10 minutes",
        "Monitor, IV and a full set of vitals",
        "Get your staff now for low BP, low oxygen, ST elevation or a new murmur"], fill=LAV_MID)
    d.pair(("2   History", [
        "Is the pain exertional or pleuritic?",
        "Sudden onset points to dissection, PE, pneumothorax",
        "Sweating, fainting, breathlessness or nausea",
        "Cardiac and clot risk factors, cocaine use"]),
        ("3   Exam", [
            "BP in both arms and all pulses",
            "New murmur, rub, muffled heart sounds, high JVP",
            "Breath sounds, crackles, a swollen calf",
            "%%Watch out:%% a tender chest wall does not rule out ACS"]))
    d.differential("4   Differential by system", "      %%Can't-miss causes in red%%, other causes on the right", [
        ("Cardiac", ["%%ACS:%% exertional pressure, sweating", "%%Tamponade:%% low BP, raised JVP, muffled heart sounds"],
         "Pericarditis, myocarditis, stable angina"),
        ("Vascular", ["%%Aortic dissection:%% tearing back pain, unequal arm BPs",
                      "%%Pulmonary embolism:%% pleuritic pain, breathless, clot risks"], ""),
        ("Lungs", ["%%Tension pneumothorax:%% low BP, absent breath sounds"], "Pneumonia, simple pneumothorax"),
        ("GI", ["%%Esophageal rupture:%% pain after vomiting"], "Reflux, biliary colic, pancreatitis"),
        ("Other", [], "Costochondritis, shingles, panic attack"),
    ])
    d.tests("5   Tests",
            ["ECG, repeated if the pain changes",
             "High-sensitivity troponin, repeated",
             "CBC, electrolytes, creatinine, and lipase if epigastric",
             "POCUS for pericardial effusion or RV strain"],
            ["Chest X-ray for everyone",
             f"For PE, {{{{Wells|{V.WELLS}}}}} and {{{{PERC|{V.PERC}}}}} pick no test, D-dimer or CT",
             f"CT aorta if you suspect dissection, guided by {{{{ADD-RS|{V.ADDRS}}}}}",
             "@@At our sites:@@ [[troponin timing]], [[who does POCUS]]"])
    d.management("6   Management of the can't-miss causes", [
        ("ACS", "Aspirin. Nitro unless low BP, RV infarct or a PDE-5 inhibitor. STEMI goes to the cath lab."),
        ("Pulmonary embolism", "Anticoagulate. Thrombolysis if unstable."),
        ("Aortic dissection", "Beta-blocker to heart rate under 60, then systolic BP under 120. Call vascular surgery."),
        ("Tension pneumothorax", "Needle or finger decompression, then a chest tube."),
        ("Tamponade", "IV fluids and pericardiocentesis. Call cardiology."),
        ("Esophageal rupture", "Nothing by mouth and IV antibiotics. Call thoracic surgery.")],
        ["%%Watch out:%% with tearing or back pain, rule out dissection before giving aspirin or heparin",
         "@@At our sites:@@ STEMI pathway [[who to call at each site]]"])
    d.disposition(f"7   Disposition by {{{{HEART score|{V.HEART}}}}}",
                  [("Low risk, score 0 to 3", "Home if repeat troponins are negative"),
                   ("Moderate risk, score 4 to 6", "Observe, repeat troponin, ask staff"),
                   ("High risk, score 7 to 10", "Admit and call cardiology")],
                  ["%%Always admit:%% confirmed ACS, PE with RV strain or low oxygen, aortic dissection",
                   "@@At our sites:@@ chest pain clinic [[how to book]]"])
    return d


def blank():
    d = Doc("Primer Page Template", "Schulich EM Clerkship Primer    [topic number and name]    page template v14    More reading on [2 or 3 sources]")
    d.note("@@How to use:@@ in Google Docs choose File, then Make a copy. Replace the grey text and delete this line. "
           "Keep the steps in order so the page reads like a shift. Write one fact per line in plain words, with bold only for headings. "
           "Group the differential to suit the topic, by system, location, mechanism or age.", after=100)
    d.header("0.0", "[[Topic name]]", "[[Section]], [[CTAS level and modifier]]",
             "Written by [[name, class year]], reviewed by [[faculty reviewer]], updated [[month YYYY]]")
    d.bottom_line("[[The dangers to rule out first, and the score or rule that decides who goes home]]")
    d.box("1   First 10 minutes", [
        "[[First test, with its time target]]",
        "[[Monitoring and access]]",
        "Get your staff now for [[the findings that cannot wait]]"], fill=LAV_MID)
    d.pair(("2   History", [
        "[[The question that splits the causes]]",
        "[[A feature that points to an emergent cause]]",
        "[[Associated symptoms]]",
        "[[Risk factors]]"]),
        ("3   Exam", [
            "[[Vitals and any special check]]",
            "[[Findings that change management]]",
            "[[Findings that change management]]",
            "%%Watch out:%% [[one exam trap]]"]))
    d.differential("4   Differential by [[system, location, mechanism or age]]", "      %%Can't-miss causes in red%%, other causes on the right", [
        ("[[Group]]", ["%%[[Emergent cause]]:%% [[the clue that points to it]]", "%%[[Emergent cause]]:%% [[its clue]]"], "[[Other causes]]"),
        ("[[Group]]", ["%%[[Emergent cause]]:%% [[its clue]]"], "[[Other causes]]"),
        ("[[Group]]", [], "[[Other causes]]"),
        ("[[Group]]", [], "[[Other causes]]"),
    ])
    d.tests("5   Tests",
            ["[[First test, and when to repeat it]]",
             "[[Labs]]",
             "[[Labs to add only in some patients]]",
             "[[Bedside tests such as POCUS or urine]]"],
            ["[[First imaging]]",
             "[[What to escalate to, with its decision rule linked]]",
             "[[A second rule, linked where it is used]]",
             "@@At our sites:@@ [[local protocol, who does POCUS]]"])
    d.management("6   Management of the can't-miss causes",
                 [("[[Emergent cause]]", "[[First steps in short sentences. Drugs, targets, procedures, who to call.]]")] * 4,
                 ["%%Watch out:%% [[the trap that changes management, such as ruling out X before giving Y]]",
                  "@@At our sites:@@ [[pathway or who to call]]"])
    d.disposition("7   Disposition by [[score or rule, linked]]",
                  [("[[Low risk]]", "[[What to do]]"), ("[[Moderate risk]]", "[[What to do]]"), ("[[High risk]]", "[[What to do]]")],
                  ["%%Always admit:%% [[the diagnoses that never go home]]",
                   "@@At our sites:@@ [[follow-up clinic and how to book it]]"])
    return d


def build(out, font):
    set_font(font)
    os.makedirs(out, exist_ok=True)
    blank().save(os.path.join(out, "Schulich EM Primer - Page Template.docx"))
    chest_pain().save(os.path.join(out, "Schulich EM Primer - 2.1 Chest Pain (example).docx"))


if __name__ == "__main__":
    build(sys.argv[1], "Open Sans")
    build(sys.argv[2], "Noto Sans")
    print("built")

"""v8: one colour family (plum to lavender) + one related berry accent; Noto Serif headings, Noto Sans body.
Same structure as v7 (banner, can't-miss table, workup columns, disposition with a risk strip, present/sites).
Usage: python3 build_v8.py OUT_DIR"""
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

SANS, SERIF = "Noto Sans", "Noto Serif"
# palette: one family + one accent
INK = "2B2633"        # body text
MUTED = "8C8597"      # notes, placeholders
PLUM = "4B2E83"       # banner, titles (near Western purple)
PURPLE = "6B54A6"     # labels, links
LILAC = "A99BD3"      # title number
LAV = "F1EDF8"        # box fill
LAV_MID = "D9CFF0"    # moderate tile
LINE = "DCD3EE"       # dividers and outlines
BERRY = "9B2D55"      # can't-miss accent
BERRY_TINT = "F7E8EE"
BERRY_LINE = "EDD0DB"
GREY_ROW = "F5F3F8"

CONTENT_W = 10368
THIRDS = [3456, 3456, 3456]
HALVES = [5184, 5184]
CM = [2500, 4068, 3800]
W4 = [1700, 2889, 2889, 2890]

NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
TOKEN = re.compile(r"(\*\*.+?\*\*|%%.+?%%|\[\[.+?\]\]|\{\{.+?\|.+?\}\}|~.+?~)")


def run(text, bold=False, italic=False, color=None, size=None, sub=False, link=False, serif=False):
    rpr = ('<w:rStyle w:val="Hyperlink"/>' if link else "") \
        + (f'<w:rFonts w:ascii="{SERIF}" w:hAnsi="{SERIF}" w:cs="{SERIF}"/>' if serif else "") \
        + ("<w:b/><w:bCs/>" if bold else "") + ("<w:i/><w:iCs/>" if italic else "") \
        + (f'<w:color w:val="{color}"/>' if color else "") \
        + (f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>' if size else "") \
        + ('<w:vertAlign w:val="subscript"/>' if sub else "")
    return f'<w:r>{"<w:rPr>" + rpr + "</w:rPr>" if rpr else ""}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def P(inner, style="BoxText", extra=""):
    return f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{extra}</w:pPr>{inner}</w:p>'


class Doc:
    def __init__(self, title, footer):
        self.title, self.footer, self.parts, self.links = title, footer, [], []

    def runs(self, text, bold=False, color=None, size=None, label=PURPLE, ph=MUTED, serif=False):
        """**key fact** = bold; %%label%% = text in the label colour; [[x]] = grey placeholder; {{text|url}} = link."""
        out = []
        for tok in TOKEN.split(text):
            if not tok:
                continue
            if tok.startswith("**"):
                out.append(self.runs(tok[2:-2], True, color, size, label, ph, serif))
            elif tok.startswith("%%"):
                out.append(self.runs(tok[2:-2], bold, color or label, size, label, ph, serif))
            elif tok.startswith("[["):
                out.append(run("[" + tok[2:-2] + "]", bold, True, ph, size, serif=serif))
            elif tok.startswith("{{"):
                lab, url = tok[2:-2].split("|", 1)
                rid = f"rId{20 + len(self.links)}"
                self.links.append((rid, url))
                out.append(f'<w:hyperlink r:id="{rid}" w:history="1">{run(lab, bold, link=True, size=size)}</w:hyperlink>')
            elif tok.startswith("~"):
                out.append(run(tok[1:-1], bold, color=color, size=size, sub=True, serif=serif))
            else:
                out.append(run(tok, bold, color=color, size=size, serif=serif))
        return "".join(out)

    def lines(self, ink, paras):
        x = []
        for t in paras:
            if t.startswith("## "):
                x.append(P(self.runs(t[3:], True, ink, 19, serif=True), extra='<w:keepNext/><w:spacing w:after="40"/>'))
            elif t.startswith("^ "):
                x.append(P(run(t[2:], True, color=ink, size=15)))
            elif t.startswith("- "):
                x.append(P(self.runs(t[2:], label=ink), extra='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'))
            else:
                x.append(P(self.runs(t, label=ink)))
        return "".join(x) or "<w:p/>"

    # ---------- table plumbing ----------
    def tbl(self, widths, rows_xml, divider=None, outer=None):
        o = "".join((f'<w:{s} w:val="single" w:sz="6" w:space="0" w:color="{outer}"/>' if outer else f'<w:{s} w:val="nil"/>')
                    for s in ("top", "left", "bottom", "right"))
        ins = (f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{divider}"/><w:insideV w:val="nil"/>'
               if divider else '<w:insideH w:val="nil"/><w:insideV w:val="nil"/>')
        self.parts.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="{CONTENT_W}" w:type="dxa"/><w:tblBorders>{o}{ins}</w:tblBorders>'
            '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="62" w:type="dxa"/><w:left w:w="160" w:type="dxa"/>'
            '<w:bottom w:w="62" w:type="dxa"/><w:right w:w="160" w:type="dxa"/></w:tblCellMar>'
            '<w:tblLook w:val="0000" w:firstRow="0" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="1" w:noVBand="1"/>'
            '</w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>" + rows_xml + "</w:tbl>")
        self.parts.append('<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="120" w:lineRule="exact"/></w:pPr></w:p>')

    @staticmethod
    def tc(width, fill, inner, span=1, mar=None):
        tcpr = f'<w:tcW w:w="{width}" w:type="dxa"/>' + (f'<w:gridSpan w:val="{span}"/>' if span > 1 else "")
        if fill and fill != "FFFFFF":
            tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
        if mar:
            tcpr += f'<w:tcMar><w:top w:w="{mar}" w:type="dxa"/><w:bottom w:w="{mar}" w:type="dxa"/></w:tcMar>'
        return f"<w:tc><w:tcPr>{tcpr}</w:tcPr>{inner}</w:tc>"

    @staticmethod
    def tr(cells):
        return "<w:tr><w:trPr><w:cantSplit/></w:trPr>" + "".join(cells) + "</w:tr>"

    def strip_title(self, text, size=20):
        return P(run(text, True, color="FFFFFF", size=size), style="Heading2")

    # ---------- blocks ----------
    def head(self, num, name, section, triage, meta):
        self.parts.append(P(self.runs(num + "  ", True, LILAC, 48, serif=True) + self.runs(name), style="Title"))
        self.parts.append(P(self.runs(f"%%{section}%%  ·  {triage}"), style="Subtitle"))
        self.parts.append(P(self.runs(meta, color=MUTED, size=15), style="Normal",
                            extra=f'<w:pBdr><w:bottom w:val="single" w:sz="6" w:space="6" w:color="{LINE}"/></w:pBdr><w:spacing w:after="170"/>'))

    def banner(self, title, steps):
        rows = self.tr([self.tc(CONTENT_W, PLUM, self.strip_title(title), span=3, mar=70)])
        cells = [self.tc(THIRDS[i], PLUM, P(run(f"{i + 1}  ", True, color=LILAC, size=22, serif=True)
                                              + self.runs(s, color="FFFFFF", label="FFFFFF", ph="CFC4EC")))
                 for i, s in enumerate(steps)]
        self.tbl(THIRDS, rows + self.tr(cells))

    def cant_miss(self, rows, common, head=("Diagnosis", "Think of it when", "First steps")):
        x = [self.tr([self.tc(CONTENT_W, BERRY, self.strip_title("Can't miss"), span=3, mar=60)]),
             self.tr([self.tc(CM[i], BERRY_TINT, self.lines(BERRY, ["^ " + h])) for i, h in enumerate(head)])]
        for r in rows:
            x.append(self.tr([self.tc(CM[ci], "FFFFFF",
                                      P(run(c, True, color=BERRY)) if ci == 0 and not c.startswith("[[") else self.lines(BERRY, [c]))
                              for ci, c in enumerate(r)]))
        x.append(self.tr([self.tc(CONTENT_W, GREY_ROW, self.lines(PURPLE, [common]), span=3)]))
        self.tbl(CM, "".join(x), divider=BERRY_LINE, outer=BERRY_LINE)

    def columns(self, cols, widths, fill=LAV, footer=None, outer=None):
        rows = [self.tr([self.tc(widths[i], fill, self.lines(ink, ["## " + label] + body))
                         for i, (label, ink, body) in enumerate(cols)])]
        if footer:
            rows.append(self.tr([self.tc(CONTENT_W, fill, self.lines(PURPLE, [footer]), span=len(widths))]))
        self.tbl(widths, "".join(rows), divider=LINE if footer else None, outer=outer)

    def disposition(self, score, tiles, home, admit):
        """Risk strip in one colour family: lighter = lower risk, darker = higher risk."""
        styles = [(LAV, PLUM, INK), (LAV_MID, PLUM, INK), (PLUM, "FFFFFF", "FFFFFF")]
        cells = [self.tc(W4[0], "FFFFFF", P(self.runs(score, True, PLUM, serif=True)) + P(run("decides where they go", color=MUTED, size=15)))]
        for (fill, head_c, body_c), (h, b), w in zip(styles, tiles, W4[1:]):
            cells.append(self.tc(w, fill, P(self.runs(h, True, head_c, ph=MUTED if fill != PLUM else "CFC4EC"))
                                 + P(self.runs(b, color=body_c, label=body_c, ph=MUTED if fill != PLUM else "CFC4EC"))))
        bottom = [self.tc(W4[0] + W4[1], "FFFFFF", self.lines(PURPLE, ["## Home with follow-up if"] + home), span=2),
                  self.tc(W4[2] + W4[3], "FFFFFF", self.lines(BERRY, ["## Consult or admit if"] + admit), span=2)]
        self.tbl(W4, self.tr(cells) + self.tr(bottom), divider=LINE, outer=LINE)

    def note(self, text, after=None):
        self.parts.append(P(self.runs(text, color=MUTED, size=16), style="Normal",
                            extra=f'<w:spacing w:after="{after}"/>' if after is not None else ""))

    # ---------- package ----------
    def save(self, path):
        doc = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {NS}><w:body>{"".join(self.parts)}'
               '<w:sectPr><w:footerReference w:type="default" r:id="rId5"/><w:pgSz w:w="12240" w:h="15840"/>'
               '<w:pgMar w:top="800" w:right="936" w:bottom="760" w:left="936" w:header="500" w:footer="420" w:gutter="0"/>'
               '</w:sectPr></w:body></w:document>')
        rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
                '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
                '<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
                + "".join(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" '
                          f'Target="{escape(url)}" TargetMode="External"/>' for rid, url in self.links) + "</Relationships>")
        fr = f'<w:rPr><w:color w:val="{MUTED}"/><w:sz w:val="15"/></w:rPr>'
        footer = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr {NS}><w:p><w:pPr>'
                  f'<w:tabs><w:tab w:val="right" w:pos="{CONTENT_W}"/></w:tabs><w:spacing w:after="0"/></w:pPr>'
                  f'{run(self.footer, color=MUTED, size=15)}<w:r>{fr}<w:tab/></w:r>'
                  f'<w:r>{fr}<w:fldChar w:fldCharType="begin"/></w:r><w:r>{fr}<w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
                  f'<w:r>{fr}<w:fldChar w:fldCharType="separate"/></w:r><w:r>{fr}<w:t>1</w:t></w:r><w:r>{fr}<w:fldChar w:fldCharType="end"/></w:r>'
                  '</w:p></w:ftr>')
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for name, data in (("[Content_Types].xml", CONTENT_TYPES), ("_rels/.rels", ROOT_RELS),
                               ("docProps/core.xml", CORE.format(title=escape(self.title))), ("docProps/app.xml", APP),
                               ("word/document.xml", doc), ("word/_rels/document.xml.rels", rels),
                               ("word/styles.xml", STYLES), ("word/numbering.xml", NUMBERING),
                               ("word/settings.xml", SETTINGS), ("word/footer1.xml", footer)):
                z.writestr(name, data)


CONTENT_TYPES = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                 '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                 '<Default Extension="xml" ContentType="application/xml"/>'
                 '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                 '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                 '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
                 '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
                 '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
                 '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
                 '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/></Types>')
ROOT_RELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
             '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
             '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/></Relationships>')
CORE = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        '<dc:title>{title}</dc:title><dc:creator>Schulich EM Clerkship Primer</dc:creator>'
        '<dcterms:created xsi:type="dcterms:W3CDTF">2026-12-03T12:00:00Z</dcterms:created></cp:coreProperties>')
APP = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
       '<Application>Microsoft Office Word</Application></Properties>')
SETTINGS = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings {NS}><w:defaultTabStop w:val="720"/>'
            '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>')
SERIF_FONTS = f'<w:rFonts w:ascii="{SERIF}" w:hAnsi="{SERIF}" w:eastAsia="{SERIF}" w:cs="{SERIF}"/>'
STYLES = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {NS}>'
          f'<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="{SANS}" w:hAnsi="{SANS}" w:eastAsia="{SANS}" w:cs="{SANS}"/>'
          f'<w:color w:val="{INK}"/><w:sz w:val="18"/><w:szCs w:val="18"/><w:lang w:val="en-CA"/></w:rPr></w:rPrDefault>'
          '<w:pPrDefault><w:pPr><w:spacing w:after="24" w:line="245" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
          '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
          f'<w:pPr><w:spacing w:before="0" w:after="10"/></w:pPr><w:rPr>{SERIF_FONTS}<w:b/><w:bCs/><w:color w:val="{PLUM}"/><w:sz w:val="46"/><w:szCs w:val="46"/></w:rPr></w:style>'
          '<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
          f'<w:pPr><w:spacing w:after="20"/></w:pPr><w:rPr><w:color w:val="{MUTED}"/><w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr></w:style>'
          '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
          '<w:uiPriority w:val="9"/><w:unhideWhenUsed/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="0"/><w:outlineLvl w:val="1"/></w:pPr>'
          f'<w:rPr>{SERIF_FONTS}<w:b/><w:bCs/><w:color w:val="FFFFFF"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:style>'
          '<w:style w:type="paragraph" w:customStyle="1" w:styleId="BoxText"><w:name w:val="Box Text"/><w:basedOn w:val="Normal"/><w:qFormat/>'
          '<w:pPr><w:spacing w:before="0" w:after="14" w:line="238" w:lineRule="auto"/></w:pPr></w:style>'
          f'<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="{PURPLE}"/><w:u w:val="single"/></w:rPr></w:style>'
          '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/>'
          '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
          '</w:styles>')
NUMBERING = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering {NS}>'
             '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/>'
             '<w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="230" w:hanging="190"/></w:pPr>'
             f'<w:rPr><w:rFonts w:ascii="{SANS}" w:hAnsi="{SANS}"/><w:color w:val="{LILAC}"/></w:rPr></w:lvl></w:abstractNum>'
             '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>')

HEART = "https://www.mdcalc.com/calc/1752/heart-score-major-cardiac-events"
PERC = "https://www.mdcalc.com/calc/347/perc-rule-pulmonary-embolism"
WELLS = "https://www.mdcalc.com/calc/115/wells-criteria-pulmonary-embolism"
ADDRS = "https://www.mdcalc.com/calc/4060/aortic-dissection-detection-risk-score-add-rs"


def chest_pain():
    d = Doc("2.1 Chest Pain", "Schulich EM Clerkship Primer  ·  2.1 Chest Pain  ·  sample page, not yet reviewed")
    d.head("2.1", "Chest Pain", "Cardiorespiratory", "CTAS 2 with cardiac features",
           "Written by [[student name]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month 2027]]")
    d.banner("First 10 minutes", ["**ECG within 10 minutes**, and show it to your staff",
                                  "Monitor, IV, vitals; **BP in both arms** if the pain goes to the back",
                                  "Get your staff now for **low BP or SpO~2~, ST elevation, a new murmur**"])
    d.cant_miss([
        ["ACS", "Pressure, sweating; ECG may be normal", "ASA, serial ECG + troponin, STEMI pathway"],
        ["Pulmonary embolism", "Pleuritic pain, breathless, clot risks", "Wells/PERC, D-dimer or CT, anticoagulate"],
        ["Aortic dissection", "Tearing pain to back, arm BP difference", "CT aorta, vascular surgery, lower HR first"],
        ["Tension pneumothorax", "Low BP, absent breath sounds, trauma", "Needle decompression, then chest tube"],
        ["Tamponade", "Low BP, raised JVP, quiet heart sounds", "POCUS, fluids, pericardiocentesis"],
        ["Esophageal rupture", "Pain after vomiting, crackling under skin", "Nothing by mouth, antibiotics, surgery"]],
        "%%Also common%%   Cardiac: pericarditis, myocarditis   ·   Lung: pneumonia, pneumothorax   ·   "
        "GI: reflux, biliary colic, pancreatitis   ·   Other: costochondritis, shingles, panic (last)")
    d.columns([("History", PLUM, ["%%Pain%%  **exertional or pleuritic?** Onset, radiation",
                                  "%%With it%%  breathless, sweaty, syncope",
                                  "%%Risks%%  **cardiac and clot risk factors**, cocaine"]),
               ("Exam", PLUM, ["%%Vitals%%  **BP in both arms**, SpO~2~",
                               "%%Heart, lungs%%  murmur, rub, JVP, breath sounds",
                               "%%Watch out%%  **chest wall tenderness does not rule out ACS**"]),
               ("Tests", PLUM, ["%%Bedside%%  **ECG**, repeat if pain changes; POCUS",
                                "%%Labs%%  **high-sensitivity troponin** per local protocol; CBC, lytes; D-dimer only if PE risk is low",
                                "%%Imaging%%  chest X-ray; **CT if PE or dissection likely**"])],
              THIRDS,
              footer=(f"%%Decision rules%%   {{{{HEART|{HEART}}}}} who can go home   ·   {{{{PERC|{PERC}}}}} skip PE testing   ·   "
                      f"{{{{Wells|{WELLS}}}}} PE probability   ·   {{{{ADD-RS|{ADDRS}}}}} dissection risk"))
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
    d = Doc("Primer Page Template", "Schulich EM Clerkship Primer  ·  [topic number and name]  ·  page template v3")
    d.note("%%How to use%%   File > Make a copy, name it after your topic, replace the grey text, keep it to one page, then delete this line. "
           "**Bold only the key fact in each line**, so skimming the bold gives the summary.", after=120)
    d.head("[[0.0]]", "[[Topic name]]", "[[Section name]]", "[[CTAS level and modifier]]",
           "Written by [[name, class year]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month YYYY]]")
    d.banner("First 10 minutes", ["[[First test or action, with its time target]]",
                                  "[[Monitoring, access, vitals, any special check]]",
                                  "[[Findings that mean: get your staff now]]"])
    d.cant_miss([["[[Diagnosis]]", "[[The clue that should make a clerk think of it]]", "[[First steps and who to call]]"]]
                + [["[[Diagnosis]]", "[[Clue]]", "[[First steps]]"]] * 3,
                "%%Also common%%   [[Group]]: [[2–3 causes]]   ·   [[Group]]: [[2–3 causes]]   ·   [[Group]]: [[2–3 causes]]")
    d.columns([("History", PLUM, ["%%[[Main symptom]]%%  [[the feature that separates the causes]]",
                                  "%%With it%%  [[associated symptoms]]", "%%Risks%%  [[risk factors, red flags]]"]),
               ("Exam", PLUM, ["%%Vitals%%  [[which ones, any special technique]]",
                               "%%[[System]]%%  [[findings that change management]]", "%%Watch out%%  [[one common trap]]"]),
               ("Tests", PLUM, ["%%Bedside%%  [[ECG, POCUS, glucose, urine]]",
                                "%%Labs%%  [[which ones, when to add the rest]]", "%%Imaging%%  [[first imaging, what to escalate to]]"])],
              THIRDS, footer="%%Decision rules%%   [[rule, linked]] [[what it decides]]   ·   [[rule, linked]] [[what it decides]]")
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


CONTENTS = [
    ("1", "Working in the ED", ["Your first shift", "Presenting to your staff", "Notes and consults", "Our sites"]),
    ("2", "Cardiorespiratory", ["Chest pain", "Shortness of breath", "Syncope", "Palpitations"]),
    ("3", "Abdomen and GU", ["Abdominal pain", "GI bleed", "Vomiting and diarrhea", "Flank pain"]),
    ("4", "Neuro", ["Headache", "Weakness and stroke", "Seizure", "Dizziness", "Altered mental status"]),
    ("5", "Trauma and MSK", ["Trauma primary survey", "Head and C-spine injury", "Limb injuries", "Back pain"]),
    ("6", "Paediatrics", ["Fever in young infants", "Croup, bronchiolitis, asthma", "Dehydration"]),
    ("7", "Other emergencies", ["Sepsis", "Poisoning and overdose", "Allergic reactions", "Eye and ENT"]),
    ("8", "Quick reference", ["ECG basics", "Decision rules", "Common ED medications"]),
]


def contents():
    d = Doc("Primer Contents", "Schulich EM Clerkship Primer  ·  contents, draft outline")
    d.parts.append(P(run("Schulich EM Clerkship Primer", True, color=PLUM, size=44, serif=True), style="Title"))
    d.parts.append(P(d.runs("%%Contents%%  ·  draft outline for the team to edit; one page per topic"), style="Subtitle",
                     extra=f'<w:pBdr><w:bottom w:val="single" w:sz="6" w:space="8" w:color="{LINE}"/></w:pBdr><w:spacing w:after="200"/>'))
    for i in range(0, len(CONTENTS), 2):
        d.columns([(f"{n}  {s}", PLUM, [f"%%{n}.{k}%%   {t}" for k, t in enumerate(ts, 1)]) for n, s, ts in CONTENTS[i:i + 2]], HALVES)
    d.note("Numbers match each page's title and footer, so the PDF and the website line up. Add or merge topics as the team decides.")
    return d


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    blank().save(os.path.join(out, "Schulich EM Primer - Page Template.docx"))
    chest_pain().save(os.path.join(out, "Schulich EM Primer - 2.1 Chest Pain (example).docx"))
    contents().save(os.path.join(out, "Schulich EM Primer - Contents (draft).docx"))
    print("built")

"""v13: the page runs top to bottom in the order you see the patient, as numbered steps.
Bottom line -> 1 First 10 minutes -> 2 History | 3 Exam -> 4 Differential -> 5 Tests -> 6 Management -> 7 Disposition.
Local (Schulich) items sit inside the step that uses them; no separate block at the end.
Usage: python3 build_v13.py OUT_DIR PREVIEW_DIR"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V  # noqa: E402
import build_v11 as E  # noqa: E402
import build_v12 as T  # noqa: E402
from build_v8 import (P, CONTENT_W, PLUM, LILAC, LAV, LAV_MID, LINE, BERRY, BERRY_TINT, BERRY_LINE,  # noqa: E402
                      GREY_ROW, MUTED, HALVES, W4)

INK = E.INK


def step(n, title, size=21):
    return V.run(f"{n}  ", True, color=LILAC, size=size + 4, serif=True) + V.run(title, True, color=PLUM, size=size, serif=True)


class Doc(T.Doc):
    def opener(self, summary, first10):
        inner = (P(V.run("The bottom line   ", True, color=PLUM, size=19, serif=True) + self.runs(summary, True, INK),
                   extra='<w:spacing w:after="50"/>')
                 + P(step(1, "First 10 minutes   ", 19) + self.runs(first10)))
        self.tbl([CONTENT_W], self.tr([self.tcb(CONTENT_W, LAV, inner)]), spacer=60)

    def hx_exam(self, hx, ex):
        cells = [self.tcb(HALVES[0], "FFFFFF", P(step(2, "History"), extra='<w:keepNext/><w:spacing w:after="40"/>') + "".join(P(self.runs(t)) for t in hx)),
                 self.tcb(HALVES[1], "FFFFFF", P(step(3, "Exam"), extra='<w:keepNext/><w:spacing w:after="40"/>') + "".join(P(self.runs(t, label=BERRY)) for t in ex))]
        self.tbl(HALVES, self.tr(cells), vlines=LINE, spacer=60)

    def differential(self, legend, rows):
        head = self.tr([self.tcb(CONTENT_W, "FFFFFF", P(step(4, "Differential   ") + self.runs(legend, label=BERRY),
                                                        extra='<w:keepNext/><w:spacing w:after="30"/>'), span=2)])
        body = "".join(self.tr([self.tcb(T.DX_W[0], GREY_ROW, P(V.run(g, True, color=PLUM, size=17))),
                                self.tcb(T.DX_W[1], "FFFFFF", P(self.runs(t, label=BERRY)))]) for g, t in rows)
        self.tbl(T.DX_W, head + body, divider=LINE, outer=LINE, spacer=60)

    def tests(self, left, right):
        cells = [self.tcb(HALVES[0], "FFFFFF", P(step(5, "Tests"), extra='<w:keepNext/><w:spacing w:after="30"/>') + "".join(P(self.runs(t)) for t in left)),
                 self.tcb(HALVES[1], "FFFFFF", P(V.run(" ", size=25), extra='<w:spacing w:after="30"/>') + "".join(P(self.runs(t)) for t in right))]
        self.tbl(HALVES, self.tr(cells), vlines=None, spacer=60)

    def management(self, rows, notes):
        head = self.tr([self.tcb(CONTENT_W, BERRY, P(V.run("6  ", True, color="F2C9D7", size=25, serif=True)
                                                   + V.run("Management of emergent causes", True, color="FFFFFF", size=21, serif=True)), span=2)])
        body = "".join(self.tr([self.tcb(T.MX_W[0], BERRY_TINT, P(self.runs(dx, True, BERRY) if not dx.startswith("[[") else self.runs(dx))),
                                self.tcb(T.MX_W[1], "FFFFFF", P(self.runs(s)))]) for dx, s in rows)
        foot = self.tr([self.tcb(CONTENT_W, GREY_ROW, "".join(P(self.runs(n, label=BERRY)) for n in notes), span=2)])
        self.tbl(T.MX_W, head + body + foot, divider=BERRY_LINE, outer=BERRY_LINE, spacer=60)

    def disposition(self, tiles, notes, by="by HEART score"):
        styles = [(LAV, PLUM, INK), (LAV_MID, PLUM, INK), (PLUM, "FFFFFF", "FFFFFF")]
        cells = [self.tcb(W4[0], "FFFFFF", P(step(7, "Disposition", 20)) + P(self.runs(f"^^{by}^^")), valign="center")]
        for (fill, hc, bc), (h, b), w in zip(styles, tiles, W4[1:]):
            ph = "CFC4EC" if fill == PLUM else MUTED
            cells.append(self.tcb(w, fill, P(self.runs(h, True, hc, ph=ph)) + P(self.runs(b, color=bc, label=bc, ph=ph))))
        foot = self.tr([self.tcb(CONTENT_W, "FFFFFF", "".join(P(self.runs(n, label=BERRY)) for n in notes), span=4)])
        self.tbl(W4, self.tr(cells) + foot, outer=LINE, spacer=40)


LOCAL = "%%At our sites%%"


def chest_pain():
    d = Doc("2.1 Chest Pain", "Schulich EM Clerkship Primer  ·  2.1 Chest Pain  ·  sample, not reviewed  ·  More: LITFL, CRACKCast, EM Cases")
    d.header_tab("2.1", "Cardio­respiratory", "Chest Pain",
                 "CTAS 2 with cardiac features   ·   Written by [[student name]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month 2027]]")
    d.opener("It's ACS, PE or dissection until proven otherwise; the HEART score decides who goes home.",
             "ECG within 10 minutes   ·   monitor, IV, vitals   ·   call staff: **low BP or SpO~2~, ST elevation, new murmur**")
    d.hx_exam(["**Exertional or pleuritic?** Onset, character, radiation",
               "Sudden onset: think dissection, PE, pneumothorax",
               "With it: sweating, syncope, dyspnea, nausea",
               "Cardiac risks: age, smoking, diabetes, BP, lipids, family",
               "Clot risks, cocaine"],
              ["**BP in both arms**, pulse deficits, SpO~2~",
               "Heart: AR murmur, rub, muffled sounds, raised JVP",
               "Lungs: breath sounds, crackles   ·   Legs: one swollen calf",
               "Neuro deficit (think dissection)",
               "%%Watch out%%  chest wall tenderness does **not** rule out ACS"])
    d.differential("^^by system;^^ **%%emergent causes in red%%** ^^with the clue that points to them^^", [
        ("Cardiac", "**%%ACS%%** ^^(exertional pressure, sweating; first ECG can be normal)^^   ·   **%%Tamponade%%** ^^(low BP, raised JVP, muffled sounds)^^"
                    "   ·   pericarditis   ·   myocarditis   ·   stable angina   ·   endocarditis"),
        ("Vascular", "**%%Aortic dissection%%** ^^(tearing pain to back, arm BP difference, neuro deficit)^^   ·   "
                     "**%%Pulmonary embolism%%** ^^(pleuritic, breathless, low SpO~2~, clot risks)^^"),
        ("Pulmonary", "**%%Tension pneumothorax%%** ^^(low BP, absent breath sounds)^^   ·   simple pneumothorax   ·   pneumonia   ·   "
                      "pleural effusion   ·   acute chest syndrome"),
        ("GI", "**%%Esophageal rupture%%** ^^(after vomiting, air under the skin)^^   ·   reflux   ·   esophageal spasm   ·   "
               "peptic ulcer   ·   biliary colic   ·   pancreatitis"),
        ("Chest wall, other", "costochondritis   ·   rib injury   ·   shingles   ·   cocaine (treat as ACS)   ·   panic (last)"),
    ])
    d.tests(["**ECG**, repeated if the pain changes",
             f"**High-sensitivity troponin**, repeated   ·   {LOCAL} [[timing]]",
             "CBC, lytes, creatinine; lipase if epigastric"],
            ["Chest X-ray for everyone; CT for PE or dissection",
             f"POCUS: effusion, RV strain   ·   {LOCAL} [[where, who]]",
             f"%%Rules%%   {{{{HEART|{V.HEART}}}}}  ·  {{{{Wells|{V.WELLS}}}}}  ·  {{{{PERC|{V.PERC}}}}}  ·  {{{{ADD-RS|{V.ADDRS}}}}}"])
    d.management([
        ("ACS", "ASA; nitro unless low BP, RV infarct or PDE-5 inhibitor. STEMI: cath lab. NSTEMI: heparin"),
        ("Pulmonary embolism", "Low risk: PERC. Moderate or PERC+: D-dimer. High: CT. Anticoagulate; lysis if unstable"),
        ("Aortic dissection", "CT aorta; beta-blocker to HR <60, then SBP <120; vascular surgery; no anticoagulants"),
        ("Tension pneumothorax", "Needle or finger decompression (4th–5th space, anterior axillary line), then chest tube"),
        ("Tamponade", "Fluids, pericardiocentesis; call cardiology or cardiac surgery"),
        ("Esophageal rupture", "Nothing by mouth, IV antibiotics, CT with oral contrast, thoracic surgery")],
        ["%%Watch out%%   tearing or back pain: rule out **dissection before** ASA or heparin. Low BP: POCUS for tamponade, tension, PE",
         f"{LOCAL}   STEMI pathway: [[who to call at each site]]"])
    d.disposition([("0–3  low", "Home if serial troponins negative"),
                   ("4–6  moderate", "Observe, repeat troponin, ask your staff"),
                   ("7–10  high", "Admit, call cardiology")],
                  [f"%%Always admit%%   confirmed ACS, PE with RV strain or hypoxia, dissection   ·   {LOCAL}   chest pain clinic [[how to book]]"])
    return d


def blank():
    d = Doc("Primer Page Template", "Schulich EM Clerkship Primer  ·  [topic number and name]  ·  page template v8  ·  More: [2–3 sources]")
    d.note("%%How to use%%   File > Make a copy, replace the grey text, delete this line. Keep the steps in order so the page reads top to bottom "
           "like a shift. **Bold only the key fact; say each fact once.** Group the differential to suit the topic (system, location, mechanism or age).",
           after=100)
    d.header_tab("[[0.0]]", "[[Section]]", "[[Topic name]]",
                 "[[CTAS level and modifier]]   ·   Written by [[name, class year]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month YYYY]]")
    d.opener("[[One sentence: the dangers to rule out and the tool that decides disposition.]]",
             "[[First test, with time target]]   ·   [[monitoring and access]]   ·   [[findings that mean: get your staff now]]")
    d.hx_exam(["**[[The question that splits the causes]]**", "[[Onset, timing, associated symptoms]]", "[[Risk factors]]", "[[Red flags]]"],
              ["**[[The key finding]]**", "[[System: findings]]", "[[System: findings]]", "%%Watch out%%  [[one exam trap]]"])
    d.differential("^^by [[system / location / mechanism / age]];^^ **%%emergent causes in red%%** ^^with their clue^^",
                   [("[[Group]]", "**%%[[Emergent diagnosis]]%%** ^^([[the clue that points to it]])^^   ·   [[diagnosis]]   ·   [[diagnosis]]")] * 2
                   + [("[[Group]]", "[[diagnosis]]   ·   [[diagnosis]]   ·   [[diagnosis]]")] * 3)
    d.tests(["**[[First test]]**, [[when to repeat]]", f"[[Labs]]   ·   {LOCAL} [[local protocol]]", "[[When to add the less routine labs]]"],
            ["[[First imaging; what to escalate to]]", f"[[Bedside: POCUS, urine]]   ·   {LOCAL} [[where, who]]", "%%Rules%%   [[rule, linked]]  ·  [[rule, linked]]"])
    d.management([("[[Emergent diagnosis]]", "[[Specific first steps: drugs, targets, procedures, who to call]]")] * 4,
                 ["%%Watch out%%   [[the trap that changes management, e.g. rule out X before giving Y]]",
                  f"{LOCAL}   [[pathway or who to call]]"])
    d.disposition([("[[Low]]", "[[What to do]]"), ("[[Medium]]", "[[What to do]]"), ("[[High]]", "[[What to do]]")],
                  ["%%Always admit or consult%%   [[the diagnoses that never go home]]", f"{LOCAL}   [[follow-up clinic, how to book]]"],
                  by="by [[score or rule]]")
    return d


def build(out, head, body):
    E.set_fonts(head, body)
    V.STYLES = V.STYLES.replace('<w:sz w:val="52"/><w:szCs w:val="52"/>', '<w:sz w:val="46"/><w:szCs w:val="46"/>')
    os.makedirs(out, exist_ok=True)
    blank().save(os.path.join(out, "Schulich EM Primer - Page Template.docx"))
    chest_pain().save(os.path.join(out, "Schulich EM Primer - 2.1 Chest Pain (example).docx"))


if __name__ == "__main__":
    build(sys.argv[1], "Roboto Slab", "Open Sans")
    build(sys.argv[2], "Noto Serif", "Noto Sans")
    print("built")

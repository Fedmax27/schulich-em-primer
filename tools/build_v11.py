"""v11: v10 (Ottawa-level information, cleaner organization) with the clinical fixes from the self-review.
Blocks: header tab | bottom line (+ first 10 minutes) | can't-miss table with specific first steps |
differential grid by system | assessment columns (history, exam, tests) with watch-out + rules |
disposition strip + admit line | compact local line. Further reading in the footer.
"Present it to your staff" lives in its own chapter (1.2), not on every page.
Usage: python3 build_v11.py OUT_DIR PREVIEW_DIR"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V  # noqa: E402
import build_v9 as N  # noqa: E402
from build_v8 import P, CONTENT_W, PLUM, LILAC, LAV, LAV_MID, LINE, BERRY, MUTED, THIRDS, W4  # noqa: E402

INK = N.INK
FOUR = [2592, 2592, 2592, 2592]
V.CM = [1950, 3750, 4668]          # can't miss: diagnosis | think of it when | first steps


def set_fonts(head, body):
    N.set_fonts(head, body)
    V.STYLES = V.STYLES.replace('w:after="14" w:line="236"', 'w:after="16" w:line="240"')
    if os.environ.get("BODY18"):
        V.STYLES = V.STYLES.replace('<w:sz w:val="17"/><w:szCs w:val="17"/><w:lang', '<w:sz w:val="18"/><w:szCs w:val="18"/><w:lang')


class Doc(N.Doc):
    def bottom(self, summary, first10):
        inner = (P(V.run("The bottom line   ", True, color=PLUM, size=19, serif=True) + self.runs(summary, True, INK))
                 + P(V.run("First 10 minutes   ", True, color=PLUM, size=19, serif=True) + self.runs(first10),
                     extra='<w:spacing w:before="30"/>'))
        self.tbl([CONTENT_W], self.tr([self.tcb(CONTENT_W, LAV, inner)]), spacer=90)

    def diff(self, title, groups):
        head = self.tr([self.tcb(CONTENT_W, "FFFFFF", P(V.run(title, True, color=PLUM, size=21, serif=True), style="Heading2"), span=4)])
        cells = self.tr([self.tcb(FOUR[i], "FFFFFF", P(V.run(g, True, color=PLUM, size=17)) + "".join(P(self.runs(t)) for t in items))
                         for i, (g, items) in enumerate(groups)])
        self.tbl(FOUR, head + cells, vlines=LINE, spacer=90)

    def assessment(self, cols, watch, rules):
        row = self.tr([self.tcb(THIRDS[i], "FFFFFF", P(V.run(label, True, color=PLUM, size=21, serif=True), style="Heading2")
                                + "".join(P(self.runs(t)) for t in body)) for i, (label, body) in enumerate(cols)])
        foot = self.tr([self.tcb(CONTENT_W, "FFFFFF",
                                 P(V.run("Watch out   ", True, color=BERRY, size=17) + self.runs(watch, label=BERRY))
                                 + P(self.runs(rules)), span=3, borders={"top": (4, LINE)})])
        self.tbl(THIRDS, row + foot, vlines=LINE, spacer=90)

    def dispo(self, score, tiles, admit):
        styles = [(LAV, PLUM, INK), (LAV_MID, PLUM, INK), (PLUM, "FFFFFF", "FFFFFF")]
        cells = [self.tcb(W4[0], "FFFFFF", P(V.run(score, True, color=PLUM, size=20, serif=True)), valign="center")]
        for (fill, hc, bc), (h, b), w in zip(styles, tiles, W4[1:]):
            ph = "CFC4EC" if fill == PLUM else MUTED
            cells.append(self.tcb(w, fill, P(self.runs(h, True, hc, ph=ph)) + P(self.runs(b, color=bc, label=bc, ph=ph))))
        foot = self.tr([self.tcb(CONTENT_W, "FFFFFF", P(self.runs(admit, label=BERRY)), span=4)])
        self.tbl(W4, self.tr(cells) + foot, outer=LINE, spacer=90)

    def sites(self, text):
        side = (6, LILAC)
        cell = self.tcb(CONTENT_W, "FFFFFF", P(V.run("At our sites   ", True, color=PLUM, size=18, serif=True) + self.runs(text)),
                        borders={"top": side, "bottom": side, "left": side, "right": side})
        self.tbl([CONTENT_W], self.tr([cell]), spacer=40)


def chest_pain():
    d = Doc("2.1 Chest Pain", "Schulich EM Clerkship Primer  ·  2.1 Chest Pain  ·  sample, not reviewed  ·  More: LITFL, CRACKCast, EM Cases")
    d.header_tab("2.1", "Cardio­respiratory", "Chest Pain",
                 "CTAS 2 with cardiac features   ·   Written by [[student name]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month 2027]]")
    d.bottom("It's ACS, PE or dissection until proven otherwise; the HEART score decides who goes home.",
             "**%%1%%**  ECG within 10 minutes      **%%2%%**  Monitor, IV, full vitals      "
             "**%%3%%**  Get your staff now for **low BP or SpO~2~, ST elevation, a new murmur**")
    d.cant_miss([
        ["ACS", "Exertional pressure to arm or jaw, sweating, nausea. First ECG can be normal",
         "ASA; nitro unless low BP, RV infarct or a PDE-5 inhibitor. STEMI: cath lab. NSTEMI: heparin, cardiology"],
        ["Pulmonary embolism", "Pleuritic pain, breathless, low SpO~2~; surgery, cancer, OCP, swollen leg",
         "Low risk: PERC. Moderate or PERC-positive: D-dimer. High: CT. Anticoagulate; thrombolysis if low BP"],
        ["Aortic dissection", "Sudden tearing pain to back, arm BP difference, new AR murmur, neuro deficit",
         "CT aorta; beta-blocker to HR <60, then SBP <120; vascular surgery; no anticoagulants"],
        ["Tension pneumothorax", "Low BP, absent breath sounds, trauma or ventilated",
         "Needle or finger decompression (4th–5th space, anterior axillary line), then chest tube"],
        ["Tamponade", "Low BP, raised JVP, muffled heart sounds; effusion on POCUS",
         "Fluids, pericardiocentesis; call cardiology or cardiac surgery"],
        ["Esophageal rupture", "Pain after forceful vomiting, crackling under the skin, looks septic",
         "Nothing by mouth, IV antibiotics, CT with oral contrast, thoracic surgery"]],
        "%%Don't forget%%   chest pain with low BP is tension pneumothorax, tamponade or massive PE until proven otherwise: POCUS early")
    d.diff("Also consider", [
        ("Cardiac", ["Pericarditis, myocarditis, stable angina, endocarditis"]),
        ("Lung", ["Pneumonia, pneumothorax, effusion, acute chest syndrome"]),
        ("GI", ["Reflux, esophageal spasm, ulcer, biliary colic, pancreatitis"]),
        ("Chest wall and other", ["Costochondritis, rib injury, shingles, panic (last)"])])
    d.assessment([
        ("History", ["**Exertional or pleuritic?**", "Sudden onset: think dissection, PE, pneumothorax", "Sweating, syncope, dyspnea",
                     "Cardiac risks: age, smoking, diabetes, BP, lipids, family", "Clot risks; cocaine"]),
        ("Exam", ["**BP in both arms**, pulse deficits", "Heart: AR murmur, rub, muffled sounds, JVP",
                  "Lungs: breath sounds, crackles", "Legs: one swollen calf", "Neuro deficit (dissection)"]),
        ("Tests", ["**High-sensitivity troponin**, repeated per protocol", "Repeat ECG if pain changes",
                   "CBC, lytes, creatinine; lipase if epigastric", "Chest X-ray for everyone", "CT for PE or dissection; POCUS"])],
        "Tearing or back pain: rule out **dissection before** ASA or heparin. Chest wall tenderness does **not** rule out ACS.",
        f"%%Rules%%   {{{{HEART|{V.HEART}}}}}   ·   {{{{Wells|{V.WELLS}}}}}   ·   {{{{PERC|{V.PERC}}}}}   ·   {{{{ADD-RS|{V.ADDRS}}}}}")
    d.dispo("HEART score",
            [("0–3  low", "Home if serial troponins negative; follow-up"),
             ("4–6  moderate", "Observe, repeat troponin, ask your staff"),
             ("7–10  high", "Admit, call cardiology")],
            "%%Always admit or consult%%   confirmed ACS, PE with RV strain or hypoxia, any dissection, ongoing pain")
    d.sites("STEMI pathway [[who to call]]   ·   troponin timing [[local]]   ·   POCUS [[where, who]]   ·   chest pain clinic [[how to book]]")
    return d


def blank():
    d = Doc("Primer Page Template", "Schulich EM Clerkship Primer  ·  [topic number and name]  ·  page template v6  ·  More: [2–3 sources]")
    d.note("%%How to use%%   File > Make a copy, replace the grey text, delete this line. **Bold only the key fact.** "
           "Say each fact once. Presenting tips live in chapter 1.2.", after=100)
    d.header_tab("[[0.0]]", "[[Section]]", "[[Topic name]]",
                 "[[CTAS level and modifier]]   ·   Written by [[name, class year]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month YYYY]]")
    d.bottom("[[One sentence: the dangers to rule out and the tool that decides disposition.]]",
             "**%%1%%**  [[First test, with time target]]      **%%2%%**  [[Monitoring and access]]      **%%3%%**  [[Findings that mean: get your staff now]]")
    d.cant_miss([["[[Diagnosis]]", "[[The clues that should make a clerk think of it]]", "[[Specific first steps: drugs, targets, procedures, who to call]]"]]
                + [["[[Diagnosis]]", "[[Clues]]", "[[First steps]]"]] * 4,
                "%%Don't forget%%   [[one pearl that ties the rows together]]")
    d.diff("Also consider", [("[[System]]", ["[[3–5 diagnoses, comma-separated]]"]), ("[[System]]", ["[[3–5 diagnoses]]"]),
                             ("[[System]]", ["[[3–5 diagnoses]]"]), ("[[Other]]", ["[[3–5 diagnoses]]"])])
    d.assessment([("History", ["**[[The question that splits the causes]]**", "[[Onset, timing, associated symptoms]]", "[[Risk factors]]", "[[Red flags]]"]),
                  ("Exam", ["**[[The key finding]]**", "[[System: findings]]", "[[System: findings]]", "[[Red flags]]"]),
                  ("Tests", ["**[[First test]]**", "[[Labs, and when to add the rest]]", "[[Imaging, and what to escalate to]]", "[[Bedside: POCUS, urine]]"])],
                 "[[The trap that changes management, e.g. rule out X before giving Y]]",
                 "%%Rules%%   [[rule, linked]]   ·   [[rule, linked]]   ·   [[rule, linked]]")
    d.dispo("[[Score]]", [("[[Low]]", "[[What to do]]"), ("[[Medium]]", "[[What to do]]"), ("[[High]]", "[[What to do]]")],
            "%%Always admit or consult%%   [[the diagnoses that never go home]]")
    d.sites("[[Workflow]] [[who to call]]   ·   [[Workflow]] [[where or how]]   ·   [[Workflow]] [[where or how]]")
    return d


def build(out, head, body):
    set_fonts(head, body)
    os.makedirs(out, exist_ok=True)
    blank().save(os.path.join(out, "Schulich EM Primer - Page Template.docx"))
    chest_pain().save(os.path.join(out, "Schulich EM Primer - 2.1 Chest Pain (example).docx"))


if __name__ == "__main__":
    build(sys.argv[1], "Roboto Slab", "Open Sans")
    build(sys.argv[2], "Noto Serif", "Noto Sans")
    print("built")

"""v12: systems-organized differential instead of a "Can't miss" table.
Order follows the clinical flow: bottom line -> differential (by system, emergent causes in red with a clue)
-> history / exam / tests -> management of emergent causes -> disposition -> at our sites.
Usage: python3 build_v12.py OUT_DIR PREVIEW_DIR"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v8 as V  # noqa: E402
import build_v11 as E  # noqa: E402
from build_v8 import P, CONTENT_W, PLUM, LINE, BERRY, BERRY_TINT, BERRY_LINE, GREY_ROW, MUTED, PURPLE  # noqa: E402

DX_W = [1750, 8618]
MX_W = [2150, 8218]
TOKEN = re.compile(r"(\*\*.+?\*\*|%%.+?%%|\^\^.+?\^\^|\[\[.+?\]\]|\{\{.+?\|.+?\}\}|~.+?~)")


class Doc(E.Doc):
    def runs(self, text, bold=False, color=None, size=None, label=PURPLE, ph=MUTED, serif=False):
        """Adds ^^muted^^ to the v8 markup: **bold**, %%label colour%%, [[placeholder]], {{link|url}}, ~sub~."""
        out = []
        for tok in TOKEN.split(text):
            if not tok:
                continue
            if tok.startswith("**"):
                out.append(self.runs(tok[2:-2], True, color, size, label, ph, serif))
            elif tok.startswith("%%"):
                out.append(self.runs(tok[2:-2], bold, color or label, size, label, ph, serif))
            elif tok.startswith("^^"):
                out.append(self.runs(tok[2:-2], bold, MUTED, size, label, ph, serif))
            elif tok.startswith("[["):
                out.append(V.run("[" + tok[2:-2] + "]", bold, True, ph, size, serif=serif))
            elif tok.startswith("{{"):
                lab, url = tok[2:-2].split("|", 1)
                rid = f"rId{20 + len(self.links)}"
                self.links.append((rid, url))
                out.append(f'<w:hyperlink r:id="{rid}" w:history="1">{V.run(lab, bold, link=True, size=size)}</w:hyperlink>')
            elif tok.startswith("~"):
                out.append(V.run(tok[1:-1], bold, color=color, size=size, sub=True, serif=serif))
            else:
                out.append(V.run(tok, bold, color=color, size=size, serif=serif))
        return "".join(out)

    def differential(self, title, legend, rows):
        """rows = [(group, text)]; emergent causes written as **%%Name%%** ^^(clue)^^."""
        head = self.tr([self.tcb(CONTENT_W, "FFFFFF",
                                 P(V.run(title + "   ", True, color=PLUM, size=21, serif=True) + self.runs(legend, label=BERRY), extra='<w:keepNext/><w:spacing w:after="30"/>'),
                                 span=2)])
        body = "".join(self.tr([self.tcb(DX_W[0], GREY_ROW, P(V.run(g, True, color=PLUM, size=17))),
                                self.tcb(DX_W[1], "FFFFFF", P(self.runs(t, label=BERRY)))]) for g, t in rows)
        self.tbl(DX_W, head + body, divider=LINE, outer=LINE, spacer=90)

    def management(self, title, rows, pearl):
        head = self.tr([self.tcb(CONTENT_W, BERRY, P(V.run(title, True, color="FFFFFF", size=20, serif=True), style="Heading2"), span=2)])
        body = "".join(self.tr([self.tcb(MX_W[0], BERRY_TINT, P(self.runs(dx, True, BERRY) if not dx.startswith("[[") else self.runs(dx))),
                                self.tcb(MX_W[1], "FFFFFF", P(self.runs(steps)))]) for dx, steps in rows)
        foot = self.tr([self.tcb(CONTENT_W, GREY_ROW, P(self.runs(pearl, label=BERRY)), span=2)])
        self.tbl(MX_W, head + body + foot, divider=BERRY_LINE, outer=BERRY_LINE, spacer=90)


def chest_pain():
    d = Doc("2.1 Chest Pain", "Schulich EM Clerkship Primer  ·  2.1 Chest Pain  ·  sample, not reviewed  ·  More: LITFL, CRACKCast, EM Cases")
    d.header_tab("2.1", "Cardio­respiratory", "Chest Pain",
                 "CTAS 2 with cardiac features   ·   Written by [[student name]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month 2027]]")
    d.bottom("It's ACS, PE or dissection until proven otherwise; the HEART score decides who goes home.",
             "**%%1%%**  ECG within 10 minutes      **%%2%%**  Monitor, IV, full vitals      "
             "**%%3%%**  Staff now for **low BP or SpO~2~, ST elevation, new murmur**")
    d.differential("Differential", "^^by system;^^ **%%emergent causes in red%%** ^^with the clue that points to them^^", [
        ("Cardiac", "**%%ACS%%** ^^(exertional pressure, sweating; first ECG can be normal)^^   ·   **%%Tamponade%%** ^^(low BP, raised JVP, muffled sounds)^^"
                    "   ·   pericarditis   ·   myocarditis   ·   stable angina   ·   endocarditis"),
        ("Vascular", "**%%Aortic dissection%%** ^^(tearing pain to back, arm BP difference, neuro deficit)^^   ·   "
                     "**%%Pulmonary embolism%%** ^^(pleuritic, breathless, low SpO~2~, clot risks)^^"),
        ("Pulmonary", "**%%Tension pneumothorax%%** ^^(low BP, absent breath sounds)^^   ·   simple pneumothorax   ·   pneumonia   ·   "
                      "pleural effusion   ·   acute chest syndrome"),
        ("GI", "**%%Esophageal rupture%%** ^^(after forceful vomiting, crackling under the skin)^^   ·   reflux   ·   esophageal spasm   ·   "
               "peptic ulcer   ·   biliary colic   ·   pancreatitis"),
        ("Chest wall, other", "costochondritis   ·   rib injury   ·   shingles   ·   cocaine (treat as ACS)   ·   panic attack, only once the rest is ruled out"),
    ])
    d.assessment([
        ("History", ["**Exertional or pleuritic?**", "Sudden onset: think dissection, PE, pneumothorax", "Sweating, syncope, dyspnea",
                     "Cardiac risks: age, smoking, diabetes, BP, lipids, family", "Clot risks; cocaine"]),
        ("Exam", ["**BP in both arms**, pulse deficits", "Heart: AR murmur, rub, muffled sounds, JVP",
                  "Lungs: breath sounds, crackles", "Legs: one swollen calf", "Neuro deficit (dissection)"]),
        ("Tests", ["**High-sensitivity troponin**, repeated per protocol", "Repeat ECG if pain changes",
                   "CBC, lytes, creatinine; lipase if epigastric", "Chest X-ray for everyone", "CT for PE or dissection; POCUS"])],
        "Tearing or back pain: rule out **dissection before** ASA or heparin. Chest wall tenderness does **not** rule out ACS.",
        f"%%Rules%%   {{{{HEART|{V.HEART}}}}}   ·   {{{{Wells|{V.WELLS}}}}}   ·   {{{{PERC|{V.PERC}}}}}   ·   {{{{ADD-RS|{V.ADDRS}}}}}")
    d.management("Management of emergent causes", [
        ("ACS", "ASA; nitro unless low BP, RV infarct or PDE-5 inhibitor. STEMI: cath lab. NSTEMI: heparin, cardiology"),
        ("Pulmonary embolism", "Low risk: PERC. Moderate or PERC+: D-dimer. High: CT. Anticoagulate; thrombolysis if low BP"),
        ("Aortic dissection", "CT aorta; beta-blocker to HR <60, then SBP <120; vascular surgery; no anticoagulants"),
        ("Tension pneumothorax", "Needle or finger decompression (4th–5th space, anterior axillary line), then chest tube"),
        ("Tamponade", "Fluids, pericardiocentesis; call cardiology or cardiac surgery"),
        ("Esophageal rupture", "Nothing by mouth, IV antibiotics, CT with oral contrast, thoracic surgery")],
        "%%Don't forget%%   chest pain with low BP is tension pneumothorax, tamponade or massive PE until proven otherwise: POCUS early")
    d.dispo("HEART score",
            [("0–3  low", "Home if serial troponins negative; follow-up"),
             ("4–6  moderate", "Observe, repeat troponin, ask your staff"),
             ("7–10  high", "Admit, call cardiology")],
            "%%Always admit or consult%%   confirmed ACS, PE with RV strain or hypoxia, any dissection, ongoing pain")
    d.sites("STEMI pathway [[who to call]]   ·   troponin timing [[local]]   ·   POCUS [[where, who]]   ·   chest pain clinic [[how to book]]")
    return d


def blank():
    d = Doc("Primer Page Template", "Schulich EM Clerkship Primer  ·  [topic number and name]  ·  page template v7  ·  More: [2–3 sources]")
    d.note("%%How to use%%   File > Make a copy, replace the grey text, delete this line. **Bold only the key fact; say each fact once.** "
           "Organize the differential the way the topic is best taught: by system (chest pain), location (abdominal pain), "
           "mechanism (weakness) or age (fever). Presenting tips live in chapter 1.2.", after=100)
    d.header_tab("[[0.0]]", "[[Section]]", "[[Topic name]]",
                 "[[CTAS level and modifier]]   ·   Written by [[name, class year]]   ·   Reviewed by [[faculty reviewer]]   ·   Updated [[month YYYY]]")
    d.bottom("[[One sentence: the dangers to rule out and the tool that decides disposition.]]",
             "**%%1%%**  [[First test, with time target]]      **%%2%%**  [[Monitoring and access]]      **%%3%%**  [[Findings that mean: get your staff now]]")
    d.differential("Differential", "^^by [[system / location / mechanism / age]];^^ **%%emergent causes in red%%** ^^with their clue^^",
                   [("[[Group]]", "**%%[[Emergent diagnosis]]%%** ^^([[the clue that points to it]])^^   ·   [[diagnosis]]   ·   [[diagnosis]]   ·   [[diagnosis]]")] * 2
                   + [("[[Group]]", "[[diagnosis]]   ·   [[diagnosis]]   ·   [[diagnosis]]")] * 3)
    d.assessment([("History", ["**[[The question that splits the causes]]**", "[[Onset, timing, associated symptoms]]", "[[Risk factors]]", "[[Red flags]]"]),
                  ("Exam", ["**[[The key finding]]**", "[[System: findings]]", "[[System: findings]]", "[[Red flags]]"]),
                  ("Tests", ["**[[First test]]**", "[[Labs, and when to add the rest]]", "[[Imaging, and what to escalate to]]", "[[Bedside: POCUS, urine]]"])],
                 "[[The trap that changes management, e.g. rule out X before giving Y]]",
                 "%%Rules%%   [[rule, linked]]   ·   [[rule, linked]]   ·   [[rule, linked]]")
    d.management("Management of emergent causes",
                 [("[[Emergent diagnosis]]", "[[Specific first steps: drugs, targets, procedures, who to call]]")] * 4,
                 "%%Don't forget%%   [[one pearl that ties them together]]")
    d.dispo("[[Score]]", [("[[Low]]", "[[What to do]]"), ("[[Medium]]", "[[What to do]]"), ("[[High]]", "[[What to do]]")],
            "%%Always admit or consult%%   [[the diagnoses that never go home]]")
    d.sites("[[Workflow]] [[who to call]]   ·   [[Workflow]] [[where or how]]   ·   [[Workflow]] [[where or how]]")
    return d


def build(out, head, body):
    E.set_fonts(head, body)
    os.makedirs(out, exist_ok=True)
    blank().save(os.path.join(out, "Schulich EM Primer - Page Template.docx"))
    chest_pain().save(os.path.join(out, "Schulich EM Primer - 2.1 Chest Pain (example).docx"))


if __name__ == "__main__":
    build(sys.argv[1], "Roboto Slab", "Open Sans")
    build(sys.argv[2], "Noto Serif", "Noto Sans")
    print("built")

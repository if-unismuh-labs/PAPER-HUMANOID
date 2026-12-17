#!/usr/bin/env python3
"""Build the MAIN manuscript file (manuscripts/03_PAPER_OUTLINE_V2.docx) with IEEE-numbered citations.

Usage:
    python scripts/build_outline_v2.py [--force]

Sections that have been drafted as prose (see PROSE below; sources in manuscripts/src/) replace their bullet points;
all other sections remain bullet points. Citation numbers follow first appearance across the whole document.
Edit guard: a fingerprint of the generated text is stored in the DOCX core properties. If the main file was edited
by hand (e.g., in Word), the build stops instead of overwriting it; merge the edits into the sources first, or use --force.

Inputs: manuscripts/02_ABSTRACT_KEYWORDS.md (abstract + keywords draft),
        references/final/REFERENCE_MASTER_FINAL.csv (locked bibliography, 50 entries).
Output: manuscripts/03_PAPER_OUTLINE_V2.docx (+ .pdf if LibreOffice is available),
        manuscripts/03_PAPER_OUTLINE_V2_CITATION_MAP.csv (IEEE number ↔ stable ID ↔ DOI).
Citations are written as {STABLE_ID} in the outline text and numbered in order of first appearance.
The script fails if any bibliography entry is uncited, any key is unknown, or a bullet has > 2 adjacent citations.
Prose sources may contain LaTeX math: inline $...$ and numbered display equations written as a paragraph
"$$ ... $$ (#label)", referenced in text as "(@label)". Math is converted to native, editable Word equations (OMML)
with pandoc (required, run with --fail-if-warnings). A paragraph starting with "Table: caption" followed by
"| a | b |" rows (first row = header) becomes a numbered table.
"""
from __future__ import annotations

import csv
import re

from lxml import etree
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_outline import TEXT_WIDTH_CM, TITLE, bullets, heading, note, set_run_font, setup_document, table  # noqa: E402
from docx.oxml import parse_xml  # noqa: E402
from docx.shared import Cm  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "manuscripts" / "03_PAPER_OUTLINE_V2.docx"
MAP = ROOT / "manuscripts" / "03_PAPER_OUTLINE_V2_CITATION_MAP.csv"

OUTLINE = [
    ("I. INTRODUCTION", None, [
        "Social, companion, and intimate robots are entering everyday life, and people form bonds and intimate expectations toward them {R30} {R02}.",
        "Attraction toward robots ranges from social and task attraction to romantic and sexual interest {R44} {R06}.",
        "Self-reported evaluations of robots can diverge from implicit and neural responses {N-P1} {R41}.",
        "Physiological activation is ambiguous: it also reflects arousal, anxiety, and novelty, and does not map one-to-one onto specific affective states {N-P4} {R01}.",
        "Research gap: few studies combine a validated attraction measure with physiological or behavioural responses from the same participants; discordance among these measures has not been quantified for robot-directed attraction.",
        "Aim: to examine the physiological, emotional, and behavioural foundations of attraction to robots with explainable machine learning, and to characterise when self-report and other responses diverge.",
        "Research questions RQ1–RQ6: associated factors; incremental contribution of each modality; conditions of discordance; quantification of discordance with reliability and uncertainty; heterogeneity and cross-modal interactions; robustness and generalisation.",
        "Candidate contributions (to be confirmed by the results): multidimensional attraction modelling, subjective–physiological–behavioural discordance, an uncertainty-aware discordance index (HRA-DI), explainable heterogeneity, attraction-specific discrimination, and construct-aware cross-study generalisation.",
        "Organisation of the paper.",
    ]),
    ("II. LITERATURE REVIEW", "2.1 Human–Robot Attraction and Social Interaction", [
        "Interpersonal attraction (social, physical, task) applied to robots, with behavioural consequences of robot touch {R44}.",
        "Romantic and sexual interest in robots: arousal-dependent willingness and individual differences {R01} {R06}.",
        "Receptivity to intimacy with robots and its measurement {R03}.",
        "Attraction mechanisms borrowed from social psychology: similarity versus complementarity and loneliness {R04}; self-disclosure and liking {R07}.",
        "Artificial agents as comparison targets: voice assistants {N-D300} and AI virtual agents in parasocial romantic relationships {N-D401}.",
        "Adjacent constructs that are not attraction: anthropomorphism {R19} {N-K1}, likeability and the uncanny valley {N-D217}, and acceptance {R02}.",
        "Embodiment changes subjective versus objective outcomes of anthropomorphic design {N-R29}.",
        "Theoretical anchor: affective bonding with social robots and artificial others {R30}.",
    ]),
    ("II. LITERATURE REVIEW", "2.2 Physiological, Emotional, and Behavioral Responses to Robots", [
        "Autonomic signals recorded during human–robot interaction: the AFFECT-HRI dataset {R08}.",
        "Multilevel brain, hormone, self-report, and behavioural responses in social HRI {R09}.",
        "Hormonal and tactile pathways: oxytocin in companion-robot owners {R10}; physiological effects of touching a breathing robot {R11}.",
        "Neural dissociation between controlled and automatic evaluations of robots {R41}.",
        "Behavioural indicators: gaze toward gynoid robots {R28}; approach–avoidance and interpersonal distance toward attractive virtual persons {N-D303}.",
        "Immune responses to uncanny virtual agents in social VR {N-D301}.",
        "Engagement as a competing construct and its automatic assessment {R32}.",
        "Limits of autonomic specificity for affective categories {N-P4}.",
        "Measurement standards for cardiac and electrodermal signals {N-A1} {N-A2}.",
    ]),
    ("II. LITERATURE REVIEW", "2.3 Cross-Modal Response Discordance and Attraction Measurement", [
        "Emotional response coherence is weaker and less consistent than theory assumes {R16} {R17}.",
        "Discordance between actual and perceived physiological changes {R15}.",
        "Variable agreement between self-reported and genital sexual arousal {N-P2}.",
        "Explicit versus implicit attractiveness of sex robots {N-P1}; ambivalent attitudes revealed by mouse tracking {R42}.",
        "Dissociation between trust attitudes and trust behaviour toward robots {R18}.",
        "Explicit sexual-attractiveness ratings did not drive viewing time toward virtual humans {N-D550}.",
        "Methods for quantifying coherence and divergence: multivariate autonomic–subjective space {N-B1}; agreement models with random raters {R47}.",
    ]),
    ("II. LITERATURE REVIEW", "2.4 Multimodal Explainable Learning and Research Gaps", [
        "Principles and open problems of multimodal machine learning {R35}.",
        "Generalisation and validation of physiological machine-learning models {N-D1}.",
        "Data leakage as a threat to reproducibility in ML-based science {R24}.",
        "Limits of Shapley-value explanations {R36}.",
        "Gap synthesis and novelty verification (Table: literature comparison; Table: novelty verification matrix).",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.1 Research Framework and Study Design", [
        "Secondary, observational, computational design; causal language limited to manipulated conditions in source studies.",
        "Conceptual framework: human- and robot-related factors → interaction context → attraction and response modalities → concordance/discordance, grounded in affective bonding theory {R30}.",
        "Multimodal data representation for participant i and trial j (provisional notation).",
        "Figure: overall research workflow.",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.2 Data Sources, Eligibility, and Dataset Characteristics", [
        "Eligibility: attraction self-report and at least one response modality from the same participants; participants never joined across studies.",
        "Robot-directed attraction datasets: interpersonal attraction with emotion and behaviour {R44}; sexual willingness with self-reported arousal {R01}.",
        "Robot HRI physiology without attraction labels, used for affect–physiology analyses: AFFECT-HRI {R08}.",
        "Artificial-agent comparators, if approved: attractiveness with salivary sIgA {N-D301}; parasocial romance with fNIRS {N-D401}.",
        "Behavioural comparators with virtual persons: approach–avoidance {N-D303}; viewing time {N-D550}; voice-assistant flirting {N-D300}.",
        "Robot-face likeability and trust norms {N-D217}.",
        "Participants, trials, and windows reported separately {N-D1}.",
        "Table: dataset inventory and eligibility.",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.3 Construct Validation and Cross-Study Harmonization", [
        "Attraction instruments: interpersonal attraction scale {R44}; robot intimacy receptivity {R03}.",
        "Competing and adjacent constructs: anthropomorphism scales {R21} {R19}; Godspeed likeability {N-K1}; engagement {R32}; loneliness and similarity {R04}.",
        "Reliability estimation with coefficient omega under possible misspecification {R46}.",
        "Measurement invariance before any cross-study comparison {R45}.",
        "Reliability of difference and residual scores {N-C1}.",
        "Table: construct and measurement dictionary.",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.4 Physiological Signal Processing and Feature Engineering", [
        "Heart rate and HRV: recording, artefact handling, and reporting standards {N-A1}.",
        "Electrodermal activity: signal quality, decomposition, and feature extraction {N-A2}.",
        "Baseline correction and training-fold standardisation.",
        "Non-overlapping windows; all windows of a participant kept in one fold.",
        "Table: preprocessing steps and signal features.",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.5 Multimodal Human–Robot Attraction Modelling", [
        "Baselines and at least five model families (regularised linear/ordinal models, elastic net, random forest, gradient boosting, SVM, explainable boosting machine).",
        "Model complexity matched to the effective sample size {R25}.",
        "Fusion strategies (early, late, hybrid) {R35}.",
        "Subject-independent evaluation as the default {N-D1}.",
        "Table: models and hyperparameter search spaces.",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.6 Uncertainty-Aware Attraction Discordance Quantification", [
        "Reference response distribution conditional on self-report, estimated out-of-fold (provisional).",
        "Existing building blocks: covariance-based coherence decomposition {N-B1}; reliability of discrepancy scores {N-C1}.",
        "Bayesian interval for an individual's standardised discrepancy {N-P3}; agreement models {R47}.",
        "Concordance evidence from sexual-arousal research as a benchmark {N-P2}.",
        "Coarse physiological markers (e.g., pre/post sIgA) and their limits for discordance estimation {N-D301}.",
        "HRA-DI remains a candidate index: validation against simpler baselines before any claim.",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.7 Explainable Learning and Statistical Analysis", [
        "Mixed-effects models for repeated measures.",
        "Shapley-value attribution and interaction values {R38}, interpreted as associations only {R36}.",
        "Attraction-specific discrimination against arousal, anxiety, stress, novelty, and engagement {N-P4}.",
        "Multiplicity control and effect sizes.",
    ]),
    ("III. RESEARCH METHODOLOGY", "3.8 Experimental Protocol, Robustness, and Generalization", [
        "Grouped, participant-disjoint cross-validation; nested tuning; leakage controls {R24}.",
        "Leave-one-study-out evaluation where constructs are compatible {N-D1}.",
        "Prediction intervals with conformal prediction {R48}; individual-level uncertainty {R26}.",
        "Ablation and robustness tests (noise, missing modality, window length).",
        "Table: evaluation metrics.",
    ]),
    ("IV. RESULTS", "4.1 Dataset Characteristics and Quality Assessment", [
        "Eligibility flow and modality coverage (figure).",
        "Participants, trials, and windows per dataset (table).",
        "Missingness and signal quality.",
    ]),
    ("IV. RESULTS", "4.2 Psychometric and Cross-Modal Association Analysis", [
        "Reliability of attraction and competing constructs.",
        "Raw and disattenuated associations; mixed-effects estimates.",
        "Response patterns by condition (figure).",
    ]),
    ("IV. RESULTS", "4.3 Unimodal and Multimodal Predictive Performance", [
        "Performance against baselines with participant-level intervals (table, figure).",
        "Incremental contribution of each modality (figure).",
    ]),
    ("IV. RESULTS", "4.4 Attraction Response Discordance and HRA-DI Validation", [
        "Extent, direction, and conditions of discordance (figure).",
        "HRA-DI versus difference and residual baselines (table).",
    ]),
    ("IV. RESULTS", "4.5 Attraction-Specific Discrimination and Competing Explanations", [
        "Separation of attraction from arousal, anxiety, and engagement (figure).",
        "Reported as a limitation if competing constructs are unavailable.",
    ]),
    ("IV. RESULTS", "4.6 Explainable Feature Contributions and Cross-Modal Interactions", [
        "Global attributions and interaction effects (figures).",
        "Stability of attributions across folds.",
    ]),
    ("IV. RESULTS", "4.7 Generalization, Ablation, and Robustness Analysis", [
        "Leave-one-study-out results where feasible (table, figure).",
        "Robustness and ablation summary.",
    ]),
    ("IV. RESULTS", "4.8 Predictive Uncertainty and Individual Heterogeneity", [
        "Interval coverage and calibration.",
        "Between-participant heterogeneity and participant profiles (figure).",
    ]),
    ("V. DISCUSSION", "5.1 Interpretation of Principal Findings", [
        "Answers to RQ1–RQ6 based only on reported evidence (table: research question and evidence map).",
        "Alternative explanations for discordance: measurement error, arousal, novelty, and timing.",
    ]),
    ("V. DISCUSSION", "5.2 Comparison with Previous Studies", [
        "Robot-directed attraction findings versus earlier attraction and touch studies {R44} {R07}.",
        "Discordance findings versus explicit–implicit and gaze studies {N-P1} {R28}.",
        "Physiological findings versus multilevel and affective-computing HRI studies {R09} {R08}.",
    ]),
    ("V. DISCUSSION", "5.3 Theoretical, Mathematical, and Computational Contributions", [
        "Contributions retained after verification and validation only.",
        "Properties and limits of the discordance index.",
    ]),
    ("V. DISCUSSION", "5.4 Practical and Ethical Implications", [
        "Implications for designing and evaluating social and intimate robots.",
        "Ethical risks: self-deception in intimacy with sex robots {R39}; arousal-driven judgements {R01}; privacy of physiological data.",
        "Physiological responses are not evidence of hidden or concealed attraction.",
    ]),
    ("V. DISCUSSION", "5.5 Limitations and Future Research", [
        "Small samples, heterogeneous datasets, single-item measures, and observational design.",
        "Scarcity of robot datasets pairing attraction with physiology.",
        "Future work: preregistered studies with validated attraction scales and synchronised physiological and behavioural recordings.",
    ]),
    ("VI. CONCLUSION", None, [
        "Restate the problem and the approach.",
        "Summarise the evidence-based answers to the research questions.",
        "Retained contributions, main limitations, and next steps.",
    ]),
]

CITE = re.compile(r"\{([A-Z0-9\-]+)\}")
SRC = ROOT / "manuscripts" / "src"
PROSE = {
    ("I. INTRODUCTION", None): SRC / "04_CHAPTER_I_INTRODUCTION.src.md",
    ("II. LITERATURE REVIEW", "2.1 Human–Robot Attraction and Social Interaction"): SRC / "05_CHAPTER_II_2_1.src.md",
    ("II. LITERATURE REVIEW", "2.2 Physiological, Emotional, and Behavioral Responses to Robots"): SRC / "05_CHAPTER_II_2_2.src.md",
    ("II. LITERATURE REVIEW", "2.3 Cross-Modal Response Discordance and Attraction Measurement"): SRC / "05_CHAPTER_II_2_3.src.md",
    ("II. LITERATURE REVIEW", "2.4 Multimodal Explainable Learning and Research Gaps"): SRC / "05_CHAPTER_II_2_4.src.md",
    **{("III. RESEARCH METHODOLOGY", sub): SRC / f"06_CHAPTER_III_{sub[:3].replace('.', '_')}.src.md" for sub in (
        "3.1 Research Framework and Study Design",
        "3.2 Data Sources, Eligibility, and Dataset Characteristics",
        "3.3 Construct Validation and Cross-Study Harmonization",
        "3.4 Physiological Signal Processing and Feature Engineering",
        "3.5 Multimodal Human–Robot Attraction Modelling",
        "3.6 Uncertainty-Aware Attraction Discordance Quantification",
        "3.7 Explainable Learning and Statistical Analysis",
        "3.8 Experimental Protocol, Robustness, and Generalization")},
}
DISPLAY = re.compile(r"^\$\$(.+?)\$\$\s*\(#([a-z0-9_]+)\)$", re.S)
INLINE = re.compile(r"\$([^$]+)\$")
EQREF = re.compile(r"\(@([a-z0-9_]+)\)")


def strip_math(text: str) -> str:
    """Remove LaTeX so that braces inside math are not mistaken for citation keys."""
    return INLINE.sub(" ", re.sub(r"\$\$.+?\$\$", " ", text, flags=re.S))


def bold_math(ch: str) -> str:
    """Map a character to its Unicode mathematical bold form (upright Latin/Greek capitals, italic Greek lowercase)."""
    o = ord(ch)
    if "A" <= ch <= "Z":
        return chr(0x1D400 + o - 65)
    if "a" <= ch <= "z":
        return chr(0x1D41A + o - 97)
    if "0" <= ch <= "9":
        return chr(0x1D7CE + o - 48)
    if 0x391 <= o <= 0x3A9 and o != 0x3A2:
        return chr(0x1D6A8 + o - 0x391)
    if 0x3B1 <= o <= 0x3C9:
        return chr(0x1D736 + o - 0x3B1)
    return ch


SCRIPT_EXC = {"B": "\u212C", "E": "\u2130", "F": "\u2131", "H": "\u210B", "I": "\u2110", "L": "\u2112", "M": "\u2133",
              "R": "\u211B", "e": "\u212F", "g": "\u210A", "o": "\u2134"}
DOUBLE_EXC = {"C": "\u2102", "H": "\u210D", "N": "\u2115", "P": "\u2119", "Q": "\u211A", "R": "\u211D", "Z": "\u2124"}


def styled_math(ch: str, scr: str) -> str:
    """Map an ASCII letter to its Unicode mathematical script or double-struck form."""
    if scr == "script" and ch.isascii() and ch.isalpha():
        return SCRIPT_EXC.get(ch) or chr((0x1D49C if ch.isupper() else 0x1D4B6) + ord(ch.lower()) - 97)
    if scr == "double-struck" and ch.isascii() and ch.isalpha():
        return DOUBLE_EXC.get(ch) or chr((0x1D538 if ch.isupper() else 0x1D552) + ord(ch.lower()) - 97)
    return ch


def polish_omml(el, ns) -> None:
    """Make pandoc OMML render the same in Word and LibreOffice: bold, script, and double-struck symbols become
    Unicode mathematical alphanumerics; upright words (e.g. \\mathrm{CI}, \\operatorname{tr}) become normal text;
    asterisk and set-minus become proper operator characters."""
    M = "{%s}" % ns["m"]

    def style(r):
        rpr = r.find("m:rPr", ns)
        sty = rpr.find("m:sty", ns) if rpr is not None else None
        scr = rpr.find("m:scr", ns) if rpr is not None else None
        return rpr, sty, (sty.get(M + "val") if sty is not None else None), (scr.get(M + "val") if scr is not None else None)

    def is_upright_word(r):
        _, _, st, sc = style(r)
        t = r.find("m:t", ns)
        return st == "p" and sc is None and t is not None and t.text and re.fullmatch(r"[A-Za-z]+", t.text)

    # merge runs of single upright letters produced for \mathrm{...}
    for parent in list(el.iter()):
        kids = list(parent)
        i = 0
        while i < len(kids) - 1:
            a, b = kids[i], kids[i + 1]
            if a.tag == M + "r" and b.tag == M + "r" and is_upright_word(a) and is_upright_word(b):
                a.find("m:t", ns).text += b.find("m:t", ns).text
                parent.remove(b)
                kids.pop(i + 1)
            else:
                i += 1
    for r in el.iter(M + "r"):
        t = r.find("m:t", ns)
        if t is None or not t.text:
            continue
        rpr, sty, st, sc = style(r)
        t.text = t.text.replace("*", "\u2217").replace("\u2223", "|").replace("\\", "\u2216")
        if sc in ("script", "double-struck"):
            t.text = "".join(styled_math(c, sc) for c in t.text)
            rpr.remove(rpr.find("m:scr", ns))
        elif st in ("b", "bi"):
            t.text = "".join(bold_math(c) for c in t.text)
            sty.set(M + "val", "p")
        elif st == "p" and re.fullmatch(r"[A-Za-z]+(?: [A-Za-z]+)*|\|", t.text):
            rpr.remove(sty)  # m:nor and m:sty are alternatives in the OMML schema
            etree.SubElement(rpr, M + "nor")


def latex_to_omml(snippets: list[tuple[str, bool]]) -> list[str]:
    """Convert LaTeX snippets (tex, is_display) to OMML XML strings in one pandoc call."""
    import tempfile
    import zipfile
    if not snippets:
        return []
    if not shutil.which("pandoc"):
        sys.exit("FAILED: pandoc is required to convert LaTeX equations (apt-get install pandoc)")
    md = "\n\n".join(f"$${t}$$" if d else f"${t}$" for t, d in snippets)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "m.docx"
        res = subprocess.run(["pandoc", "--fail-if-warnings", "-f", "markdown", "-o", str(out)],
                             input=md, text=True, capture_output=True)
        if res.returncode:
            sys.exit("FAILED: LaTeX conversion: " + res.stderr.strip())
        root = etree.fromstring(zipfile.ZipFile(out).read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
          "m": "http://schemas.openxmlformats.org/officeDocument/2006/math"}
    paras = root.findall(".//w:body/w:p", ns)
    found = []
    for (tex, disp), p in zip(snippets, paras):
        el = p.find("m:oMathPara", ns) if disp else p.find("m:oMath", ns)
        if el is None:
            sys.exit(f"FAILED: no OMML produced for: {tex[:60]}")
        polish_omml(el, ns)
        found.append(etree.tostring(el, encoding="unicode"))
    if len(found) != len(snippets):
        sys.exit("FAILED: equation count mismatch after LaTeX conversion")
    return found


def prose_paragraphs(ch, sub):
    path = PROSE.get((ch, sub))
    if not path or not path.exists():
        return None
    body = "\n".join(path.read_text(encoding="utf-8").strip().splitlines()[1:]).strip()
    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]


def section_texts(ch, sub, items):
    pr = prose_paragraphs(ch, sub)
    return ("prose", pr) if pr is not None else ("bullets", items)


def fingerprint(doc) -> str:
    import hashlib
    from docx.oxml.ns import qn
    body = doc.element.body
    texts = [t.text or "" for t in body.iter(qn("w:t"), "{http://schemas.openxmlformats.org/officeDocument/2006/math}t")]
    return hashlib.sha256("\n".join(texts).encode("utf-8")).hexdigest()


def initials(given: str) -> str:
    parts = re.split(r"[\s\-]+", given.strip())
    return " ".join(p[0] + "." for p in parts if p and p[0].isalpha())


def ieee_authors(auth: str) -> str:
    names = []
    for a in [x.strip() for x in auth.split(";") if x.strip()]:
        fam, _, giv = a.partition(",")
        giv = giv.strip()
        names.append(f"{initials(giv)} {fam.strip()}".strip() if giv and not re.fullmatch(r"([A-Z]\.\s?)+", giv)
                     else f"{giv} {fam.strip()}".strip())
    if len(names) > 6:
        return names[0] + " et al."
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + (", and " if len(names) > 2 else " and ") + names[-1]


def ieee_entry(r: dict) -> str:
    parts = [f"{ieee_authors(r['Authors'])}, \u201c{r['Title'].rstrip('.')},\u201d {r['Journal']}"]
    if r["Volume"]:
        parts.append(f"vol. {r['Volume']}")
    if r["Issue"]:
        parts.append(f"no. {r['Issue']}")
    pg = r["Pages/article no."]
    if pg:
        parts.append(("pp. " if "-" in pg else "Art. no. ") + pg.replace("-", "\u2013"))
    parts.append(str(r["Year"]))
    return ", ".join(parts) + f", doi: {r['DOI']}."


def main() -> int:
    import argparse
    from docx import Document
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    if OUT.exists() and not args.force:
        old = Document(str(OUT))
        stored = (old.core_properties.comments or "").replace("gen-sha256:", "")
        if stored and stored != fingerprint(old):
            sys.exit("STOP: the main file was edited outside the generator. Merge the edits into the sources "
                     "(manuscripts/src/*, scripts/build_outline_v2.py) before rebuilding, or rerun with --force.")
    refs = {r["Stable ID"]: r for r in csv.DictReader(open(ROOT / "references/final/REFERENCE_MASTER_FINAL.csv", encoding="utf-8-sig"))}
    order, problems = [], []
    for ch, sub, items in OUTLINE:
        for b in section_texts(ch, sub, items)[1]:
            b = strip_math(b)
            keys = CITE.findall(b)
            if re.search(r"(\{[A-Z0-9\-]+\}\s*){3,}", b):
                problems.append(f"> 2 adjacent citations: {b[:60]}")
            for k in keys:
                if k not in refs:
                    problems.append(f"unknown key {k}")
                elif k not in order:
                    order.append(k)
    num = {k: i + 1 for i, k in enumerate(order)}
    uncited = sorted(set(refs) - set(order))
    if uncited:
        problems.append(f"uncited: {uncited}")
    if problems:
        sys.exit("FAILED: " + " | ".join(problems))

    def render(text: str) -> str:
        text = re.sub(r"\}\s+\{", "}{", text)
        text = re.sub(r"\{([A-Z0-9\-]+)\}\{([A-Z0-9\-]+)\}", lambda m: ", ".join(f"[{n}]" for n in sorted((num[m.group(1)], num[m.group(2)]))), text)
        text = CITE.sub(lambda m: f"[{num[m.group(1)]}]", text)
        return EQREF.sub(lambda m: f"({eqnum[m.group(1)]})", text)

    # Collect LaTeX in document order: numbered display equations and inline math.
    snippets, eqnum = [], {}
    for ch, sub, items in OUTLINE:
        kind, texts = section_texts(ch, sub, items)
        if kind != "prose":
            continue
        for b in texts:
            m = DISPLAY.match(b)
            if m:
                if m.group(2) in eqnum:
                    sys.exit(f"FAILED: duplicate equation label {m.group(2)}")
                eqnum[m.group(2)] = len(eqnum) + 1
                snippets.append((m.group(1).strip(), True))
            elif not b.startswith("Table:"):
                snippets.extend((t.strip(), False) for t in INLINE.findall(b))
    for ch, sub, items in OUTLINE:
        for b in section_texts(ch, sub, items)[1]:
            for lab in EQREF.findall(b):
                if lab not in eqnum:
                    sys.exit(f"FAILED: reference to unknown equation label {lab}")
    omml = dict(zip(snippets, latex_to_omml(snippets)))

    def add_text_with_math(para, line):
        pos = 0
        for m in INLINE.finditer(line):
            if m.start() > pos:
                set_run_font(para.add_run(render(line[pos:m.start()])))
            para._p.append(parse_xml(omml[(m.group(1).strip(), False)]))
            pos = m.end()
        if pos < len(line):
            set_run_font(para.add_run(render(line[pos:])))

    def add_equation(tex, label):
        side = 1.4
        t = doc.add_table(rows=1, cols=3)
        t.autofit = False
        for cell, w in zip(t.rows[0].cells, (side, TEXT_WIDTH_CM - 2 * side, side)):
            cell.width = Cm(w)
        for gc, w in zip(t._tbl.tblGrid.iterchildren(), (side, TEXT_WIDTH_CM - 2 * side, side)):
            gc.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}w", str(int(w / 2.54 * 1440)))
        mid, right = t.rows[0].cells[1].paragraphs[0], t.rows[0].cells[2].paragraphs[0]
        mid.alignment = WD_ALIGN_PARAGRAPH.CENTER
        mid._p.append(parse_xml(omml[(tex, True)]))
        right.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        set_run_font(right.add_run(f"({eqnum[label]})"))
        for c in t.rows[0].cells:
            pf = c.paragraphs[0].paragraph_format
            pf.space_before, pf.space_after = Cm(0.1), Cm(0.1)
            c.vertical_alignment = 1  # center

    counters = {"table": 0}

    def add_table(block):
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        cap = lines[0][len("Table:"):].strip()
        rows = [[render(c.strip()) for c in ln.strip("|").split("|")] for ln in lines[1:]]
        counters["table"] += 1
        para = doc.add_paragraph(style="Caption")
        para.paragraph_format.keep_with_next = True
        set_run_font(para.add_run(f"Table {counters['table']}. "), size=10, bold=True)
        set_run_font(para.add_run(render(cap)), size=10)
        lens = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
        lens = [min(max(L, 8), 40) for L in lens]
        widths = [TEXT_WIDTH_CM * L / sum(lens) for L in lens]
        table(doc, rows[0], rows[1:], widths)
        doc.add_paragraph(style="Normal").paragraph_format.space_after = Cm(0.1)

    md = (ROOT / "manuscripts/02_ABSTRACT_KEYWORDS.md").read_text(encoding="utf-8")
    abstract = md.split("## Abstract")[1].split("## Keywords")[0].strip()
    keywords = md.split("## Keywords")[1].split("##")[0].strip()

    doc = setup_document()
    hp = doc.sections[0].header.paragraphs[0]
    for r in hp.runs:
        r.text = ""
    r = hp.add_run("HUMAN_ROBOT_ATTRACTION_Q1 · Main manuscript file · draft, not for citation")
    set_run_font(r, size=8, italic=True)
    p = doc.add_paragraph(style="Title")
    set_run_font(p.add_run(TITLE), size=16, bold=True)
    heading(doc, "ABSTRACT", 1)
    p = doc.add_paragraph(style="Normal")
    set_run_font(p.add_run(abstract))
    p = doc.add_paragraph(style="Normal")
    set_run_font(p.add_run("Keywords: "), bold=True)
    set_run_font(p.add_run(keywords))

    current = None
    for ch, sub, items in OUTLINE:
        if ch != current:
            heading(doc, ch, 1)
            current = ch
        if sub:
            heading(doc, sub, 2)
        kind, texts = section_texts(ch, sub, items)
        for b in texts:
            if kind == "bullets":
                para = doc.add_paragraph(style="List Bullet")
                set_run_font(para.add_run(render(b)))
                para.style.font.color.rgb = None
                continue
            m = DISPLAY.match(b)
            if m:
                add_equation(m.group(1).strip(), m.group(2))
                continue
            if b.startswith("Table:"):
                add_table(b)
                continue
            for line in b.splitlines():
                line = line.strip()
                para = doc.add_paragraph(style="Normal")
                if re.match(r"RQ\d\.", line):
                    line = render(line)
                    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    rq, _, rest = line.partition(" ")
                    set_run_font(para.add_run(rq + " "), bold=True)
                    set_run_font(para.add_run(rest))
                else:
                    add_text_with_math(para, line)
    heading(doc, "REFERENCES", 1)
    for k in order:
        para = doc.add_paragraph(style="Normal")
        para.paragraph_format.left_indent = para.paragraph_format.left_indent
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        set_run_font(para.add_run(f"[{num[k]}] {ieee_entry(refs[k])}"), size=10)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.core_properties.comments = "gen-sha256:" + fingerprint(doc)
    doc.save(OUT)
    with open(MAP, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["IEEE number", "Stable ID", "DOI", "First cited in"])
        for k in order:
            first = next(s or ch for ch, s, items in OUTLINE for b in section_texts(ch, s, items)[1] if "{" + k + "}" in strip_math(b))
            w.writerow([num[k], k, refs[k]["DOI"], first])
    soffice = shutil.which("soffice")
    if soffice:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(OUT.parent), str(OUT)],
                       capture_output=True, timeout=300)
    n_sub = sum(1 for _, s, _ in OUTLINE if s)
    words = len(re.findall(r"[A-Za-z0-9’'\-–]+", abstract))
    prose = [f"{ch if not sub else sub}" for (ch, sub) in PROSE if prose_paragraphs(ch, sub)]
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(order)} references cited, {n_sub} subsections, abstract {words} words, "
          f"keywords {len(keywords.split(';'))}; {len(eqnum)} numbered equations, {counters['table']} tables; "
          f"prose sections: {prose}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

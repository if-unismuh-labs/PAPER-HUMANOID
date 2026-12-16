#!/usr/bin/env python3
"""Validate manuscripts/01_PAPER_OUTLINE.docx (STEP 01 quality control).

Usage:
    python scripts/validate_outline.py [--no-render] [--docx PATH]

Checks structure, integrity safeguards, formatting, registry consistency, and (optionally)
renders the DOCX to PDF/PNG with LibreOffice + poppler. Writes reports/STEP_01_VALIDATION.json.
Exit code 0 = all checks passed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "manuscripts" / "01_PAPER_OUTLINE.docx"
PDF = ROOT / "manuscripts" / "01_PAPER_OUTLINE.pdf"
RENDER_DIR = ROOT / "reports" / "render"
REPORT = ROOT / "reports" / "STEP_01_VALIDATION.json"

EXPECTED_H1 = [
    "AUTHOR INFORMATION", "ABSTRACT", "KEYWORDS", "I. INTRODUCTION", "II. LITERATURE REVIEW",
    "III. RESEARCH METHODOLOGY", "IV. RESULTS", "V. DISCUSSION", "VI. CONCLUSION",
    "DECLARATIONS", "DATA AVAILABILITY", "CODE AVAILABILITY", "REFERENCES",
]
EXPECTED_H2 = {
    "II. LITERATURE REVIEW": [
        "2.1 Human–Robot Attraction and Social Interaction",
        "2.2 Physiological, Emotional, and Behavioral Responses to Robots",
        "2.3 Cross-Modal Response Discordance and Attraction Measurement",
        "2.4 Multimodal Explainable Learning and Research Gaps"],
    "III. RESEARCH METHODOLOGY": [
        "3.1 Research Framework and Study Design",
        "3.2 Data Sources, Eligibility, and Dataset Characteristics",
        "3.3 Construct Validation and Cross-Study Harmonization",
        "3.4 Physiological Signal Processing and Feature Engineering",
        "3.5 Multimodal Human–Robot Attraction Modelling",
        "3.6 Uncertainty-Aware Attraction Discordance Quantification",
        "3.7 Explainable Learning and Statistical Analysis",
        "3.8 Experimental Protocol, Robustness, and Generalization"],
    "IV. RESULTS": [
        "4.1 Dataset Characteristics and Quality Assessment",
        "4.2 Psychometric and Cross-Modal Association Analysis",
        "4.3 Unimodal and Multimodal Predictive Performance",
        "4.4 Attraction Response Discordance and HRA-DI Validation",
        "4.5 Attraction-Specific Discrimination and Competing Explanations",
        "4.6 Explainable Feature Contributions and Cross-Modal Interactions",
        "4.7 Generalization, Ablation, and Robustness Analysis",
        "4.8 Predictive Uncertainty and Individual Heterogeneity"],
    "V. DISCUSSION": [
        "5.1 Interpretation of Principal Findings",
        "5.2 Comparison with Previous Studies",
        "5.3 Theoretical, Mathematical, and Computational Contributions",
        "5.4 Practical and Ethical Implications",
        "5.5 Limitations and Future Research"],
}
REQUIRED_FIELDS = ["Scientific purpose", "Planned content", "Research question alignment",
                   "Candidate novelty alignment", "Required evidence",
                   "Planned equations, figures, and tables", "Dependencies on datasets and experimental results"]

results: list[dict] = []


def check(name: str, ok: bool, detail: str = "") -> bool:
    results.append({"check": name, "passed": bool(ok), "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    return ok


def expand_rq(text: str) -> set[str]:
    found = set(re.findall(r"RQ([1-6])\b", text))
    for a, b in re.findall(r"RQ([1-6])\s*[–-]\s*RQ([1-6])", text):
        found |= {str(k) for k in range(int(a), int(b) + 1)}
    return {f"RQ{k}" for k in found}


def expand_n(text: str) -> set[str]:
    found = set(re.findall(r"N0([1-6])\b", text))
    for a, b in re.findall(r"N0([1-6])\s*[–-]\s*N0([1-6])", text):
        found |= {str(k) for k in range(int(a), int(b) + 1)}
    return {f"N0{k}" for k in found}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--docx", type=Path, default=None, help="validate another DOCX (default: outline)")
    args = ap.parse_args()
    global DOCX
    if args.docx is not None:
        DOCX = args.docx.resolve()

    # 1. Container validity
    if not check("DOCX exists", DOCX.exists(), os.path.relpath(DOCX, ROOT)):
        return finish()
    with zipfile.ZipFile(DOCX) as z:
        bad = z.testzip()
        check("DOCX zip integrity", bad is None, f"corrupt member: {bad}" if bad else "OK")
        xml_ok = True
        for n in z.namelist():
            if n.endswith(".xml") or n.endswith(".rels"):
                try:
                    etree.fromstring(z.read(n))
                except etree.XMLSyntaxError as e:
                    xml_ok = False
                    check(f"XML parse {n}", False, str(e))
        check("All XML parts well-formed", xml_ok)
        doc_xml = etree.fromstring(z.read("word/document.xml"))
    doc = Document(str(DOCX))
    check("DOCX opens with python-docx", True)

    paras = doc.paragraphs
    full_text = "\n".join(p.text for p in paras)
    table_text = "\n".join(c.text for t in doc.tables for r in t.rows for c in r.cells)
    all_text = full_text + "\n" + table_text

    # 2. Heading structure
    h1 = [p.text.strip() for p in paras if p.style.name == "Heading 1"]
    h2 = [p.text.strip() for p in paras if p.style.name == "Heading 2"]
    check("Title paragraph uses Title style", any(p.style.name == "Title" for p in paras[:3]))
    check("Top-level headings exact and ordered", h1 == EXPECTED_H1, f"{len(h1)} Heading 1")
    main_sections = [h for h in h1 if re.match(r"^(I|II|III|IV|V|VI)\. ", h)]
    check("Six main manuscript sections", len(main_sections) == 6, ", ".join(main_sections))
    check("Subsections ≤ 25", len(h2) <= 25, f"{len(h2)} subsections")
    expected_h2 = [s for v in EXPECTED_H2.values() for s in v]
    check("Subsection titles exact and ordered", h2 == expected_h2)
    check("Other heading levels unused", not any(p.style.name.startswith("Heading") and p.style.name not in
                                               ("Heading 1", "Heading 2") for p in paras))

    # Section segmentation
    blocks: dict[str, list[str]] = {}
    cur = None
    for p in paras:
        if p.style.name in ("Heading 1", "Heading 2"):
            cur = p.text.strip(); blocks[cur] = []
        elif cur:
            blocks[cur].append(p.text)
    intro_idx = h1.index("I. INTRODUCTION")
    concl_idx = h1.index("VI. CONCLUSION")
    # no H2 between Introduction and Literature Review, nor between Conclusion and Declarations
    seq = [(p.style.name, p.text.strip()) for p in paras if p.style.name in ("Heading 1", "Heading 2")]
    def h2_after(h):
        i = seq.index(("Heading 1", h)); n = 0
        for s, _ in seq[i + 1:]:
            if s == "Heading 1": break
            n += 1
        return n
    check("Introduction has no subsections", h2_after("I. INTRODUCTION") == 0)
    check("Conclusion has no subsections", h2_after("VI. CONCLUSION") == 0)

    # 3. Required planning fields per subsection + intro + conclusion
    missing = []
    for h in expected_h2 + ["I. INTRODUCTION", "VI. CONCLUSION"]:
        txt = "\n".join(blocks.get(h, []))
        for f in REQUIRED_FIELDS:
            if f + ":" not in txt:
                missing.append(f"{h}: {f}")
    check("All subsections contain the 7 required planning fields", not missing, "; ".join(missing[:5]))

    # 4. Novelties and RQs
    check("All six candidate novelties present", all(f"N0{k}" in all_text for k in range(1, 7)))
    check("All six research questions present", all(f"RQ{k}" in all_text for k in range(1, 7)))
    method_rq, results_rq, method_n = set(), set(), set()
    for h in EXPECTED_H2["III. RESEARCH METHODOLOGY"]:
        t = "\n".join(blocks[h]); method_rq |= expand_rq(t); method_n |= expand_n(t)
    for h in EXPECTED_H2["IV. RESULTS"]:
        results_rq |= expand_rq("\n".join(blocks[h]))
    allrq = {f"RQ{k}" for k in range(1, 7)}
    check("Every RQ mapped to methodology", method_rq >= allrq, f"missing {sorted(allrq - method_rq)}")
    check("Every RQ mapped to planned results evidence", results_rq >= allrq, f"missing {sorted(allrq - results_rq)}")
    check("Every novelty mapped to methodology", method_n >= {f"N0{k}" for k in range(1, 7)},
          f"found {sorted(method_n)}")

    # 5. Page budget
    pb = None
    for t in doc.tables:
        if t.rows[0].cells[0].text.strip() == "Manuscript part":
            pb = t
    if check("Page budget table present", pb is not None):
        vals = [float(r.cells[1].text) for r in pb.rows[1:-1]]
        total = float(pb.rows[-1].cells[1].text)
        check("Page budget rows sum to 38", sum(vals) == 38 and total == 38, f"sum={sum(vals):g}, total row={total:g}")
        check("Page budget ≤ 40 ceiling", total <= 40)
    sub_pages = {}
    for h, lines in blocks.items():
        m = re.search(r"Page allocation: ([\d.]+) page", "\n".join(lines))
        if m and h in expected_h2:
            sub_pages[h] = float(m.group(1))
    for ch, expected in [("II. LITERATURE REVIEW", 5), ("III. RESEARCH METHODOLOGY", 9),
                         ("IV. RESULTS", 10), ("V. DISCUSSION", 5)]:
        s = sum(sub_pages[h] for h in EXPECTED_H2[ch])
        check(f"Subsection pages sum to chapter budget ({ch})", abs(s - expected) < 1e-9, f"{s:g}/{expected}")

    # 6. Fabrication safeguards
    doi = re.findall(r"\b10\.\d{4,9}/\S+", all_text)
    check("No DOI strings", not doi, str(doi[:3]))
    cites = re.findall(r"\[\d+(?:[,–-]\s*\d+)*\]", all_text)
    check("No numbered citations (no bibliography at STEP 01)", not cites, str(cites[:3]))
    etal = re.findall(r"et al\.|\(\s*(?:19|20)\d\d\s*\)", all_text)
    check("No author–year citations", not etal, str(etal[:3]))
    metric_pat = re.compile(r"\b(accuracy|AUROC|AUC|F1|R²|R2|RMSE|MAE|QWK|p)\s*(=|<|>|of)\s*0?\.\d|\d+(\.\d+)?\s*%", re.I)
    res_hits = []
    for h in EXPECTED_H2["IV. RESULTS"] + ["VI. CONCLUSION"]:
        for line in blocks[h]:
            if metric_pat.search(line):
                res_hits.append(line[:80])
    check("No numeric results in Results/Conclusion", not res_hits, "; ".join(res_hits[:3]))
    claim_pat = re.compile(r"\b(novel|for the first time|first study|state-of-the-art|outperform\w*|"
                           r"unprecedented|significantly (better|higher|improv\w*)|we (found|show|demonstrate))\b", re.I)
    claims = [l[:90] for l in full_text.split("\n") + table_text.split("\n")
              if claim_pat.search(l) and not re.search(r"candidate|provisional|not claimed|not verified|pending", l, re.I)]
    check("No unsupported novelty/result claims", not claims, "; ".join(claims[:3]))
    check("HRA-DI marked provisional", re.search(r"HRA-DI[^\n]*(provisional|candidate)|"
                                                 r"(provisional|candidate)[^\n]*HRA-DI", all_text) is not None)

    # 7. Formatting
    sec = doc.sections[0]
    check("A4 page size", abs(sec.page_width - Cm(21.0)) < Cm(0.05) and abs(sec.page_height - Cm(29.7)) < Cm(0.05))
    margins = [sec.left_margin, sec.right_margin, sec.top_margin, sec.bottom_margin]
    check("Margins 2.54 cm", all(abs(m - Cm(2.54)) < Cm(0.02) for m in margins))
    st = doc.styles
    spec = {"Normal": (12, None), "Title": (16, True), "Heading 1": (14, True), "Heading 2": (12, True)}
    fmt_ok = []
    for name, (size, bold) in spec.items():
        s = st[name]
        ok = s.font.name == "Times New Roman" and s.font.size == Pt(size) and (bold is None or s.font.bold == bold)
        fmt_ok.append(ok)
        check(f"Style {name}: Times New Roman {size} pt" + (" bold" if bold else ""), ok)
    check("Normal line spacing 1.15", abs((st["Normal"].paragraph_format.line_spacing or 0) - 1.15) < 1e-6)
    fonts = {r.font.name for p in paras for r in p.runs if r.font.name}
    check("All explicit run fonts are Times New Roman", fonts <= {"Times New Roman"}, str(fonts))
    ftr_xml = etree.tostring(sec.footer._element).decode()
    check("Automatic page numbering (PAGE field in footer)", "PAGE" in ftr_xml and "fldChar" in ftr_xml)
    caps = [p for p in paras if p.style.name == "Caption"]
    check("Captions use Caption style with SEQ fields",
          len(caps) >= 2 and all("SEQ" in etree.tostring(p._p).decode() for p in caps), f"{len(caps)} captions")
    empty_runs = sum(1 for i in range(1, len(paras)) if not paras[i].text.strip() and not paras[i - 1].text.strip()
                     and not paras[i]._p.findall(".//" + qn("w:drawing")) and not paras[i - 1]._p.findall(".//" + qn("w:drawing")))
    check("No consecutive empty paragraphs", empty_runs == 0, f"{empty_runs}")
    breaks = doc_xml.findall(".//" + qn("w:br"))
    check("No manual page breaks", not [b for b in breaks if b.get(qn("w:type")) == "page"])

    # 8. Equations and registries
    m_ns = "http://schemas.openxmlformats.org/officeDocument/2006/math"
    omaths = doc_xml.findall(f".//{{{m_ns}}}oMath")
    check("Editable OMML equations ≥ 10", len(omaths) >= 10, f"{len(omaths)} equations")
    eq_reg = (ROOT / "docs" / "EQUATION_REGISTRY.md").read_text(encoding="utf-8")
    reg_ids = set(re.findall(r"^\| (E\d\d) \|", eq_reg, re.M))
    doc_eq_ids = set(re.findall(r"\((E\d\d)\)", full_text))
    check("Equation registry ≥ 10 entries (target 15–25)", len(reg_ids) >= 10, f"{len(reg_ids)} entries")
    check("Rendered equation IDs exist in registry", doc_eq_ids <= reg_ids, f"doc={sorted(doc_eq_ids)}")
    ref_ids = set(re.findall(r"\bE\d\d\b", all_text))
    check("All equation IDs cited in outline exist in registry", ref_ids <= reg_ids, f"unknown {sorted(ref_ids - reg_ids)}")
    ft_reg = (ROOT / "docs" / "FIGURE_TABLE_REGISTRY.md").read_text(encoding="utf-8")
    figs = {f"F{k:02d}" for k in range(1, 15)}; tabs = {f"T{k:02d}" for k in range(1, 15)}
    check("Figures F01–F14 in registry", figs <= set(re.findall(r"\bF\d\d\b", ft_reg)))
    check("Tables T01–T14 in registry", tabs <= set(re.findall(r"\bT\d\d\b", ft_reg)))
    check("Figures F01–F14 referenced in outline", figs <= set(re.findall(r"\bF\d\d\b", all_text)),
          f"missing {sorted(figs - set(re.findall(r'F[0-9][0-9]', all_text)))}")
    check("Tables T01–T14 referenced in outline", tabs <= set(re.findall(r"\bT\d\d\b", all_text)),
          f"missing {sorted(tabs - set(re.findall(r'T[0-9][0-9]', all_text)))}")
    imgs = doc_xml.findall(".//" + qn("w:drawing"))
    check("Only conceptual figures embedded (F01, F02)", len(imgs) == 2, f"{len(imgs)} images")
    pend = re.findall(r"PENDING-EXPERIMENT", ft_reg)
    check("Result figures marked pending experiments in registry", len(pend) >= 10, f"{len(pend)} pending")

    # 9. No prohibited data/model artefacts
    def payload(d):
        return [p for p in (ROOT / d).rglob("*") if p.is_file() and p.name != ".gitkeep"]
    art = sum((payload(d) for d in ["data", "models", "checkpoints", "experiments", "results"]), [])
    check("No datasets, models, checkpoints, or results present", not art, str([str(a) for a in art[:3]]))

    # 10. Rendering
    if not args.no_render:
        render()
    return finish()


def render():
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not check("LibreOffice available for rendering", soffice is not None):
        return
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", tmp, str(DOCX)],
                       check=False, capture_output=True, timeout=300)
        out = Path(tmp) / (DOCX.stem + ".pdf")
        if not check("DOCX rendered to PDF", out.exists()):
            return
        shutil.copy(out, PDF)
    info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    size = re.search(r"Page size:\s+([^\n]+)", info).group(1)
    check("Rendered page count recorded", pages > 0, f"{pages} pages; {size}")
    check("Rendered page size A4", "595.3" in size or "A4" in size, size)
    blank = []
    for i in range(1, pages + 1):
        t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), str(PDF), "-"], capture_output=True, text=True).stdout
        if len(re.sub(r"\s|\d|/", "", t.replace("HUMAN_ROBOT_ATTRACTION_Q1", ""))) < 120:
            blank.append(i)
    check("No blank or near-empty pages", not blank, f"{blank}")
    fonts = subprocess.run(["pdffonts", str(PDF)], capture_output=True, text=True).stdout
    tnr = "TimesNewRoman" in fonts.replace(" ", "")
    results.append({"check": "Font used in render", "passed": True,
                    "detail": "Times New Roman" if tnr else "Times New Roman unavailable; substituted (metric-compatible) — verify in MS Word"})
    print("[INFO] Render font: " + results[-1]["detail"])
    RENDER_DIR.mkdir(parents=True, exist_ok=True)
    for old in RENDER_DIR.glob("page-*.png"):
        old.unlink()
    subprocess.run(["pdftoppm", "-r", "70", "-png", str(PDF), str(RENDER_DIR / "page")], check=False)
    results.append({"check": "Page images", "passed": True, "detail": str(RENDER_DIR.relative_to(ROOT))})


def finish() -> int:
    passed = sum(r["passed"] for r in results)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({"passed": passed, "total": len(results), "checks": results}, indent=2,
                                 ensure_ascii=False), encoding="utf-8")
    print(f"\n{passed}/{len(results)} checks passed → {REPORT.relative_to(ROOT)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())

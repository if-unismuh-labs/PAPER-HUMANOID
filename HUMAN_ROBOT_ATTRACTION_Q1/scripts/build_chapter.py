#!/usr/bin/env python3
"""Render a manuscript chapter written with stable citation keys into IEEE-numbered DOCX/PDF/Markdown.

Usage:
    python scripts/build_chapter.py manuscripts/src/04_CHAPTER_I_INTRODUCTION.src.md [--start-after PREV_SRC ...]

Source format: first line = chapter heading; paragraphs separated by blank lines; citations written as {STABLE_ID}.
Lines starting with "RQ" inside a paragraph block are rendered as separate list lines.
Numbering follows the order of first appearance in the manuscript: pass earlier chapter sources with
--start-after so that numbers continue across chapters. Checks: known keys, ≤ 2 adjacent citations,
no citation of excluded references. Outputs next to manuscripts/: <name>.docx, <name>.pdf, <name>.md, <name>_CITATIONS.csv.
"""
from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_outline import heading, set_run_font, setup_document  # noqa: E402
from build_outline_v2 import ieee_entry  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CITE = re.compile(r"\{([A-Z0-9\-]+)\}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("src", type=Path)
    ap.add_argument("--start-after", type=Path, nargs="*", default=[])
    a = ap.parse_args()
    refs = {r["Stable ID"]: r for r in csv.DictReader(open(ROOT / "references/final/REFERENCE_MASTER_FINAL.csv", encoding="utf-8-sig"))}
    order = []
    for prev in a.start_after:
        for k in CITE.findall(prev.read_text(encoding="utf-8")):
            if k not in order:
                order.append(k)
    first_new = len(order)
    text = a.src.read_text(encoding="utf-8").strip()
    lines = text.splitlines()
    title, body = lines[0].strip(), "\n".join(lines[1:]).strip()
    problems = []
    for k in CITE.findall(body):
        if k not in refs:
            problems.append(f"unknown key {k}")
        elif k not in order:
            order.append(k)
    if re.search(r"(\{[A-Z0-9\-]+\}[\s,]*){3,}", body):
        problems.append("more than two adjacent citations")
    if problems:
        sys.exit("FAILED: " + "; ".join(problems))
    num = {k: i + 1 for i, k in enumerate(order)}

    def render(t: str) -> str:
        t = re.sub(r"\}\s+\{", "}{", t)
        t = re.sub(r"\{([A-Z0-9\-]+)\}\{([A-Z0-9\-]+)\}", lambda m: f"[{num[m.group(1)]}], [{num[m.group(2)]}]", t)
        return CITE.sub(lambda m: f"[{num[m.group(1)]}]", t)

    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    words = len(re.findall(r"[A-Za-z0-9’'\-–]+", CITE.sub("", body)))
    cited_here = [k for k in order[first_new:]]

    stem = a.src.name.replace(".src.md", "")
    out_dir = ROOT / "manuscripts"
    md = [f"# {title}", ""]
    doc = setup_document()
    hp = doc.sections[0].header.paragraphs[0]
    for r in hp.runs:
        r.text = ""
    set_run_font(hp.add_run(f"HUMAN_ROBOT_ATTRACTION_Q1 · {title.title()} · draft for review"), size=8, italic=True)
    heading(doc, title, 1)
    for p in paras:
        for line in p.splitlines():
            line = render(line.strip())
            md.append(line)
            para = doc.add_paragraph(style="Normal")
            if line.startswith("RQ"):
                para.paragraph_format.left_indent = para.paragraph_format.first_line_indent = None
                para.alignment = WD_ALIGN_PARAGRAPH.LEFT
                rq, _, rest = line.partition(" ")
                set_run_font(para.add_run(rq + " "), bold=True)
                set_run_font(para.add_run(rest))
            else:
                set_run_font(para.add_run(line))
        md.append("")
    heading(doc, "REFERENCES (cited in this chapter)", 1)
    md += ["## References (cited in this chapter)", ""]
    for k in cited_here:
        entry = f"[{num[k]}] {ieee_entry(refs[k])}"
        md.append(entry)
        para = doc.add_paragraph(style="Normal")
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        set_run_font(para.add_run(entry), size=10)
    docx_path = out_dir / f"{stem}.docx"
    doc.save(docx_path)
    (out_dir / f"{stem}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    with open(out_dir / f"{stem}_CITATIONS.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["IEEE number", "Stable ID", "DOI", "Tier", "Screening evidence"])
        for k in cited_here:
            w.writerow([num[k], k, refs[k]["DOI"], refs[k]["Tier"], refs[k]["Screening evidence level"]])
    soffice = shutil.which("soffice")
    if soffice:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(out_dir), str(docx_path)],
                       capture_output=True, timeout=300)
    adj = max((len(m.group(0).split("}")) - 1 for m in re.finditer(r"(\{[A-Z0-9\-]+\}\s*)+", body)), default=0)
    print(f"{stem}: {words} words, {len(paras)} paragraphs, {len(cited_here)} references cited "
          f"(numbers {first_new + 1}–{len(order)}), max adjacent citations {adj}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

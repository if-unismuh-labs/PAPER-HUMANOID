# HUMAN_ROBOT_ATTRACTION_Q1

**Working title:** *Decoding the Physiological, Emotional, and Behavioral Foundations of Human Attraction to Robots through Explainable Machine Learning*

Target: Scopus Q1 (alternative Q2) · 30–40 pages (planning target 38, ceiling 40) · IEEE numbered citations.

Current stage: **STEP 01 — Paper Outline Development** (see `PROGRESS.md`).

## Repository layout

```
HUMAN_ROBOT_ATTRACTION_Q1/
├── AGENTS.md                 # operating rules for AI agents
├── MASTER_RESEARCH_PLAN.md   # scientific plan, RQs, novelties, page budget, stages
├── RESEARCH_PROTOCOL.md      # methodological protocol and integrity safeguards
├── PROGRESS.md               # stage log
├── manuscripts/              # 01_PAPER_OUTLINE.docx (+ .pdf render)
├── docs/                     # novelty matrix, RQ mapping, equation/figure/table registries, experiment plan
├── scripts/                  # build_outline.py, validate_outline.py
├── references/               # (STEP 02+) verified bibliography
├── data/{raw,interim,processed}/  # git-ignored
├── configs/ experiments/ models/ checkpoints/ results/ figures/ tables/ logs/ reports/
```

## Reproduce the outline

```bash
cd HUMAN_ROBOT_ATTRACTION_Q1
pip install -r requirements.txt
python scripts/build_outline.py
python scripts/validate_outline.py      # optional: --no-render
```

Reference verification (Crossref + OpenAlex):

```bash
python scripts/verify_references.py ../HUMAN_ROBOT_REFERENCES_V3_49.ris
python scripts/build_reference_audit.py ../HUMAN_ROBOT_REFERENCES_V3_49.ris --relevance references/relevance_assessment_v3_49.csv
```

Final bibliography (≤ 50, REF-02):

```bash
python scripts/build_final_bibliography.py
python scripts/verify_scopus_coverage.py references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris
python scripts/build_screening_matrices.py
```

System tools for rendering: LibreOffice (`soffice`) and poppler-utils (`pdfinfo`, `pdftoppm`).
Rendering uses Liberation Serif when Times New Roman is not installed (metric-compatible); final Word compatibility must be confirmed in Microsoft Word.

## Data policy

No raw or participant-level data is committed. See `.gitignore` and `RESEARCH_PROTOCOL.md` §6.

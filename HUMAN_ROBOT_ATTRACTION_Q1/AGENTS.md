# AGENTS.md — Operating Rules for AI Agents

Project: **HUMAN_ROBOT_ATTRACTION_Q1**
Working title: *Decoding the Physiological, Emotional, and Behavioral Foundations of Human Attraction to Robots through Explainable Machine Learning*

## 1. Governance

| Role | Holder | Authority |
|---|---|---|
| Research Lead | Muh Khaidir Nur | Final approval of title, scope, contributions, stage transitions |
| Scientific Planner, Analyst, Auditor | ChatGPT | Scientific direction, review, audit of each stage |
| Technical Executor | Claude Opus 5.5 | Executes authorized stage tasks inside this repository |

- Agents must not change the title, scope, principal contributions, research questions, or publication objective without explicit Research Lead approval.
- Work is executed **stage by stage**. A new stage begins only after explicit approval recorded in `PROGRESS.md`.
- Trivial implementation decisions may be made autonomously; material scientific decisions or blockers must be escalated.

## 2. Scientific integrity rules (non-negotiable)

1. Never fabricate references, DOIs, dataset statistics, model performance, experimental findings, or conclusions.
2. Physiological activation is **never** evidence of romantic/sexual/hidden attraction, deception, or concealed intention.
3. Attraction must be distinguished from arousal, novelty, anxiety, stress, curiosity, attention, robot acceptance, and task engagement.
4. Novelties N01–N06 are **candidates**; originality claims require documented literature verification (`docs/NOVELTY_CANDIDATE_MATRIX.md`).
5. HRA-DI must not be ordinary prediction error relabelled, nor presented as a validated psychological measure without validation evidence.
6. Do not claim novelty merely for using SHAP, ensembles, multimodal fusion, or existing statistical distances.
7. Never join unrelated participants across studies, synthesize ground truth from incompatible datasets, or use arousal as a proxy label.
8. The unit of independent evidence is the **participant**, not the record, trial, or window.

## 3. Data and security rules

- Raw/interim/processed data, participant-level records, credentials, models, and checkpoints are git-ignored (see `.gitignore`).
- Restricted datasets require documented authorization (stored outside git; referenced in `references/` or `docs/`).
- Never upload sensitive participant records to third-party services.

## 4. Engineering rules

- Use relative paths only; scripts must run on Linux and Windows.
- All learned transformations (scaling, imputation, feature selection, tuning) are fit on training folds only.
- Grouped, subject-independent evaluation is mandatory; nested CV when tuning is performed.
- Every manuscript equation must match its implementation and be registered in `docs/EQUATION_REGISTRY.md`.
- Result figures/tables are generated only from logged experiments in `experiments/` and `results/`.
- Use all available CPU/GPU resources up to account limits for training; do not alter batch size, learning rate, or architecture solely for speed.

## 5. Reproducible commands

```bash
pip install -r requirements.txt
python scripts/build_outline.py      # builds manuscripts/01_PAPER_OUTLINE.docx (+ conceptual figures)
python scripts/validate_outline.py   # structural + integrity checks, renders PDF/PNG if LibreOffice exists
```

## 6. Reporting

- Reports to the Research Lead are written in **Indonesian**; manuscript content in **academic English**.
- Each stage ends with `reports/STEP_XX_COMPLETION_REPORT.md` and an updated `PROGRESS.md`.

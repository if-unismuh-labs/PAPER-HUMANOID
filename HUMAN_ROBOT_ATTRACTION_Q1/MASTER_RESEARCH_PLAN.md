# MASTER RESEARCH PLAN — HUMAN_ROBOT_ATTRACTION_Q1

Status: **Approved direction (STEP 01 planning)**. All RQs and novelties are provisional until dataset feasibility (STEP 02) and literature verification are completed.

## 1. Identity

- **Working title:** Decoding the Physiological, Emotional, and Behavioral Foundations of Human Attraction to Robots through Explainable Machine Learning
- **Domain:** Computer Science & Informatics; Human–Robot Interaction (HRI); Affective Computing; Psychophysiological Computing; Multimodal ML; Explainable AI.
- **Publication target:** Scopus Q1 (primary), Scopus Q2 (alternative). Q1 scientific and writing standard.
- **Length:** 30–40 pages; planning target 38; hard ceiling 40 (including references and declarations). Publisher requirements override at submission.

## 2. Central research problem

How are physiological, emotional, behavioral, human-related, and robot-related factors associated with human attraction toward robots — and, centrally, when and how strongly do **self-reported attraction** and **physiological/emotional/behavioral responses** diverge?

Guardrails:
- Physiological activation is not proof of romantic, sexual, hidden, or concealed attraction, nor of deception.
- Attraction must be distinguished from arousal, novelty, anxiety, stress, curiosity, attention, robot acceptance, and task engagement.
- The design is computational and observational unless eligible data support a valid causal (experimental) design.

## 3. Research questions (provisional)

| ID | Question |
|---|---|
| RQ1 | Which physiological, emotional, behavioral, human-related, and robot-related factors are associated with measured human–robot attraction? |
| RQ2 | What is the incremental predictive contribution of each eligible measurement modality? |
| RQ3 | Under what conditions do self-reported attraction and other response modalities exhibit measurable discordance? |
| RQ4 | How can cross-modal discordance be quantified while accounting for reliability, uncertainty, and competing explanations? |
| RQ5 | Which factors and cross-modal interactions are associated with individual heterogeneity and different attraction constructs? |
| RQ6 | To what extent are the models, discordance measurements, and findings robust and generalizable across individuals and studies? |

## 4. Candidate novelties (provisional, unverified)

| ID | Candidate | Tier |
|---|---|---|
| N01 | Multidimensional Human–Robot Attraction Modelling | Core |
| N02 | Subjective–Physiological–Behavioral Discordance | Core · Flagship |
| N03 | Uncertainty-Aware Human–Robot Attraction Discordance Index (HRA-DI) | Core · Flagship |
| N04 | Explainable Attraction Heterogeneity and Cross-Modal Interactions | Core |
| N05 | Attraction-Specific Discriminant Analysis | Conditional |
| N06 | Construct-Aware Cross-Study Generalization | Conditional |

Details and verification criteria: `docs/NOVELTY_CANDIDATE_MATRIX.md`.

## 5. Manuscript architecture and page budget

| Part | Planned pages |
|---|---|
| Abstract and Keywords | 1 |
| I. Introduction (no subsections) | 3 |
| II. Literature Review (2.1–2.4) | 5 |
| III. Research Methodology (3.1–3.8) | 9 |
| IV. Results (4.1–4.8) | 10 |
| V. Discussion (5.1–5.5) | 5 |
| VI. Conclusion (no subsections) | 1 |
| References and Declarations | 4 |
| **Total** | **38** (ceiling 40) |

Planned subsections: 25 (= maximum allowed).

## 6. Analytical plan summary

- **Models (≥5 families, conditional on effective N and target type):** regularized linear/logistic/ordinal regression, Elastic Net, Random Forest, gradient boosting (XGBoost/LightGBM/CatBoost), SVM, Explainable Boosting Machine. Neural nets and stacking only if sample adequacy is demonstrated.
- **Evaluation:** grouped subject-independent CV (participant as group); nested CV for tuning; leave-one-study-out for N06.
- **Statistics:** mixed-effects models, cluster (participant-level) bootstrap CIs, effect sizes, multiplicity control.
- **Explainability:** SHAP/EBM global and interaction attributions, interpreted as associations, not causes.
- **Discordance (N02/N03):** reference response distribution conditional on self-report; directional and multivariate discordance with reliability and uncertainty adjustment — formulation **provisional** (see `docs/EQUATION_REGISTRY.md`).

## 6a. Bibliography policy (REF-02)

- Hard maximum of **50 references**, including separately cited correction/erratum notices; IEEE numbering by first citation.
- Locked bibliography: `references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris` (built by `scripts/build_final_bibliography.py`).
- Planning allocation: C1 12 · C2 4 · C3 8 · C4 5 · C5 9 · C6 5 · C7 5 · C8 2 (flexible).
- Novelty status after REF-02: see `docs/NOVELTY_REASSESSMENT_MATRIX.md`; HRA-DI requirements: `docs/HRA_DI_METHODOLOGICAL_REQUIREMENTS.md`.

## 7. Feasibility gate (critical)

The title and N02/N03 require **paired** data: self-reported attraction (validated construct) and at least one physiological/emotional/behavioral modality measured **on the same participants under compatible conditions**. REF-02 full-text audit: AFFECT-HRI (R08) contains no attraction or liking measure. If STEP 02 finds no such public or authorized dataset, a **title and methodology feasibility issue** must be raised to the Research Lead before drafting Results-dependent sections.

## 8. Stage roadmap

| Stage | Content | Status |
|---|---|---|
| STEP 01 | Workspace, governance, outline DOCX, registries, build/validate scripts | In execution |
| STEP 02 | Reference acquisition and verification; preliminary Abstract + Ch. I–III; dataset acquisition (parallel) | Awaiting approval |
| STEP 03 | Data eligibility audit, construct harmonization, preprocessing | Planned |
| STEP 04 | Modelling, discordance quantification, explainability, robustness | Planned |
| STEP 05 | Results, Discussion, Conclusion drafting; figures/tables from logged results | Planned |
| STEP 06 | Full-manuscript audit, journal formatting, submission package | Planned |

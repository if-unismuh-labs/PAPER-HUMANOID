# FIGURE AND TABLE REGISTRY

Status legend: **CONCEPTUAL-DRAFT** = conceptual diagram produced at STEP 01 (no data) · **PENDING-EXPERIMENT** = requires actual results; no placeholder data permitted · **PENDING-LITERATURE** = requires verified references · **PENDING-DATA** = requires dataset audit.

## Figures

| ID | Title | Section | RQ | Novelty | Source / dependency | Status |
|---|---|---|---|---|---|---|
| F01 | Overall research methodology workflow | 3.1 | All | N01–N06 | Protocol | CONCEPTUAL-DRAFT (`figures/conceptual/F01_workflow.png`) |
| F02 | Conceptual framework of human–robot attraction | 2.1 / 3.1 | RQ1, RQ5 | N01, N05 | Literature synthesis | CONCEPTUAL-DRAFT (`figures/conceptual/F02_framework.png`) — to be refined with verified literature |
| F03 | Dataset eligibility flow and modality coverage | 4.1 | RQ6 | N06 | Dataset audit | PENDING-DATA |
| F04 | Physiological and emotional response patterns by condition | 4.2 | RQ1 | N01 | Processed features | PENDING-EXPERIMENT |
| F05 | Unimodal versus multimodal model performance | 4.3 | RQ2 | N01 | CV results | PENDING-EXPERIMENT |
| F06 | Incremental modality contribution (E20) | 4.3 | RQ2 | N01 | Ablation results | PENDING-EXPERIMENT |
| F07 | Cross-modal response concordance and discordance | 4.4 | RQ3 | N02 | Discordance analysis | PENDING-EXPERIMENT |
| F08 | HRA-DI framework and validation | 3.6 / 4.4 | RQ4 | N03 | Framework schematic + validation results | PENDING-EXPERIMENT (schematic after formula is fixed) |
| F09 | Attraction-specific discriminant analysis | 4.5 | RQ1, RQ5 | N05 | Competing-construct measures | PENDING-EXPERIMENT (conditional) |
| F10 | Global explainability (SHAP/EBM) | 4.6 | RQ1, RQ5 | N04 | Trained models | PENDING-EXPERIMENT |
| F11 | Cross-modal feature interactions (E19) | 4.6 | RQ5 | N04 | Trained models | PENDING-EXPERIMENT |
| F12 | Individual heterogeneity (participant-level profiles) | 4.8 | RQ5 | N04 | Mixed-effects / local explanations | PENDING-EXPERIMENT |
| F13 | External generalization and robustness (E21, E22) | 4.7 | RQ6 | N06 | LOSO and perturbation runs | PENDING-EXPERIMENT (conditional) |
| F14 | Predictive and measurement uncertainty (E16, E17) | 4.8 | RQ4, RQ6 | N03 | Bootstrap / uncertainty runs | PENDING-EXPERIMENT |

Planned in manuscript: 14 figures (fit within the 38-page budget at ~0.33–0.5 page each; final selection may merge F05/F06 and F10/F11 if space is constrained).

## Tables

| ID | Title | Section | RQ | Novelty | Status |
|---|---|---|---|---|---|
| T01 | Literature comparison and research gap | 2.4 | RQ1–RQ6 | N01–N06 | PENDING-LITERATURE |
| T02 | Novelty verification matrix | 2.4 / 5.3 | — | N01–N06 | PENDING-LITERATURE (template in `docs/NOVELTY_CANDIDATE_MATRIX.md`) |
| T03 | Dataset inventory and eligibility | 3.2 | RQ6 | N06 | PENDING-DATA |
| T04 | Construct and measurement dictionary | 3.3 | RQ1, RQ5 | N05, N06 | PENDING-DATA |
| T05 | Participant-level data availability (participants vs. trials vs. windows) | 4.1 | RQ6 | — | PENDING-DATA |
| T06 | Preprocessing steps and physiological signal features | 3.4 | RQ1 | N01 | PENDING-DATA |
| T07 | Model families and hyperparameter search spaces | 3.5 | RQ2 | N01 | PENDING-DATA (depends on effective N) |
| T08 | Evaluation metrics and definitions | 3.8 | RQ2, RQ6 | — | PENDING-DATA (target type) |
| T09 | Model performance (unimodal and multimodal) | 4.3 | RQ2 | N01 | PENDING-EXPERIMENT |
| T10 | Discordance method validation (HRA-DI vs. baselines) | 4.4 | RQ3, RQ4 | N02, N03 | PENDING-EXPERIMENT |
| T11 | Ablation and modality contribution | 4.3 / 4.7 | RQ2 | N01 | PENDING-EXPERIMENT |
| T12 | Statistical significance and effect sizes | 4.2 / 4.5 | RQ1, RQ5 | N04, N05 | PENDING-EXPERIMENT |
| T13 | Robustness and generalization | 4.7 | RQ6 | N06 | PENDING-EXPERIMENT |
| T14 | Research question and evidence mapping | 5.1 | RQ1–RQ6 | N01–N06 | Template drafted (`docs/RESEARCH_QUESTION_MAPPING.md`); final after results |

Policy: no figure or table in Chapters IV–VI may contain numbers until generated from logged experiments.

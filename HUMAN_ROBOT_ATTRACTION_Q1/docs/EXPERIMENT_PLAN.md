# EXPERIMENT PLAN

Status: **planned only** — no data downloaded, no models trained at STEP 01. All experiments conditional on dataset feasibility (STEP 02–03).

## 1. Unit of analysis

- Independent unit: **participant**. Report N_participants, N_trials, N_windows separately.
- Effective sample size governs model complexity (rule of thumb to be justified with literature: simpler, regularized models when N_participants is small; neural nets/stacking only with demonstrated adequacy).

## 2. Experiment registry

| ID | Experiment | RQ | Novelty | Models / methods | Validation | Outputs | Preconditions |
|---|---|---|---|---|---|---|---|
| X01 | Dataset eligibility & quality audit | RQ6 | N06 | Eligibility checklist, missingness, signal quality indices | — | T03, T05, F03 | Datasets acquired |
| X02 | Psychometric validation & harmonization | RQ1, RQ4 | N05, N06 | α/ω (E06), CFA where item-level data allow; harmonization rules | Bootstrap CI | T04 | Item-level data |
| X03 | Signal processing & feature extraction | RQ1 | N01 | Baseline correction (E02), validated toolbox features (E04) | Quality checks | T06 | Raw signals |
| X04 | Association analysis | RQ1 | N01 | Correlations w/ disattenuation (E14), mixed-effects (E09) | Cluster bootstrap (E17), FDR | F04, T12 | X02, X03 |
| X05 | Unimodal & multimodal prediction | RQ2 | N01 | Baselines; regularized linear/logistic/ordinal; Elastic Net (E08); RF; XGBoost/LightGBM/CatBoost; SVM; EBM; fusion (E07) | Nested grouped CV (E23) | T07–T09, F05 | X03 |
| X06 | Modality ablation / incremental contribution | RQ2 | N01 | Drop-one / add-one modality (E20) | Paired folds, bootstrap | T11, F06 | X05 |
| X07 | Discordance characterization | RQ3 | N02 | Out-of-fold reference model (E11), directional discordance (E12), moderator models | Grouped CV | F07 | Paired modalities |
| X08 | HRA-DI formulation & validation | RQ4 | N03 | E10–E16; comparison vs raw residual & z-difference baselines; reliability sensitivity; split-half stability | Cluster bootstrap | T10, F08, F14 | X02, X07 |
| X09 | Competing-construct discrimination | RQ1, RQ5 | N05 | Multinomial/discriminant models, construct-specific contrasts | Grouped CV | F09, T12 | Competing constructs measured |
| X10 | Explainability & interactions | RQ1, RQ5 | N04 | SHAP (E18), interaction values (E19), EBM terms; attribution stability across folds | Fold-wise stability | F10, F11 | X05 |
| X11 | Heterogeneity | RQ5 | N04 | Random slopes, clustering of attribution profiles (with stability check) | Bootstrap | F12 | Adequate N |
| X12 | Generalization (LOSO) | RQ6 | N06 | Leave-one-study-out (E21) | External | T13, F13 | ≥2 compatible studies |
| X13 | Robustness | RQ6 | — | Noise, missing modality, window-length perturbations (E22) | Grouped CV | T13, F13 | X05 |
| X14 | Uncertainty | RQ4, RQ6 | N03 | Bootstrap/conformal intervals for predictions and HRA-DI | Coverage check | F14 | X05, X08 |

## 3. Leakage controls (all experiments)

- Participant-disjoint folds; no overlapping windows across folds.
- Duplicate-trial detection pre-split.
- Scaling, imputation, feature selection, resampling, and tuning inside training folds (sklearn `Pipeline`).
- Reference distribution for discordance estimated out-of-fold.
- Fixed random seeds; configs in `configs/`; logs in `logs/`; results in `results/`.

## 4. Metrics (selected by target type after data audit)

- Continuous: MAE, RMSE, R², Spearman ρ. · Binary: AUROC, AUPRC, balanced accuracy, Brier score, calibration. · Ordinal: QWK, MAE. · All with participant-level bootstrap CIs.

## 5. Compute

16 vCPU Codespace (no GPU detected at STEP 01). Use all available cores (`n_jobs=-1`) up to account limits; do not alter scientific hyperparameters for speed.

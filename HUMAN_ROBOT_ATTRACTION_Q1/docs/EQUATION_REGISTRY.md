# EQUATION REGISTRY

Status legend: **ESTABLISHED** = standard formulation from prior literature (requires citation, not a contribution) · **ADAPTED** = standard formulation adapted to this study's notation · **PROVISIONAL** = candidate formulation under investigation, not final, not validated · **PENDING** = formulation not yet defined.

All equations are planned. None is verified against an implementation yet (implementation verification = ☐). No final HRA-DI formula is defined at STEP 01.

Notation (working): participant $i=1..N$, trial/window $j=1..n_i$, modality $m \in \{P,E,B,H,R\}$ (physiological, emotional, behavioral, human-related, robot-related), self-reported attraction $s_{ij}$.

| ID | Purpose | Required variables | Data dependency | Location | Implementation requirement | Status | Impl. verified |
|---|---|---|---|---|---|---|---|
| E01 | Multimodal data representation $\mathbf{x}_{ij}=[\mathbf{x}^{P}_{ij};\mathbf{x}^{E}_{ij};\mathbf{x}^{B}_{ij};\mathbf{x}^{H}_{i};\mathbf{x}^{R}_{j}]$ | modality feature vectors, participant/trial indices | Modality availability per dataset | 3.1 | Feature-block registry in config | ADAPTED | ☐ |
| E02 | Physiological baseline correction $\Delta x_{ij}=x_{ij}-\bar{x}^{\text{base}}_{i}$ | task and baseline signal segments | Baseline/rest periods recorded | 3.4 | Per-participant baseline extraction | ESTABLISHED | ☐ |
| E03 | Training-fold standardization $z=(x-\hat\mu_{\text{train}})/\hat\sigma_{\text{train}}$ | training-fold statistics | Grouped CV splits | 3.4 | sklearn Pipeline inside CV | ESTABLISHED | ☐ |
| E04 | Eligible physiological feature (e.g., RMSSD for HRV; SCR amplitude for EDA) | RR intervals / EDA signal | Signal type and sampling rate | 3.4 | Validated toolbox (e.g., NeuroKit2) | ESTABLISHED | ☐ |
| E05 | Psychometric score formulation (item mean with reverse coding) | item responses, reverse-key flags | Item-level responses available | 3.3 | Scoring per instrument manual | ESTABLISHED | ☐ |
| E06 | Measurement reliability (Cronbach's α / McDonald's ω) | item variances, loadings | Item-level data | 3.3 | Psychometric package | ESTABLISHED | ☐ |
| E07 | Multimodal fusion (early: concatenation; late: weighted prediction aggregation) | unimodal predictions/weights | ≥2 modalities | 3.5 | Fusion module with fold-internal weights | ADAPTED | ☐ |
| E08 | Regularized learning objective (Elastic Net) | $\lambda$, $\alpha$, design matrix | Continuous/ordinal target | 3.5 | Nested CV tuning | ESTABLISHED | ☐ |
| E09 | Linear mixed-effects model $y_{ij}=\mathbf{x}_{ij}^\top\boldsymbol\beta+u_i+\varepsilon_{ij}$ | random intercept per participant (and study) | Repeated measures | 3.7 | statsmodels / lme4-equivalent | ESTABLISHED | ☐ |
| E10 | Cross-modal covariance $\boldsymbol\Sigma$ of standardized modality responses | modality composite scores | ≥2 paired modalities | 3.6 | Shrinkage covariance (training fold) | ADAPTED | ☐ |
| E11 | Reference response distribution $p(\mathbf{r}\mid s,\mathbf{c})$ conditional on self-report and covariates | responses $\mathbf r$, self-report $s$, covariates $\mathbf c$ | Paired self-report + response | 3.6 | Out-of-fold conditional model | PROVISIONAL | ☐ |
| E12 | Directional discordance (signed deviation from reference distribution) | E11 outputs | As E11 | 3.6 | Out-of-fold only; not raw residual of a predictive model | PROVISIONAL | ☐ |
| E13 | Multivariate discordance magnitude (candidate building block: Mahalanobis-type distance with E10) | $\boldsymbol\Sigma$, reference mean | ≥2 response modalities | 3.6 | Existing distance — not claimed as novel | PROVISIONAL | ☐ |
| E14 | Measurement-error adjustment (disattenuation $r^{*}=r/\sqrt{\rho_{xx}\rho_{yy}}$) | reliabilities | Reliability estimable | 3.3 / 3.6 | Applied with CIs | ESTABLISHED | ☐ |
| E15 | Reliability-aware modality weighting | modality reliabilities $\rho_m$ | Reliability per modality | 3.6 | Weighting scheme to be justified | PENDING | ☐ |
| E16 | Discordance uncertainty (variance propagation or posterior/bootstrap distribution of HRA-DI) | E11–E15 | As above | 3.6 | Participant-level resampling | PROVISIONAL | ☐ |
| E17 | Participant-level cluster bootstrap percentile CI | B resamples of participants | Participant IDs | 3.7 / 3.8 | Resample participants, not windows | ESTABLISHED | ☐ |
| E18 | Shapley value feature attribution $\phi_k$ | trained model, background data | Trained models | 3.7 | SHAP / EBM | ESTABLISHED | ☐ |
| E19 | Shapley interaction index $\phi_{k,l}$ | trained tree models | Trained models | 3.7 | TreeSHAP interaction values | ESTABLISHED | ☐ |
| E20 | Incremental modality contribution $\Delta_m=\mathcal{M}(\mathcal{F})-\mathcal{M}(\mathcal{F}\setminus m)$ | metric, modality sets | ≥2 modalities | 3.8 | Paired CV folds; bootstrap CI | ADAPTED | ☐ |
| E21 | Generalization gap $G=\mathcal{M}_{\text{within}}-\mathcal{M}_{\text{external}}$ | within-study and external metrics | ≥2 compatible studies | 3.8 | Leave-one-study-out | ADAPTED | ☐ |
| E22 | Robustness degradation $D(\delta)=(\mathcal{M}_0-\mathcal{M}_\delta)/\mathcal{M}_0$ | metric under perturbation $\delta$ | Trained models | 3.8 | Noise/missing-modality perturbations | ADAPTED | ☐ |
| E23 | Grouped cross-validation estimate $\hat{\mathcal{M}}=\frac1K\sum_k \mathcal{M}(f^{(-k)},\mathcal{D}_k)$ with disjoint participant sets | fold partitions | Participant IDs | 3.8 | GroupKFold / nested | ESTABLISHED | ☐ |

Count: 23 planned equations (target 15–25; minimum 10 met at planning level).
Rendered in the outline DOCX as editable OMML: E02, E03, E06, E08, E09, E14, E17, E18, E20, E23 (established/adapted only). Provisional HRA-DI components (E11–E13, E15, E16) are described verbally only.

## HRA-DI design requirements (for STEP 04)

1. Must be computed relative to a reference distribution estimated **out-of-fold**, not as in-sample residuals.
2. Must account for modality reliability and cross-modal covariance.
3. Must provide participant-level uncertainty (interval, not point only).
4. Must be tested against competing explanations (arousal, anxiety, novelty, engagement).
5. Must be validated: test–retest/split-half stability, convergent/discriminant correlations, sensitivity to measurement error, comparison with simpler baselines (raw residual, z-difference).
6. Must be labelled a *computational index*, not a validated psychological instrument.

## Manuscript mapping (STEP 02e, main file `manuscripts/03_PAPER_OUTLINE_V2.docx`)

Chapter III uses 16 numbered display equations, written in LaTeX in `manuscripts/src/06_CHAPTER_III_*.src.md` and converted to native Word equations (OMML) by `scripts/build_outline_v2.py` via pandoc.

| Manuscript Eq. | Registry ID | Section | Status in manuscript |
|---|---|---|---|
| (1) | E06 coefficient omega | 3.3 | ESTABLISHED |
| (2) | E14 correction for attenuation | 3.3 | ESTABLISHED |
| (3) | E02 baseline correction | 3.4 | ESTABLISHED |
| (4) | E03 training-fold standardisation | 3.4 | ESTABLISHED |
| (5) | E08 elastic net | 3.5 | ESTABLISHED |
| (6) | E07 late fusion | 3.5 | ADAPTED |
| (7) | E10 shrinkage covariance | 3.6 | ADAPTED |
| (8) | E11 reference distribution (Gaussian working assumption) | 3.6 | PROVISIONAL |
| (9) | E12 directional discordance, reliability-weighted (covers part of E15) | 3.6 | PROVISIONAL |
| (10) | E13 Mahalanobis-type magnitude (not claimed as novel) | 3.6 | PROVISIONAL |
| (11) | E16 bootstrap exceedance probability | 3.6 | PROVISIONAL |
| (12) | E09 linear mixed-effects model | 3.7 | ESTABLISHED |
| (13) | E18 Shapley value | 3.7 | ESTABLISHED |
| (14) | E23 grouped cross-validation | 3.8 | ESTABLISHED |
| (15) | E20 incremental modality contribution | 3.8 | ADAPTED |
| (16) | E17 participant-cluster bootstrap percentile CI | 3.8 | ESTABLISHED |

Inline only: E01 (3.1). Described verbally, not numbered: E04 (3.4), E05 (3.3), E19 (3.7). Conditional, not used yet: E21 (needs ≥ 2 compatible studies), E22. HRA-DI equations (7)–(11) remain a candidate formulation pending dataset feasibility and the validation in `docs/HRA_DI_METHODOLOGICAL_REQUIREMENTS.md` §4.

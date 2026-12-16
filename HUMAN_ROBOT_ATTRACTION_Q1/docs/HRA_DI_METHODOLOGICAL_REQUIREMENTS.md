# HRA-DI METHODOLOGICAL REQUIREMENTS (evidence-based; no formula)

Status: **PROVISIONAL**. HRA-DI is a candidate computational index, not an established or validated measure. This document lists what must be defined and validated during the experimental stage. It deliberately contains **no final HRA-DI equation**. Related: `docs/EQUATION_REGISTRY.md` (E10–E16 remain PROVISIONAL/PENDING), `docs/NOVELTY_REASSESSMENT_MATRIX.md` (N03 = REQUIRES_REDESIGN).

## 1. Problem statement

Quantify, for a participant (and, where data permit, a trial), the extent and direction to which physiological, emotional, and behavioral responses diverge from what would be expected given self-reported attraction — while separating genuine divergence from measurement error, channel covariance, temporal misalignment, and competing constructs (arousal, anxiety, stress, novelty, engagement).

## 2. Existing method families and what they already solve

| Family | Representative work (DOI; bibliography status) | Already solves | Does not solve for HRA-DI |
|---|---|---|---|
| Difference-score reliability | 10.1111/psyp.13762 (active, N-C1); 10.1177/109442810143005 (reserve); 10.1016/j.biopsycho.2015.12.003 (reserve) | Closed-form reliability of subtraction and residual scores; known pitfalls; precedent subjective–objective discrepancy index | Two commensurate scales only; no multiple heterogeneous channels, trials, lags, or individual intervals |
| Residualized discrepancy / response surface | 10.1037/met0000199 (reserve) and others in the novelty log | Avoids confounding discrepancy with component levels; multilevel congruence tests | Produces congruence effects, not an individual index with uncertainty; regression direction arbitrary |
| Within-person coherence | 10.1111/psyp.14359 (R16), 10.1037/emo0001249 (R17), 10.1111/psyp.14262 (N-B1) | Within- vs between-person coupling; covariance-based joint subjective–autonomic space separating shared from channel-specific variance | Coherence is covariation, not level discrepancy; needs dense ratings; random slopes unreliable with few trials |
| Agreement | 10.1515/ijb-2023-0037 (R47), 10.1007/s10508-009-9556-9 (N-P2), concordance correlation (reserve) | Agreement with random raters/replicates; meta-analytic subjective–physiological agreement | Requires the same quantity on a common scale — attraction ratings and EDA are different constructs |
| Latent difference modelling | 10.1037/pas0000480 (reserve) | Error-free latent discrepancies; predictors/outcomes of discrepancies | Needs multiple indicators per construct and invariance; not designed for time-series inputs |
| Measurement error / reliability | 10.1177/00131644231155804 (R46), R45, 10.1111/psyp.14604 (N-A1) | Omega under misspecification; invariance; HRV measurement and reporting standards | Supplies reliability inputs, not a discrepancy index |
| Covariance-adjusted distance | 10.1016/j.csda.2016.01.014 (reserve) | Mahalanobis abnormality with small-sample bias handling | Unsigned (no direction); reference-distribution choice open; existing method — not novel |
| Uncertainty for individual discrepancy | 10.1080/02643290701290146 (active, N-P3); 10.1177/25152459251380452 (R48) | Bayesian credible interval for an individual's standardized difference vs a normative sample; conformal prediction intervals | Bivariate single-case setting; conformal intervals cover predictions, not channel discrepancies |
| Temporal alignment | time-lagged subjective–genital arousal models (reserve, see novelty log) | Lagged coupling for continuous ratings | Infeasible when only post-trial questionnaires exist |

Conclusion: a "reliability-, covariance-, and uncertainty-adjusted discrepancy" exists generically. Any HRA-DI contribution must lie in **integration and validation** for multiple heterogeneous channels in HRI data, not in the components.

## 3. Mandatory design requirements

R1. **Reference distribution out-of-fold.** Expected responses given self-report and covariates are estimated on training participants only; never in-sample residuals of a predictive model.
R2. **Commensurate scaling.** Channels are placed on a common, documented metric (e.g., standardized within training folds, or latent scores); scaling choices are reported and tested for sensitivity.
R3. **Direction and magnitude.** Report a signed (directional) component and a magnitude component; a Mahalanobis-type magnitude alone is insufficient (unsigned).
R4. **Reliability-aware.** Channel reliability (omega/alpha for self-report; split-half or G-theory for physiology/behavior) enters explicitly; report the reliability of the index itself (cf. N-C1).
R5. **Covariance-aware.** Cross-channel covariance estimated with shrinkage on training folds; check positive definiteness and small-sample bias.
R6. **Uncertainty.** Participant-level interval (participant-cluster bootstrap and/or Bayesian posterior); report coverage in simulation.
R7. **Temporal alignment.** Define the window, lag, and aggregation rule per dataset; if only post-session ratings exist, restrict to session-level discordance and state it.
R8. **Competing constructs.** Partial out or jointly model arousal, anxiety, stress, novelty, engagement where measured; otherwise label the index as "attraction-report vs response discordance", not attraction-specific.
R9. **Unit of analysis.** Participant is the independent unit; no inflation by windows or trials.
R10. **Naming and claims.** Call it a computational index; never interpret positive discordance as hidden, romantic, or sexual attraction, deception, or intention.

## 4. Validation plan (experimental stage)

| Test | Purpose | Baselines / comparators |
|---|---|---|
| V1 Simulation with known ground truth | Recovery, bias, interval coverage under varying reliability, N, number of trials, lag | Raw difference, residual score, z-difference, Mahalanobis abnormality, Crawford–Garthwaite interval, latent difference |
| V2 Reliability | Split-half / test–retest / G-theory reliability of HRA-DI | Same baselines |
| V3 Sensitivity to measurement error | Degradation when channel reliability is lowered | Same baselines |
| V4 Convergent / discriminant validity | Association with theoretically related vs unrelated variables (e.g., ambivalence, social desirability, arousal) where available | — |
| V5 Robustness | Fold, seed, scaling, window, and lag perturbations | — |
| V6 Incremental value | Does HRA-DI explain outcomes beyond its components and beyond simpler baselines? | Component-only models |
| V7 Generalization | Leave-one-study-out stability (if ≥ 2 compatible datasets) | — |

Decision rule: HRA-DI is retained as a contribution only if it is reliable (pre-specified threshold), interval coverage is near nominal in V1, and it outperforms or adds information beyond the simpler baselines in V1–V6. Otherwise, report the comparison as a methodological finding and use the best existing method.

## 5. Data prerequisites (feasibility)

- Self-reported attraction with a documented instrument (item-level data preferred) and ≥ 1 physiological or behavioral channel on the **same participants under the same conditions**.
- AFFECT-HRI (R08): full-text audit found **no attraction/liking measure** → can support only affect/competing-construct discordance analyses, not HRA-DI on attraction.
- If no such dataset is found in STEP 02 acquisition, N02/N03 must be escalated to the Research Lead as a title/methodology feasibility issue.

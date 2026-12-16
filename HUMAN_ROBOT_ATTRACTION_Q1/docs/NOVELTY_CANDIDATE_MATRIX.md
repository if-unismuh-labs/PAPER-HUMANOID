# NOVELTY CANDIDATE MATRIX

All entries are **candidates**. No originality claim is made at STEP 01. Verification requires a documented literature search (STEP 02) with verified references; a candidate is downgraded or removed if equivalent prior work exists.

Verification status legend: ☐ not started · ◐ in progress · ✔ verified distinct · ✖ prior art found (reframe/drop).

| ID | Candidate | Tier | What would make it a contribution | What would NOT count | Required evidence | Data precondition | RQ | Sections | Status |
|---|---|---|---|---|---|---|---|---|---|
| N01 | Multidimensional Human–Robot Attraction Modelling | Core | Joint modelling of validated attraction constructs from paired physiological, emotional, behavioral, human- and robot-related factors with modality-level contribution analysis | Merely applying a standard classifier to concatenated features | Unimodal vs multimodal performance with CIs (T09, T11, F05, F06) | Paired self-report + ≥2 modalities, same participants | RQ1, RQ2 | 3.5, 4.3 | ☐ |
| N02 | Subjective–Physiological–Behavioral Discordance | Core · Flagship | Systematic characterization of the nature, magnitude, and conditions of discordance between self-report and other modalities, separated from measurement error | Interpreting low correlation as "hidden attraction" | Concordance/discordance analysis, condition moderators (F07, T10) | Paired self-report + response modality | RQ3 | 3.6, 4.4 | ☐ |
| N03 | Uncertainty-Aware HRA Discordance Index (HRA-DI) | Core · Flagship | A defensible index using out-of-fold reference distributions, reliability and covariance adjustment, and participant-level uncertainty, with validation against simpler baselines | Ordinary prediction residual relabelled; unvalidated "psychological measure"; existing distance presented as new | Formal definition (E11–E16), validation (T10, F08, F14) | Reliability estimable; ≥1 response modality | RQ4 | 3.6, 4.4, 4.8 | ☐ (formula PENDING) |
| N04 | Explainable Attraction Heterogeneity and Cross-Modal Interactions | Core | Evidence on individual heterogeneity and cross-modal interactions via mixed-effects + interaction attributions, with stability checks | Reporting SHAP plots alone | F10–F12, T12; stability across folds | Sufficient N for heterogeneity | RQ5 | 3.7, 4.6, 4.8 | ☐ |
| N05 | Attraction-Specific Discriminant Analysis | Conditional | Showing whether measurements separate attraction from arousal, anxiety, stress, novelty, engagement | Assuming separation without competing-construct measures | F09, T12 | Competing constructs measured | RQ1, RQ5 | 3.3, 4.5 | ☐ |
| N06 | Construct-Aware Cross-Study Generalization | Conditional | Harmonized constructs + leave-one-study-out generalization with explicit construct-compatibility criteria | Pooling incompatible datasets | F13, T13, T03, T04 | ≥2 compatible studies | RQ6 | 3.3, 3.8, 4.7 | ☐ |

## Verification protocol (STEP 02)

1. Define search strings per candidate (Scopus, IEEE Xplore, ACM DL, Web of Science, Google Scholar for discovery only).
2. Record each relevant prior work with verified DOI in `references/`.
3. Classify overlap: none / partial / equivalent.
4. Update status and reframe contribution wording accordingly.

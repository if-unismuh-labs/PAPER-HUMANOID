# RESEARCH PROTOCOL — HUMAN_ROBOT_ATTRACTION_Q1

Version 0.1 (STEP 01). Provisional; to be finalized after dataset feasibility assessment.

## 1. Study design

Secondary, computational, observational analysis of existing datasets. Causal language is prohibited unless an included dataset contains a randomized manipulation (e.g., robot appearance condition) and the analysis targets that manipulation explicitly.

## 2. Constructs

| Construct | Definition (working) | Must be distinguished from |
|---|---|---|
| Human–robot attraction | Self-reported positive interpersonal appeal toward a robot (e.g., liking, physical/social/task attraction) measured with a validated or documented instrument | Acceptance, trust, usability, novelty |
| Physiological response | Autonomic/central measures (e.g., EDA, HR/HRV, respiration, EEG, skin temperature) | Proof of attraction |
| Emotional response | Self-reported or expression-coded affect (valence, arousal, discrete emotions) | Attraction itself |
| Behavioral response | Observable behavior (proxemics, gaze, approach, interaction duration, choice) | Task compliance |
| Competing constructs | Arousal, anxiety, stress, novelty, curiosity, attention, engagement, acceptance | — |

Sub-types of attraction (romantic, sexual, social, aesthetic, task) are analysed **only** when the source instrument measures them explicitly.

## 3. Dataset eligibility (applied in STEP 02–03)

Inclusion: (a) attraction or closely documented attraction-related self-report; (b) ≥1 physiological, emotional, or behavioral modality on the **same participants**; (c) robot stimulus or interaction; (d) documented protocol; (e) public licence or documented authorization.
Exclusion: no participant identifiers for grouping; incompatible constructs without harmonization rationale; inability to separate participants; licence forbids research use.
Prohibited: cross-study participant joining; synthetic ground truth; arousal-as-label; acceptance-as-romantic-attraction; inflating N with repeated windows.

## 4. Preprocessing safeguards

- Baseline correction per participant using pre-stimulus/rest periods where available.
- Window segmentation without overlap across train/test; all windows of a participant in one fold.
- Scaling, imputation, feature selection, and resampling fit on training folds only.
- Duplicate trial detection before splitting.

## 5. Evaluation safeguards

- GroupKFold / StratifiedGroupKFold by participant; nested CV for hyperparameter search.
- Leave-one-study-out evaluation for cross-study generalization (N06) only with harmonized constructs.
- Report participant N, trial N, and window N separately.
- Metrics with participant-level cluster bootstrap CIs; correction for multiple comparisons.
- Baselines: majority/mean predictor and demographic-only/robot-only models.

## 6. Ethics and data protection

- Only de-identified data with research licence or documented authorization.
- Raw and participant-level data remain local and git-ignored.
- No inference about individuals' hidden intentions; results interpreted at the construct/population level.
- Discussion must address misuse risks (e.g., covert attraction detection, manipulative robot design).

## 7. Reporting standards

- IEEE numbered citations; ≤2 adjacent citations in prose; at most 50 references in total, drawn from the locked bibliography.
- Every reported number traceable to a logged run (`experiments/`, `results/`, `logs/`).
- Equations consistent with implementation (`docs/EQUATION_REGISTRY.md`).
- Limitations of discordance interpretation stated explicitly.

## 8. Deviation handling

Any deviation from this protocol is recorded in `PROGRESS.md` with rationale and requires Research Lead approval if it affects scope, constructs, or contributions.

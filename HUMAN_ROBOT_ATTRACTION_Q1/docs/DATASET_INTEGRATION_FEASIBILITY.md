# DATASET INTEGRATION FEASIBILITY (DATA-01)

Date: 2026-12-16 · Evidence: `data/catalog/DATASET_MASTER_REGISTRY.csv` (93 unique candidates) · Status: for ChatGPT audit and Research Lead decision. No data were merged, preprocessed, or modelled.

## 1. Bottom line

1. **No Tier A dataset exists** among 93 verified candidates. No dataset, public or on request, pairs self-reported attraction **toward robots** with physiological signals from the same participants.
2. Robot-attraction data exist only as **surveys or small experiments without physiology** (Tier B: 3; Tier C: 9).
3. Robot psychophysiology data exist in quantity (Tier D: 49, 36 open, ~1,586 participants with reported N), but **none contains an attraction measure**.
4. The only open datasets with **genuinely paired attraction ratings and physiology** are **human–human** dating studies (Tier E: DS203 inspected; DS210 blocked by bot protection; DS207 derived features only).
5. Pooling across these sources is **not permissible at participant level**: different people, constructs, stimuli, and protocols. Integration is possible only as **separate analyses with harmonized constructs** (study-level), never as joined rows.

## 2. Integration options

| Option | Datasets | Unit | What is integrated | Valid? | Limit |
|---|---|---|---|---|---|
| I1 Within-dataset multimodal | DS005 (IAS + SAM/PANAS + compliance/helping/laughing, n=48) | participant | attraction × emotion × behavior | Yes | Small N; no physiology |
| I2 Within-dataset attraction × gaze | DS006 (appeal item + eye tracking, n≈45–49) | participant × stimulus | attractiveness rating vs gaze | Yes, if supplement holds participant data | Unverified access; static images; single item |
| I3 Survey harmonization (robot sexual/romantic willingness) | DS002 (n=321), DS021 (n=492), DS003 (n=222) | participant | Same lab family (Dubé et al.); overlapping willingness items (sex/love with a robot); individual differences | Yes, study-level (N06 testbed) after item-level equivalence check and invariance testing (R45) | No physiology; different item sets |
| I4 Scale-level harmonization (intimacy receptivity) | DS020 RIRS Arabic (n=421, open); DS012 RIRS original (n≈572, not available) | participant | RIRS factor structure across languages | Only if DS012 is obtained | Receptivity ≠ attraction (attitude construct) |
| I5 Robot affect–physiology testbed | DS001 AFFECT-HRI (n=146, full audit) | participant × scene | self-reported valence/arousal vs EDA/BVP/HR | Yes | Not attraction; methodological use only |
| I6 Human–human attraction–physiology testbed | DS203 (316 survey / 136 with Empatica), DS210 (142, blocked), DS207 (48, derived) | dyad × date | per-date attraction vs EDA/BVP synchrony & arousal | Yes, within each study | Target is a human partner, not a robot |
| I7 Cross-domain participant joining | any robot dataset + any human-human dataset | — | — | **No — prohibited** (different participants) | — |

## 3. Construct compatibility

| Construct (as measured) | Datasets | Comparable? |
|---|---|---|
| Interpersonal attraction scale (social/physical/task), validated | DS005 | Only DS005; DS025 (not available) |
| Single-item appeal/attractiveness of a robot | DS006, DS010 (n/a) | Single items; borderline construct validity |
| Willingness for sex/love/relationship with a (generic) robot | DS002, DS021, DS003 | Partially (same lab, overlapping items) |
| Robot intimacy receptivity (RIRS) | DS020, DS012 (n/a) | Same instrument, different languages |
| Romantic attractiveness of chat agents | DS126 (figshare blocked) | Unverified |
| Per-date attraction toward a human | DS203, DS207, DS210, DS211 | Comparable among themselves, not to robot attraction |
| Liking/likeability, trust, acceptance, enjoyment, engagement | many Tier D | **Not attraction** — used only as competing constructs (N05) |

## 4. Technical compatibility (inspected datasets)

- DS001 and DS203 both use Empatica E4 (EDA 4 Hz, BVP 62.5–64 Hz, IBI, TEMP, ACC), so one feature pipeline can serve both (`docs/HRA_DI_METHODOLOGICAL_REQUIREMENTS.md` R2). Labels differ: per-scene SAM ratings (DS001) vs per-date attraction (DS203).
- Survey datasets (DS002, DS003, DS020, DS021) are SPSS/CSV with one row per participant and no explicit ID column, so the row is the unit.
- Leakage controls: participant-disjoint folds in DS001/DS005; dyad- and person-disjoint folds in DS203. Each DS203 participant contributes several dates, and each date involves two participants.

## 5. Feasibility per research question (current evidence)

| RQ | Feasible with public data? | Basis |
|---|---|---|
| RQ1 factors associated with robot attraction | **Partially** — self-report and behavior only | DS005, DS002, DS021, DS003 |
| RQ2 incremental modality contribution | **Minimal** — only DS005 (emotion + behavior, n=48) | — |
| RQ3 conditions of discordance (self-report vs physiology/behavior) for robots | **No** for physiology; weak for behavior (DS005, DS006) | — |
| RQ4 discordance quantification | Methodological only (DS001 affect; DS203 human attraction) | — |
| RQ5 heterogeneity | Partially (survey N 222–492) | DS002, DS021, DS003, DS020 |
| RQ6 generalization | Partially (survey harmonization I3) | — |

## 6. Decision needed

The title's physiological component cannot be supported for **robot-directed attraction** with existing data. See `reports/DATASET_FEASIBILITY_REPORT.md` §9 for the options: reframe, collect primary data, or request access.

## 7. DATA-01B addendum (targeted recovery, 2026-12-16)

The catalog now holds 134 unique candidates, 41 of them new. Tier B rose from 3 to 9; every Tier B record is verified in the data file or the full text. See `data/catalog/DATASET_FEASIBILITY_MATRIX.csv`.

| Target domain | Tier B datasets | Paired modalities | Open? |
|---|---|---|---|
| Physical robot | DS005 NAO (n=48), DS302 bear-like companion robot mockup (n=62) | DS005: emotion + behaviour; DS302: gaze | DS005 open; DS302 on request |
| Robot images / imagined robot | DS006 gynoid images (n=45), DS010 female robots (n=41 paired), DS002 generic robot (n=321) | gaze; implicit RT; self-reported arousal | DS002 open; DS006, DS010 on request |
| Other artificial agents | DS300 voice assistant (n=257), DS301 VR agents (n=66), DS303 VR human avatars (n=72), DS401 AI virtual agent (n=41 fNIRS) | behaviour; **sIgA** + STAI; approach RT + distance; **fNIRS** + anxiety | all open |

New integration options:

- **I8 Attraction × behaviour, robots:** DS005 (open), plus DS302, DS006, and DS010 if the requests succeed. Analyses run within each study; total independent N ≤ 196 across four separate studies, not pooled.
- **I9 Attraction × physiology, artificial agents:** DS301 (sIgA, n=66) and DS401 (fNIRS betas, n=41). These are within-study analyses only. Physiology types differ (an immune marker vs haemodynamic betas), so the two cannot be harmonized.
- **I10 Same-lab paradigm harmonization (N06):** DS002 and DS300, both from Dubé/Szczuka-related sexual-priming paradigms with attraction items. Study-level comparison only.

Robot-directed attraction paired with physiology remains **absent** (0 datasets).

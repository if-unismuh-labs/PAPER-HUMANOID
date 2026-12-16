# HRA-DI DATASET FEASIBILITY (DATA-01)

Date: 2026-12-16 · Inputs: `docs/HRA_DI_METHODOLOGICAL_REQUIREMENTS.md` (R1–R10, V1–V7), `docs/NOVELTY_REASSESSMENT_MATRIX.md`, dataset registry. HRA-DI remains **PROVISIONAL — REQUIRES_REDESIGN**; no formula is defined here.

## 1. Data prerequisites (from §5 of the requirements document)

P1 self-reported attraction toward a robot (documented instrument, ideally item-level) · P2 ≥ 1 physiological or behavioral channel · P3 same participants, same conditions · P4 time alignment between rating and response · P5 reliability estimable · P6 competing constructs measured (for R8) · P7 adequate independent N.

## 2. Candidate check

| Dataset | P1 | P2 | P3 | P4 | P5 | P6 | P7 (N) | HRA-DI use |
|---|---|---|---|---|---|---|---|---|
| DS005 robot touch (NAO) | ✔ IAS social/physical/task, item-level | behavior only (compliance, helping, laughing) | ✔ | session-level | ✔ (α .63–.76) | partial (SAM, PANAS, robot anxiety) | 48 | Attraction vs **behavior** discordance; no physiology |
| DS006 gynoid gaze | ~ single appeal item | eye tracking | ✔ | per stimulus | ✖ single item | ✖ | 45–49 | Attraction vs **gaze** — only if supplement is participant-level |
| DS002 Hot for Robots | ~ single willingness items | ✖ (self-reported arousal only) | ✔ | pre/post | ✖ | ✔ self-reported sexual arousal | 321 | Self-report only; N05 (arousal vs willingness) at the self-report level |
| DS001 AFFECT-HRI | ✖ | ✔ EDA, BVP, IBI, TEMP, ACC | ✔ | ✔ event timestamps | ✔ (multi-scene) | ✔ arousal, valence, enjoyment, trust | 146 | **Methodological testbed**: affect report vs physiology (not attraction) |
| DS203 Five Minutes to Love | ✔ per-date attraction (single item, both partners) | ✔ EDA, BVP, HR | ✔ | ✔ session times per date | partial (repeated dates) | partial (disclosure, perceived disclosure) | 136 with physiology | **Methodological testbed**: attraction vs physiology (human target) |
| DS210 blind dates | ✔ repeated attraction ratings | ✔ ECG, EDA 1000 Hz, gaze | ✔ | ✔ | partial | partial | 142 | Same as DS203 — files not retrievable (DataverseNL bot protection) |
| Tier D robot physiology (49) | ✖ | ✔ | — | — | — | some | 16–146 | Competing-construct analyses only |

## 3. Verdict

- **HRA-DI on robot-directed attraction with physiology: NOT FEASIBLE** with currently available data (0 datasets satisfy P1 + P2 (physiological) + P3).
- **HRA-DI restricted to attraction vs behavior on robots: WEAK** (DS005 n=48; DS006 unverified), below what a reliability/uncertainty validation (V1–V7) needs for stable individual-level intervals.
- **Methodological development and validation of the index: FEASIBLE** on DS203 (human–human attraction vs EDA) and DS001 (robot affect vs EDA). Results would have to be reported as a method validated on related domains, **not** as robot-attraction findings.
- Interpretation guard: in any dataset, discordance must not be read as hidden attraction, deception, or concealed intention.

## 4. What would make HRA-DI feasible for robots

1. Primary data collection: validated attraction scale (e.g., IAS subscales) toward embodied robots + E4-class EDA/BVP + gaze/proximity, with timestamped per-interaction ratings, N ≥ ~100 independent participants (to be justified in a power/precision analysis).
2. Or authorized access to unpublished robot-attraction + physiology data. None was identified in DATA-01; DS008 (GSR + preference, n=20) measures preference, not attraction.

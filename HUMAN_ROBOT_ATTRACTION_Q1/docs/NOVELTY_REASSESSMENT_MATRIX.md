# NOVELTY REASSESSMENT MATRIX (REF-02)

Date: 2026-12-16 · Supersedes the verification status column of `NOVELTY_CANDIDATE_MATRIX.md` (that file is retained unchanged as the STEP 01 baseline).

Evidence base: adversarial prior-art search (OpenAlex, Crossref, Europe PMC, PubMed; 106 logged queries; every cited DOI checked in Crossref), screening of the active bibliography (`references/audit/FULLTEXT_SCREENING_MATRIX.csv`), and the construct evidence matrix. Most prior-art evidence is **ABSTRACT_ONLY**. Raw evidence: `references/audit/novelty_evidence.json`.

States: SUPPORTED_CANDIDATE · PARTIALLY_SUPPORTED · REQUIRES_REDESIGN · DATASET_DEPENDENT · INSUFFICIENT_EVIDENCE · NOT_NOVEL_AS_FORMULATED.

**Summary.** None of the six candidates reaches SUPPORTED_CANDIDATE. Three are PARTIALLY_SUPPORTED (N01, N02, N04), one REQUIRES_REDESIGN (N03), and two are DATASET_DEPENDENT (N05, N06). Every candidate also depends on the feasibility gate: the full-text audit of AFFECT-HRI (R08) found **no attraction or liking measure**, so no confirmed public dataset currently pairs attraction self-report with physiology on the same participants.

| ID | State | Closest prior work (DOI; in active bibliography?) | Overlap | Remaining gap (cautious) | Required reframing |
|---|---|---|---|---|---|
| N01 | PARTIALLY_SUPPORTED | 10.3390/informatics7030028 (reserve); 10.1126/scirobotics.aec1762 (R09, active); 10.3389/fpsyg.2019.00693 (R28, active); 10.3389/fnins.2022.830820 (reserve) | Multimodal measurement of robot preference/appeal already exists (GSR + facial affect + demographics + robot factors); multilevel brain–hormone–behavior HRI exists for trust | No subject-independent model of robot-directed **attraction** combining all five factor families was found | Claim the target construct (validated attraction), subject-independent evaluation, and incremental modality contribution — not "multimodal modelling" per se |
| N02 | PARTIALLY_SUPPORTED | 10.3390/mti1010003 (N-P1, active); 10.1007/s10508-009-9556-9 (N-P2, active); 10.1093/cercor/bhae011 (R41, active); 10.1007/s12369-024-01112-6 (R42, active); 10.1145/2702123.2702415 (reserve, contradicting) | Explicit–implicit dissociation in evaluated attractiveness of sex robots is already documented (reaction-time priming); subjective–physiological discordance is mature in sexual-concordance and interoception research | Individual/trial-level quantification of discordance between self-reported attraction and **physiological plus behavioral** channels toward robots was not found | Frame as an extension of sexual-concordance and explicit–implicit research to physiological/behavioral channels in HRI; do not claim to discover the dissociation; test robot-specificity explicitly because general emotion coherence is already weak (R16, R17) |
| N03 | REQUIRES_REDESIGN | 10.1080/02643290701290146 (N-P3, active); 10.1111/psyp.14262 (N-B1, active); 10.1111/psyp.13762 (N-C1, active); 10.1016/j.csda.2016.01.014 (reserve); 10.1037/pas0000480 (reserve); 10.1016/j.biopsycho.2015.12.003 (reserve) | Each named component (difference-score reliability, residual/latent discrepancy, Mahalanobis abnormality, Bayesian interval for an individual discrepancy, covariance-based coherence) already exists | Possible only as an **integration and validation**: heterogeneous channels with different reliabilities, multilevel structure, out-of-fold reference, participant-level uncertainty, validated against external criteria | Do not claim a new index until a formula is defined and shown to outperform the precedents above; see `HRA_DI_METHODOLOGICAL_REQUIREMENTS.md` |
| N04 | PARTIALLY_SUPPORTED | 10.1038/s42256-019-0138-9 (reserve); 10.1145/2487575.2487579 (reserve); 10.1016/j.isci.2026.115780 (reserve); 10.1037/bul0000128 (N-P4, active) | SHAP interaction values and EBM pairwise terms are standard; SHAP already applied to social-robot design responses | Interaction-aware explanation of heterogeneity in robot-directed attraction was not found; contribution is **applied**, not methodological | Present as evidence about heterogeneity, corroborated by random effects/subgroups; cite R36 on Shapley limitations; never present SHAP use as novelty |
| N05 | DATASET_DEPENDENT | 10.1037/bul0000128 (N-P4, active; contradicting); 10.1080/00224499.2022.2142190 (R01, active); 10.1016/j.biopsycho.2020.107989 (reserve); 10.1007/s10508-021-02137-y (reserve) | Low direct overlap, but meta-analytic evidence predicts weak autonomic specificity for affective categories | Explicit discriminant test of attraction vs arousal/anxiety/stress/novelty/engagement in HRI was not found | Feasible only with concurrent competing-construct measures; pre-specify that failure to discriminate is an informative result |
| N06 | DATASET_DEPENDENT | 10.52202/085713-5228 (reserve); 10.3390/s23041807 (reserve); 10.1037/a0015914 (reserve); 10.1080/00273171.2014.889594 (reserve); 10.1016/j.ijmedinf.2023.105026 (N-D1, active); R45 (active) | Cross-dataset evaluation and construct harmonization (IDA, MNLFA, alignment) are established | Construct-harmonized leave-one-study-out validation for attraction was not found | Requires ≥ 2 studies with commensurable attraction measures; methodology is borrowed and must be cited as such |

## Detail per candidate

### N01 — Multidimensional Human–Robot Attraction Modelling
- Existing methods/findings: multimodal assessment of preference for humanoid robots (GSR, facial expression, demographics, robot appearance); EEG + eye tracking for design preference; ERP preference; ML prediction of mate preference from EEG for human targets.
- Contradicting evidence: indirect — human–human attraction work reports that overt behavioral cues may add little beyond physiological synchrony (10.1038/s41562-021-01197-3, reserve).
- Required evidence: unimodal vs multimodal performance with participant-level CIs (T09, T11, F05, F06).
- Dataset dependency: paired attraction self-report + ≥ 2 modalities on the same participants — **not yet confirmed** (R08 lacks attraction).
- Methodological dependency: grouped/nested CV (R24, N-D1), effective sample size (R25, R26).
- Reviewer-rejection risk: "multimodal preference modelling for robots already exists"; small N; attraction operationalized as liking.

### N02 — Subjective–Physiological–Behavioral Discordance
- Existing: Szczuka & Krämer (N-P1) — explicit vs implicit attractiveness of sex robots; Chivers et al. (N-P2) — variable subjective–genital concordance; interoceptive discordance (R15); emotion coherence (R16, R17); attitude–behavior dissociation (R18); explicit–implicit ambivalence (R42); amygdala dissociation (R41); subjective vs objective anthropomorphism effects (N-R29).
- Contradicting evidence: convergence of subjective, behavioral, and physiological responses to humanlike robots in one CHI study (reserve); weak general coherence implies discordance may not be robot-specific.
- Required evidence: concordance/discordance analysis with measurement-error control (F07, T10); comparison with non-robot or non-attraction baselines.
- Reviewer-rejection risk: discordance interpreted as "hidden attraction"; discordance explained by measurement error or temporal misalignment.

### N03 — Uncertainty-Aware HRA-DI
- Existing: see `HRA_DI_METHODOLOGICAL_REQUIREMENTS.md` §2.
- Contradicting evidence: difference-score myths and reliability problems (10.1177/109442810143005, reserve); reliability paradox (10.3758/s13428-017-0935-1, reserve).
- Required evidence: formal definition; simulation and empirical comparison with Crawford–Garthwaite, Mahalanobis abnormality, residualized and latent difference baselines; reliability, stability, convergent/discriminant validity.
- Reviewer-rejection risk: "renamed residual/Mahalanobis distance"; unvalidated "psychological index".

### N04 — Explainable Heterogeneity and Cross-Modal Interactions
- Existing: TreeSHAP interactions, EBM/GA2M, SHAP in social-robot design, personalized affect models in HRI.
- Contradicting evidence: within-category autonomic heterogeneity (N-P4) implies unstable explanations across datasets.
- Required evidence: attribution stability across folds/seeds; agreement with mixed-effects random slopes.
- Reviewer-rejection risk: SHAP plots presented as mechanisms; instability.

### N05 — Attraction-Specific Discriminant Analysis
- Existing: affective computing classifies arousal/valence/liking separately; no discriminant-validity test in HRI found.
- Contradicting evidence: Siegel et al. (N-P4) meta-analysis; limited specificity of pupillary sexual-interest markers (reserve); generic arousal/attention responses to robot eye contact and touch (reserve).
- Required evidence: concurrent measures of competing constructs; incremental validity; MTMM-style comparison (F09, T12).
- Reviewer-rejection risk: arousal treated as attraction.

### N06 — Construct-Aware Cross-Study Generalization
- Existing: FEEL cross-dataset physiological affect benchmark; HRV cross-dataset stress models; IDA/MNLFA harmonization; measurement invariance (R45).
- Contradicting evidence: consistent cross-dataset performance degradation — a negative result is likely and must be pre-specified as informative.
- Required evidence: ≥ 2 compatible studies; invariance testing; leave-one-study-out (F13, T13).
- Reviewer-rejection risk: pooling incompatible constructs.

## Implications

1. The flagship pair N02/N03 survives only in **narrowed** form: an extension of established concordance research to robot-directed attraction, and an integrated, validated index whose novelty must be demonstrated against named precedents.
2. Several closest prior works are listed as *reserve* because of the 50-reference ceiling; if a candidate is retained in the final contribution list, its closest prior work must be cited (swap a SUPPORTING reference), especially 10.3390/informatics7030028 for N01.
3. All contributions remain contingent on the dataset feasibility gate (STEP 02 dataset acquisition).

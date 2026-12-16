#!/usr/bin/env python3
"""Build the STEP 01 manuscript outline (manuscripts/01_PAPER_OUTLINE.docx).

Reproducible: all content is defined in this file. Run from any directory:
    python scripts/build_outline.py
Requires: python-docx, lxml, matplotlib (for conceptual diagrams F01/F02).
"""
from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_BREAK
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT_DOCX = ROOT / "manuscripts" / "01_PAPER_OUTLINE.docx"
FIG_DIR = ROOT / "figures" / "conceptual"

FONT = "Times New Roman"
NOTE_COLOR = RGBColor(0x40, 0x40, 0x40)
TEXT_WIDTH_CM = 21.0 - 2 * 2.54

TITLE = ("Decoding the Physiological, Emotional, and Behavioral Foundations of Human "
         "Attraction to Robots through Explainable Machine Learning")

# --------------------------------------------------------------------------------------
# Page budget (planning target 38, ceiling 40)
# --------------------------------------------------------------------------------------
PAGE_BUDGET = [
    ("Abstract and Keywords", 1),
    ("I. Introduction", 3),
    ("II. Literature Review", 5),
    ("III. Research Methodology", 9),
    ("IV. Results", 10),
    ("V. Discussion", 5),
    ("VI. Conclusion", 1),
    ("References and Declarations", 4),
]

RQS = [
    ("RQ1", "Which physiological, emotional, behavioral, human-related, and robot-related factors are associated with measured human–robot attraction?"),
    ("RQ2", "What is the incremental predictive contribution of each eligible measurement modality?"),
    ("RQ3", "Under what conditions do self-reported attraction and other response modalities exhibit measurable discordance?"),
    ("RQ4", "How can cross-modal discordance be quantified while accounting for reliability, uncertainty, and competing explanations?"),
    ("RQ5", "Which factors and cross-modal interactions are associated with individual heterogeneity and different attraction constructs?"),
    ("RQ6", "To what extent are the models, discordance measurements, and scientific findings robust and generalizable across eligible individuals and studies?"),
]

NOVELTIES = [
    ("N01", "Multidimensional Human–Robot Attraction Modelling", "Core", "Not verified"),
    ("N02", "Subjective–Physiological–Behavioral Discordance", "Core (flagship)", "Not verified"),
    ("N03", "Uncertainty-Aware Human–Robot Attraction Discordance Index (HRA-DI)", "Core (flagship)", "Not verified; formula pending"),
    ("N04", "Explainable Attraction Heterogeneity and Cross-Modal Interactions", "Core", "Not verified"),
    ("N05", "Attraction-Specific Discriminant Analysis", "Conditional", "Not verified; requires competing-construct measures"),
    ("N06", "Construct-Aware Cross-Study Generalization", "Conditional", "Not verified; requires ≥2 compatible studies"),
]

# --------------------------------------------------------------------------------------
# OMML (Office Math) builder — produces native, editable Word equations
# --------------------------------------------------------------------------------------
def _esc(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def v(t: str) -> str:  # italic math variable(s)
    return (f'<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'
            f'<m:t xml:space="preserve">{_esc(t)}</m:t></m:r>')


def tx(t: str) -> str:  # upright text / operators
    return (f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr><w:rPr><w:rFonts w:ascii="Cambria Math" '
            f'w:hAnsi="Cambria Math"/></w:rPr><m:t xml:space="preserve">{_esc(t)}</m:t></m:r>')


def sub(b: str, s: str) -> str:
    return f"<m:sSub><m:e>{b}</m:e><m:sub>{s}</m:sub></m:sSub>"


def sup(b: str, s: str) -> str:
    return f"<m:sSup><m:e>{b}</m:e><m:sup>{s}</m:sup></m:sSup>"


def subsup(b: str, s: str, p: str) -> str:
    return f"<m:sSubSup><m:e>{b}</m:e><m:sub>{s}</m:sub><m:sup>{p}</m:sup></m:sSubSup>"


def frac(n: str, d: str) -> str:
    return f"<m:f><m:num>{n}</m:num><m:den>{d}</m:den></m:f>"


def nary(ch: str, lo: str, hi: str, body: str) -> str:
    hide_hi = "" if hi else '<m:supHide m:val="1"/>'
    return (f'<m:nary><m:naryPr><m:chr m:val="{ch}"/><m:limLoc m:val="undOvr"/>{hide_hi}</m:naryPr>'
            f"<m:sub>{lo}</m:sub><m:sup>{hi}</m:sup><m:e>{body}</m:e></m:nary>")


def paren(body: str, beg: str = "(", end: str = ")") -> str:
    return (f'<m:d><m:dPr><m:begChr m:val="{beg}"/><m:endChr m:val="{end}"/></m:dPr>'
            f"<m:e>{body}</m:e></m:d>")


def sqrt(body: str) -> str:
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{body}</m:e></m:rad>'


def bar(body: str) -> str:
    return f'<m:bar><m:barPr><m:pos m:val="top"/></m:barPr><m:e>{body}</m:e></m:bar>'


def hat(body: str) -> str:
    return f'<m:acc><m:accPr><m:chr m:val="\u0302"/></m:accPr><m:e>{body}</m:e></m:acc>'


def limlow(body: str, lim: str) -> str:
    return f"<m:limLow><m:e>{body}</m:e><m:lim>{lim}</m:lim></m:limLow>"


BOLD_B = tx("\U0001D6C3")  # mathematical bold italic beta
BOLD_X = v("\U0001D431")   # mathematical bold x

EQUATIONS = {
    "E02": ("Physiological baseline correction (established).",
            sub(tx("Δ") + v("x"), v("ij")) + tx(" = ") + sub(v("x"), v("ij")) + tx(" − ")
            + subsup(bar(v("x")), v("i"), tx("base"))),
    "E03": ("Training-fold standardization; statistics estimated on training participants only (established).",
            sub(v("z"), v("ij")) + tx(" = ")
            + frac(sub(v("x"), v("ij")) + tx(" − ") + sub(hat(v("μ")), tx("train")), sub(hat(v("σ")), tx("train")))),
    "E06": ("Internal-consistency reliability, Cronbach's α (established; McDonald's ω planned where loadings are estimable).",
            v("α") + tx(" = ") + frac(v("k"), v("k") + tx(" − 1"))
            + paren(tx("1 − ") + frac(nary("∑", v("q") + tx("=1"), v("k"), subsup(v("σ"), v("q"), tx("2"))),
                                      subsup(v("σ"), v("T"), tx("2"))))),
    "E08": ("Elastic Net objective with penalty strength λ and mixing parameter γ (established).",
            hat(BOLD_B) + tx(" = ") + limlow(tx("arg min"), BOLD_B)
            + paren(frac(tx("1"), tx("2") + v("n")) + nary("∑", v("i") + tx("=1"), v("n"),
                    sup(paren(sub(v("y"), v("i")) + tx(" − ") + sup(sub(BOLD_X, v("i")), tx("⊤")) + BOLD_B), tx("2")))
                    + tx(" + ") + v("λ") + paren(v("γ") + sub(paren(BOLD_B, "‖", "‖"), tx("1"))
                    + tx(" + ") + frac(tx("1 − ") + v("γ"), tx("2")) + subsup(paren(BOLD_B, "‖", "‖"), tx("2"), tx("2")), "[", "]"),
                    "{", "}")),
    "E09": ("Linear mixed-effects model with participant random intercept (established; random slopes conditional on N).",
            sub(v("y"), v("ij")) + tx(" = ") + sup(sub(BOLD_X, v("ij")), tx("⊤")) + BOLD_B + tx(" + ")
            + sub(v("u"), v("i")) + tx(" + ") + sub(v("ε"), v("ij")) + tx(",   ")
            + sub(v("u"), v("i")) + tx(" ∼ ") + v("N") + paren(tx("0, ") + sup(v("τ"), tx("2")))
            + tx(",   ") + sub(v("ε"), v("ij")) + tx(" ∼ ") + v("N") + paren(tx("0, ") + sup(v("σ"), tx("2")))),
    "E14": ("Correction for attenuation due to measurement error (established).",
            sup(v("r"), tx("∗")) + tx(" = ") + frac(sub(v("r"), v("xy")), sqrt(sub(v("ρ"), v("xx")) + sub(v("ρ"), v("yy"))))),
    "E17": ("Participant-level (cluster) bootstrap percentile interval; resampling units are participants, not windows (established).",
            sub(tx("CI"), tx("1−") + v("a")) + tx(" = ")
            + paren(subsup(hat(v("θ")), paren(v("a") + tx("/2")), tx("∗")) + tx(", ")
                    + subsup(hat(v("θ")), paren(tx("1−") + v("a") + tx("/2")), tx("∗")), "[", "]")),
    "E18": ("Shapley value attribution of feature k for model f over feature set F; F₋ₖ denotes F without feature k (established).",
            sub(v("ϕ"), v("k")) + tx(" = ")
            + nary("∑", v("S") + tx("⊆") + sub(v("F"), tx("−") + v("k")), "",
                   frac(paren(v("S"), "|", "|") + tx("! ") + paren(paren(v("F"), "|", "|") + tx(" − ") + paren(v("S"), "|", "|") + tx(" − 1")) + tx("!"),
                        paren(v("F"), "|", "|") + tx("!"))
                   + paren(v("f") + paren(v("S") + tx("∪") + paren(v("k"), "{", "}")) + tx(" − ") + v("f") + paren(v("S")), "[", "]"))),
    "E20": ("Incremental contribution of modality m under metric M; F is the full feature set and F₋ₘ the set without modality m; computed on paired participant-disjoint folds (adapted; notation provisional).",
            sub(tx("Δ"), v("m")) + tx(" = ") + v("M") + paren(v("F")) + tx(" − ") + v("M") + paren(sub(v("F"), tx("−") + v("m")))),
    "E23": ("Grouped K-fold estimate with participant-disjoint test folds D_k (established).",
            hat(v("M")) + tx(" = ") + frac(tx("1"), v("K"))
            + nary("∑", v("k") + tx("=1"), v("K"), v("M") + paren(sup(v("f"), paren(tx("−") + v("k"))) + tx(", ") + sub(v("D"), v("k"))))),
}

# --------------------------------------------------------------------------------------
# Outline content
# --------------------------------------------------------------------------------------
FIELD_ORDER = [
    ("purpose", "Scientific purpose"),
    ("content", "Planned content"),
    ("rq", "Research question alignment"),
    ("nov", "Candidate novelty alignment"),
    ("evidence", "Required evidence"),
    ("artifacts", "Planned equations, figures, and tables"),
    ("deps", "Dependencies on datasets and experimental results"),
]

INTRO = {
    "pages": 3,
    "purpose": "Establish the scientific problem of human attraction toward robots, motivate the study of cross-modal response discordance, and state objectives, research questions, and candidate contributions.",
    "content": [
        "Background: growth of social and companion robots; why attraction (as distinct from acceptance, trust, or usability) matters for HRI design and ethics. [Verified citations required.]",
        "Scientific problem: self-reported attraction may not align with physiological, emotional, and behavioral responses; physiological activation is ambiguous and must not be read as evidence of romantic, sexual, or hidden attraction.",
        "Research gap: to be stated only after the STEP 02 literature verification (Table T01, T02); no gap claim is asserted in this outline.",
        "Objectives: model attraction multidimensionally; characterize and quantify discordance with uncertainty; explain heterogeneity; assess robustness and generalization.",
        "Research questions RQ1–RQ6 (Outline Table 2), provisional pending dataset feasibility.",
        "Candidate contributions N01–N06, phrased conditionally and only retained if verified (Section 5.3).",
        "Paper organization paragraph.",
    ],
    "rq": "RQ1–RQ6 (introduced).",
    "nov": "N01–N06 (introduced as candidates).",
    "evidence": "Approximately 12–15 verified references; dataset feasibility outcome from STEP 02 to confirm that RQ3–RQ4 are answerable.",
    "artifacts": "No equations or figures. Optional in-text research question list.",
    "deps": "Final gap and contribution wording depend on literature verification (STEP 02) and on the availability of paired self-report and response data.",
}

LIT = [
    {"id": "2.1", "title": "Human–Robot Attraction and Social Interaction", "pages": 1.25,
     "purpose": "Define human–robot attraction and its sub-constructs, and position attraction relative to related HRI constructs.",
     "content": ["Working definitions of attraction types (e.g., social, physical/aesthetic, task, romantic, sexual) as operationalized in prior instruments.",
                 "Distinction from robot acceptance, trust, likeability, anthropomorphism, and perceived warmth/competence.",
                 "Human-related (personality, attitudes, prior experience) and robot-related (appearance, embodiment, behavior) antecedents.",
                 "Conceptual framework (Fig. F02) grounding the study."],
     "rq": "RQ1, RQ5", "nov": "N01, N05",
     "evidence": "Verified HRI and social-psychology sources on attraction measurement; instrument validation papers.",
     "artifacts": "Figure F02 (conceptual framework, draft below).",
     "deps": "Literature only.", "figure": "F02"},
    {"id": "2.2", "title": "Physiological, Emotional, and Behavioral Responses to Robots", "pages": 1.25,
     "purpose": "Synthesize evidence on response modalities measured during human–robot interaction and their interpretational limits.",
     "content": ["Autonomic measures (e.g., electrodermal activity, cardiac and respiratory measures) and central measures where applicable.",
                 "Emotion measurement: self-reported affect and expression-based coding.",
                 "Behavioral indicators: proximity, gaze, approach/avoidance, interaction duration, choice.",
                 "Confounds: arousal, novelty, anxiety, stress, attention, and task engagement."],
     "rq": "RQ1, RQ2", "nov": "N01, N05",
     "evidence": "Verified psychophysiology and affective-computing studies in HRI.",
     "artifacts": "Contributes rows to Table T01.",
     "deps": "Literature only; informs feature selection in Section 3.4."},
    {"id": "2.3", "title": "Cross-Modal Response Discordance and Attraction Measurement", "pages": 1.25,
     "purpose": "Review theory and methods on (in)coherence among self-report, physiology, and behavior, and on measurement error in attraction assessment.",
     "content": ["Response coherence and dissociation in emotion research; explicit versus implicit measures.",
                 "Sources of apparent discordance: measurement error, reliability limits, temporal misalignment, social desirability, construct mismatch.",
                 "Existing quantitative approaches (residual-based, difference-score, distance-based) and their known limitations.",
                 "Implications for defining a defensible discordance index."],
     "rq": "RQ3, RQ4", "nov": "N02, N03",
     "evidence": "Verified methodological references on difference scores, reliability, and multivariate distances.",
     "artifacts": "Feeds Table T01 and design requirements of HRA-DI (Section 3.6).",
     "deps": "Literature only."},
    {"id": "2.4", "title": "Multimodal Explainable Learning and Research Gaps", "pages": 1.25,
     "purpose": "Review multimodal learning and explainability in affective/HRI computing and synthesize verified research gaps.",
     "content": ["Fusion strategies (early, late, hybrid) and subject-independent evaluation practices.",
                 "Explainability methods (Shapley-based attribution, glass-box models) and their limitations for causal interpretation.",
                 "Leakage risks in physiological ML (participant overlap, overlapping windows, fold-external preprocessing).",
                 "Gap synthesis and novelty verification (Table T01, Table T02; candidate matrix in Outline Table 3)."],
     "rq": "RQ2, RQ5, RQ6", "nov": "N04, N06 (gap synthesis covers N01–N06)",
     "evidence": "Verified ML/XAI references; completed novelty verification matrix.",
     "artifacts": "Table T01 (literature comparison), Table T02 (novelty verification matrix).",
     "deps": "STEP 02 literature verification.", "novelty_table": True},
]

METHOD = [
    {"id": "3.1", "title": "Research Framework and Study Design", "pages": 0.75,
     "purpose": "Present the overall computational, observational design and the analytical workflow.",
     "content": ["Secondary analysis of existing datasets; causal language restricted to randomized manipulations present in source studies.",
                 "Multimodal data representation (E01) for participant i and trial j.",
                 "Workflow overview (Fig. F01)."],
     "rq": "RQ1–RQ6", "nov": "N01–N06",
     "evidence": "Protocol (RESEARCH_PROTOCOL.md); dataset structure.",
     "artifacts": "E01 (provisional notation); Figure F01 (workflow, draft below).",
     "deps": "Final design depends on eligible datasets.", "figure": "F01"},
    {"id": "3.2", "title": "Data Sources, Eligibility, and Dataset Characteristics", "pages": 1.0,
     "purpose": "Document dataset search, eligibility criteria, licensing, and characteristics.",
     "content": ["Search sources and horizon (through December 2026).",
                 "Inclusion: attraction-related self-report and ≥1 response modality on the same participants under compatible conditions.",
                 "Exclusion and prohibited practices (cross-study participant joining, synthetic ground truth, arousal-as-label).",
                 "Reporting of participants, trials, and windows separately; licence and authorization status."],
     "rq": "RQ6", "nov": "N06",
     "evidence": "Dataset audit (experiment X01).",
     "artifacts": "Table T03 (dataset inventory and eligibility).",
     "deps": "STEP 02 dataset acquisition. Feasibility gate: without paired data, title and methodology must be re-evaluated."},
    {"id": "3.3", "title": "Construct Validation and Cross-Study Harmonization", "pages": 1.0,
     "purpose": "Establish valid attraction and competing-construct scores and define harmonization rules across studies.",
     "content": ["Psychometric score formulation (E05) and reliability (E06).",
                 "Construct dictionary separating attraction sub-types from acceptance, arousal, anxiety, and engagement (Table T04).",
                 "Correction for attenuation where reliability is available (E14).",
                 "Harmonization criteria; studies are not pooled when constructs are incompatible."],
     "rq": "RQ1, RQ4, RQ6", "nov": "N05, N06",
     "evidence": "Item-level responses or published reliability; instrument documentation.",
     "artifacts": "E05, E06, E14; Table T04.",
     "deps": "Availability of item-level data (X02).", "equations": ["E06", "E14"]},
    {"id": "3.4", "title": "Physiological Signal Processing and Feature Engineering", "pages": 1.25,
     "purpose": "Specify signal cleaning, baseline correction, segmentation, and feature extraction without leakage.",
     "content": ["Signal-quality assessment and artifact handling per modality.",
                 "Baseline correction (E02) and training-fold standardization (E03).",
                 "Established features (E04), e.g., heart-rate variability and electrodermal response features, computed with validated toolboxes.",
                 "Non-overlapping windows; all windows of a participant assigned to one fold."],
     "rq": "RQ1, RQ2", "nov": "N01",
     "evidence": "Raw signal availability, sampling rates, baseline segments (X03).",
     "artifacts": "E02, E03, E04; Table T06.",
     "deps": "Signal types in eligible datasets.", "equations": ["E02", "E03"]},
    {"id": "3.5", "title": "Multimodal Human–Robot Attraction Modelling", "pages": 1.25,
     "purpose": "Define unimodal and multimodal models appropriate to target type and effective sample size.",
     "content": ["Baselines (mean/majority; demographic-only; robot-only).",
                 "At least five model families where supported: regularized linear/logistic/ordinal regression, Elastic Net (E08), Random Forest, gradient boosting (XGBoost, LightGBM, CatBoost), SVM, Explainable Boosting Machine.",
                 "Fusion strategies (E07); neural networks and stacking only if sample adequacy is demonstrated.",
                 "Hyperparameter search spaces (Table T07) tuned in inner grouped folds."],
     "rq": "RQ1, RQ2", "nov": "N01",
     "evidence": "Effective participant N and target distribution (X05).",
     "artifacts": "E07, E08; Table T07.",
     "deps": "Target type (continuous, binary, ordinal) determined after data audit.", "equations": ["E08"]},
    {"id": "3.6", "title": "Uncertainty-Aware Attraction Discordance Quantification", "pages": 1.5,
     "purpose": "Formulate and justify a candidate discordance index (HRA-DI) that accounts for reliability, covariance, and uncertainty. The formulation is provisional and not defined in this outline.",
     "content": ["Cross-modal covariance (E10) and a reference response distribution conditional on self-report and covariates (E11), estimated out-of-fold.",
                 "Directional discordance (E12) and multivariate magnitude (E13, candidate Mahalanobis-type building block; an existing distance, not claimed as novel).",
                 "Reliability-aware weighting (E15, pending) and uncertainty propagation (E16).",
                 "Design requirements: HRA-DI must not be an ordinary prediction residual relabelled; it is a computational index, not a validated psychological measure.",
                 "Validation plan: comparison with residual and difference-score baselines, stability, convergent/discriminant evidence, sensitivity to measurement error."],
     "rq": "RQ3, RQ4", "nov": "N02, N03",
     "evidence": "Paired self-report and response data; reliability estimates; validation experiments X07–X08.",
     "artifacts": "E10–E16 (provisional, described verbally only); Figure F08 (framework schematic after formulation).",
     "deps": "Critically dependent on paired data from the same participants."},
    {"id": "3.7", "title": "Explainable Learning and Statistical Analysis", "pages": 1.0,
     "purpose": "Specify statistical models and explanation methods, and constrain their interpretation to associations.",
     "content": ["Mixed-effects models for repeated measures (E09).",
                 "Shapley attributions (E18) and interaction values (E19); glass-box EBM terms.",
                 "Attribution stability across folds; multiplicity control; effect sizes.",
                 "Competing-construct contrasts for attraction-specific discrimination (N05)."],
     "rq": "RQ1, RQ3, RQ5", "nov": "N04, N05",
     "evidence": "Trained models and repeated-measures structure (X04, X09–X11).",
     "artifacts": "E09, E18, E19; Table T12.",
     "deps": "Model results from Section 3.5.", "equations": ["E09", "E18"]},
    {"id": "3.8", "title": "Experimental Protocol, Robustness, and Generalization", "pages": 1.25,
     "purpose": "Define validation, leakage prevention, metrics, ablation, robustness, and generalization procedures.",
     "content": ["Grouped participant-disjoint cross-validation (E23); nested validation when tuning.",
                 "Metrics by target type (Table T08) with participant-level bootstrap intervals (E17).",
                 "Modality ablation and incremental contribution (E20).",
                 "Leave-one-study-out generalization gap (E21) and robustness degradation (E22).",
                 "Seeds, configuration, logging, and reproducibility."],
     "rq": "RQ2, RQ6", "nov": "N01, N06",
     "evidence": "Experiments X05, X06, X12–X14.",
     "artifacts": "E17, E20–E23; Table T08.",
     "deps": "External generalization requires ≥2 compatible studies.", "equations": ["E23", "E17", "E20"]},
]

PENDING = "No findings are reported in this outline. All content below is a reporting plan pending actual experiments."
RESULTS = [
    {"id": "4.1", "title": "Dataset Characteristics and Quality Assessment", "pages": 1.0,
     "purpose": "Report eligibility outcomes, sample composition, and data quality.",
     "content": ["Eligibility flow and modality coverage (Fig. F03).",
                 "Participants, trials, and windows reported separately (Table T05).",
                 "Missingness and signal-quality summaries."],
     "rq": "RQ6", "nov": "N06", "evidence": "X01, X03 outputs.",
     "artifacts": "Figure F03; Table T05.", "deps": "Dataset audit."},
    {"id": "4.2", "title": "Psychometric and Cross-Modal Association Analysis", "pages": 1.25,
     "purpose": "Report reliability of constructs and associations among modalities and attraction.",
     "content": ["Reliability estimates with intervals.", "Raw and disattenuated associations; mixed-effects estimates.",
                 "Response patterns by condition (Fig. F04)."],
     "rq": "RQ1", "nov": "N01", "evidence": "X02, X04 outputs.",
     "artifacts": "Figure F04; Table T12 (part).", "deps": "Item-level data; processed features."},
    {"id": "4.3", "title": "Unimodal and Multimodal Predictive Performance", "pages": 1.5,
     "purpose": "Report performance of unimodal and multimodal models against baselines.",
     "content": ["Performance with participant-level intervals (Table T09; Fig. F05).",
                 "Incremental modality contribution (Fig. F06; Table T11)."],
     "rq": "RQ2", "nov": "N01", "evidence": "X05, X06 outputs.",
     "artifacts": "Figures F05, F06; Tables T09, T11.", "deps": "Model training (STEP 04)."},
    {"id": "4.4", "title": "Attraction Response Discordance and HRA-DI Validation", "pages": 1.75,
     "purpose": "Report the prevalence, direction, and conditions of discordance, and HRA-DI validation evidence.",
     "content": ["Concordance/discordance patterns (Fig. F07).", "HRA-DI framework and validation against baselines (Fig. F08; Table T10).",
                 "Moderators of discordance (robot- and human-related factors)."],
     "rq": "RQ3, RQ4", "nov": "N02, N03", "evidence": "X07, X08 outputs.",
     "artifacts": "Figures F07, F08; Table T10.", "deps": "Finalized HRA-DI formulation and paired data."},
    {"id": "4.5", "title": "Attraction-Specific Discrimination and Competing Explanations", "pages": 1.0,
     "purpose": "Report whether measurements distinguish attraction from arousal, anxiety, stress, novelty, and engagement.",
     "content": ["Discriminant results (Fig. F09).", "Effect sizes of competing-construct contrasts (Table T12, part).",
                 "If competing constructs are unavailable, this subsection is reduced and the limitation reported."],
     "rq": "RQ1, RQ5", "nov": "N05 (conditional)", "evidence": "X09 outputs.",
     "artifacts": "Figure F09; Table T12 (part).", "deps": "Competing constructs measured in source data."},
    {"id": "4.6", "title": "Explainable Feature Contributions and Cross-Modal Interactions", "pages": 1.25,
     "purpose": "Report global attributions and interactions with stability evidence.",
     "content": ["Global attributions (Fig. F10).", "Cross-modal interactions (Fig. F11).",
                 "Attribution stability across folds; associational interpretation only."],
     "rq": "RQ1, RQ5", "nov": "N04", "evidence": "X10 outputs.",
     "artifacts": "Figures F10, F11.", "deps": "Trained models."},
    {"id": "4.7", "title": "Generalization, Ablation, and Robustness Analysis", "pages": 1.25,
     "purpose": "Report generalization gaps, ablation, and robustness degradation.",
     "content": ["Leave-one-study-out results where feasible (Fig. F13; Table T13).",
                 "Robustness to noise, missing modalities, and window length.", "Ablation summary (Table T11 cross-reference)."],
     "rq": "RQ2, RQ6", "nov": "N06 (conditional)", "evidence": "X06, X12, X13 outputs.",
     "artifacts": "Figure F13; Tables T11, T13.", "deps": "≥2 compatible studies for external validation."},
    {"id": "4.8", "title": "Predictive Uncertainty and Individual Heterogeneity", "pages": 1.0,
     "purpose": "Report predictive and discordance uncertainty and between-participant heterogeneity.",
     "content": ["Interval coverage and calibration (Fig. F14).", "Random-effect variance and participant-level profiles (Fig. F12)."],
     "rq": "RQ4, RQ5, RQ6", "nov": "N03, N04", "evidence": "X11, X14 outputs.",
     "artifacts": "Figures F12, F14.", "deps": "Model and HRA-DI results."},
]

DISC = [
    {"id": "5.1", "title": "Interpretation of Principal Findings", "pages": 1.25,
     "purpose": "Answer RQ1–RQ6 using only reported evidence.",
     "content": ["One paragraph per RQ, linked to Table T14 (evidence mapping).", "Explicit alternative explanations for discordance (measurement error, arousal, novelty)."],
     "rq": "RQ1–RQ6", "nov": "N01–N06", "evidence": "Chapter IV results.",
     "artifacts": "Table T14.", "deps": "All results."},
    {"id": "5.2", "title": "Comparison with Previous Studies", "pages": 1.0,
     "purpose": "Position findings relative to verified prior work.",
     "content": ["Agreements and disagreements with prior HRI and affective-computing studies.", "Methodological reasons for differences (evaluation design, constructs)."],
     "rq": "RQ1–RQ3", "nov": "N01, N02", "evidence": "Verified references; Chapter IV.",
     "artifacts": "None planned.", "deps": "Results and STEP 02 bibliography."},
    {"id": "5.3", "title": "Theoretical, Mathematical, and Computational Contributions", "pages": 1.0,
     "purpose": "State contributions retained after verification and results.",
     "content": ["Only contributions supported by the final novelty matrix (Table T02) and results.", "Mathematical properties and limits of HRA-DI."],
     "rq": "RQ4, RQ5", "nov": "N01–N06 (verified subset only)", "evidence": "Final T02; validation results.",
     "artifacts": "Table T02 (final).", "deps": "Literature verification and X08."},
    {"id": "5.4", "title": "Practical and Ethical Implications", "pages": 0.75,
     "purpose": "Discuss design implications and ethical risks.",
     "content": ["Implications for social-robot design and evaluation.", "Risks: covert attraction inference, manipulation, privacy of physiological data; why physiological activation is not evidence of hidden attraction."],
     "rq": "RQ3, RQ6", "nov": "N02, N03", "evidence": "Results; ethics literature.",
     "artifacts": "None planned.", "deps": "Results."},
    {"id": "5.5", "title": "Limitations and Future Research", "pages": 1.0,
     "purpose": "State limitations transparently and propose future work.",
     "content": ["Sample size, dataset heterogeneity, construct coverage, observational design, measurement reliability.", "Future: preregistered paired-measurement experiments; longitudinal and in-the-wild studies."],
     "rq": "RQ6", "nov": "N05, N06", "evidence": "Results; data audit.",
     "artifacts": "None planned.", "deps": "Results."},
]

CONCLUSION = {
    "pages": 1,
    "purpose": "Summarize answers to the research questions, retained contributions, and implications.",
    "content": ["To be written only after Chapters IV–V are complete. No conclusions are stated in this outline.",
                "Structure: problem recap; principal evidence-based answers; retained contributions; limitations; future directions."],
    "rq": "RQ1–RQ6", "nov": "Verified subset of N01–N06",
    "evidence": "Chapters IV–V.", "artifacts": "None.", "deps": "All results.",
}

REF_PLAN = [
    ("C1 Human–robot attraction and social interaction", 12),
    ("C2 Attraction instruments and construct validity", 4),
    ("C3 Human physiological measurement and processing", 8),
    ("C4 Emotional and behavioral responses", 5),
    ("C5 Discordance, reliability, and measurement error", 9),
    ("C6 Multimodal ML and subject-independent evaluation", 5),
    ("C7 XAI, statistical methods, and uncertainty", 5),
    ("C8 Dataset evidence and ethical considerations", 2),
]
REF_MAX = 50

# --------------------------------------------------------------------------------------
# Conceptual figures (no data)
# --------------------------------------------------------------------------------------
def make_conceptual_figures() -> dict[str, Path]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    matplotlib.rcParams["font.family"] = "serif"
    matplotlib.rcParams["font.serif"] = ["Times New Roman", "Liberation Serif", "DejaVu Serif"]
    matplotlib.rcParams["svg.hashsalt"] = "hra"
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    def box(ax, x, y, w, h, text, fc="#ffffff", ec="#333333", fs=8.5, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    fc=fc, ec=ec, lw=1.0))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
                fontweight="bold" if bold else "normal")

    def arrow(ax, x1, y1, x2, y2, style="-|>", ls="-"):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle=style, lw=1.0, color="#333333", linestyle=ls))

    # F01 workflow
    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.2); ax.axis("off")
    steps = [
        "Data sources &\neligibility\n(3.2)", "Construct validation\n& harmonization\n(3.3)",
        "Signal processing\n& features\n(3.4)", "Multimodal\nmodelling\n(3.5)",
        "Discordance\nquantification\n(HRA-DI, 3.6)", "Explainability &\nstatistics\n(3.7)",
        "Robustness &\ngeneralization\n(3.8)", "Evidence mapping\nto RQ1–RQ6\n(IV–V)",
    ]
    w, h = 2.1, 1.25
    xs = [0.2, 2.75, 5.3, 7.85]
    for k, s in enumerate(steps):
        row = 0 if k < 4 else 1
        col = k if k < 4 else 7 - k
        x, y = xs[col], 2.6 if row == 0 else 0.55
        box(ax, x, y, w, h, s, fc="#eef3f8" if k != 4 else "#fdf1e3", fs=8)
    for c in range(3):
        arrow(ax, xs[c] + w, 3.225, xs[c + 1], 3.225)
        arrow(ax, xs[c + 1], 1.175, xs[c] + w, 1.175)
    arrow(ax, xs[3] + w / 2, 2.6, xs[3] + w / 2, 1.8)
    ax.text(5, 0.12, "Leakage control throughout: participant-disjoint folds · training-fold-only transforms · "
            "out-of-fold reference distributions", ha="center", fontsize=7.2, style="italic")
    ax.text(5, 4.08, "CONCEPTUAL DRAFT — STEP 01 (no data)", ha="center", fontsize=7, color="#888888")
    p1 = FIG_DIR / "F01_workflow.png"
    fig.savefig(p1, dpi=300, bbox_inches="tight", metadata={"Software": None}); plt.close(fig)

    # F02 conceptual framework
    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    ax.set_xlim(0, 10); ax.set_ylim(-0.12, 5.2); ax.axis("off")
    box(ax, 0.1, 3.3, 2.1, 1.1, "Human-related factors\n(e.g., attitudes,\nexperience)", fc="#eef3f8")
    box(ax, 0.1, 1.2, 2.1, 1.1, "Robot-related factors\n(e.g., appearance,\nbehavior)", fc="#eef3f8")
    box(ax, 2.9, 2.25, 1.7, 1.1, "Human–robot\ninteraction\ncontext", fc="#f4f4f4")
    resp = [("Self-reported\nattraction", 4.05, "#fdf1e3"), ("Physiological\nresponses", 2.95, "#ffffff"),
            ("Emotional\nresponses", 1.85, "#ffffff"), ("Behavioral\nresponses", 0.75, "#ffffff")]
    for t, y, fc in resp:
        box(ax, 5.4, y, 1.9, 0.85, t, fc=fc, fs=8)
    arrow(ax, 2.2, 3.85, 2.9, 3.0); arrow(ax, 2.2, 1.75, 2.9, 2.6)
    for _, y, _ in resp:
        arrow(ax, 4.6, 2.8, 5.4, y + 0.42)
    box(ax, 8.0, 1.6, 1.9, 2.4, "Cross-modal\nconcordance /\ndiscordance\n(N02, N03;\nprovisional)", fc="#fdf1e3", fs=8)
    for _, y, _ in resp:
        arrow(ax, 7.3, y + 0.42, 8.0, 2.8, style="-")
    box(ax, 2.6, 0.0, 4.9, 0.66, "Competing constructs: arousal · anxiety · stress · novelty ·\n"
        "curiosity · attention · engagement · acceptance", fc="#f9f9f9", fs=7.2)
    arrow(ax, 6.35, 0.66, 6.35, 0.75, ls="--")
    ax.text(5, 5.05, "CONCEPTUAL DRAFT — STEP 01 (no data; to be refined with verified literature)",
            ha="center", fontsize=7, color="#888888")
    p2 = FIG_DIR / "F02_framework.png"
    fig.savefig(p2, dpi=300, bbox_inches="tight", metadata={"Software": None}); plt.close(fig)
    return {"F01": p1, "F02": p2}


# --------------------------------------------------------------------------------------
# Document helpers
# --------------------------------------------------------------------------------------
def set_run_font(run, size=None, bold=None, italic=None, color=None):
    run.font.name = FONT
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.insert(0, rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(a), FONT)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color


def configure_style(style, size, bold=False, italic=False, before=0, after=6, color=None,
                    keep_next=False, align=None):
    style.font.name = FONT
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = color if color is not None else RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.insert(0, rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(a), FONT)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rfonts.get(qn(a)) is not None:
            del rfonts.attrib[qn(a)]
    pf = style.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.15
    pf.keep_with_next = keep_next
    if align is not None:
        pf.alignment = align


def setup_document() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.orientation = WD_ORIENT.PORTRAIT
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(2.54))
    sec.header_distance = Cm(1.25)
    sec.footer_distance = Cm(1.25)

    st = doc.styles
    configure_style(st["Normal"], 12, after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    configure_style(st["Title"], 16, bold=True, after=12, align=WD_ALIGN_PARAGRAPH.CENTER)
    # remove Title border/theme colour inherited from the default template
    tppr = st["Title"].element.get_or_add_pPr()
    for b in tppr.findall(qn("w:pBdr")):
        tppr.remove(b)
    configure_style(st["Heading 1"], 14, bold=True, before=12, after=6, keep_next=True,
                    align=WD_ALIGN_PARAGRAPH.LEFT)
    configure_style(st["Heading 2"], 12, bold=True, before=9, after=4, keep_next=True,
                    align=WD_ALIGN_PARAGRAPH.LEFT)
    configure_style(st["Caption"], 10, bold=False, italic=False, before=3, after=9,
                    align=WD_ALIGN_PARAGRAPH.CENTER)
    for name in ("List Bullet",):
        configure_style(st[name], 11, after=2, color=NOTE_COLOR, align=WD_ALIGN_PARAGRAPH.LEFT)
    note = st.add_style("Outline Note", WD_STYLE_TYPE.PARAGRAPH)
    note.base_style = st["Normal"]
    configure_style(note, 11, after=3, color=NOTE_COLOR, align=WD_ALIGN_PARAGRAPH.LEFT)
    tcell = st.add_style("Table Text", WD_STYLE_TYPE.PARAGRAPH)
    tcell.base_style = st["Normal"]
    configure_style(tcell, 9.5, after=0, align=WD_ALIGN_PARAGRAPH.LEFT)
    tcell.paragraph_format.line_spacing = 1.0
    eq = st.add_style("Equation", WD_STYLE_TYPE.PARAGRAPH)
    eq.base_style = st["Normal"]
    configure_style(eq, 12, before=3, after=3, align=WD_ALIGN_PARAGRAPH.LEFT)
    eq.paragraph_format.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM / 2), WD_TAB_ALIGNMENT.CENTER)
    eq.paragraph_format.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM), WD_TAB_ALIGNMENT.RIGHT)

    # Header and automatic page numbering in footer
    hp = sec.header.paragraphs[0]
    hp.style = st["Outline Note"]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = hp.add_run("HUMAN_ROBOT_ATTRACTION_Q1 · STEP 01 manuscript outline · not for citation")
    set_run_font(r, size=8, italic=True, color=NOTE_COLOR)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(fp, "PAGE", "1", size=10)
    r = fp.add_run(" / "); set_run_font(r, size=10)
    add_field(fp, "NUMPAGES", "1", size=10)

    cp = doc.core_properties
    cp.title = "01 Paper Outline — " + TITLE
    cp.author = "HUMAN_ROBOT_ATTRACTION_Q1 (outline generated by scripts/build_outline.py)"
    cp.subject = "STEP 01 manuscript outline (planning document)"
    cp.keywords = "human-robot interaction; attraction; affective computing; explainable AI; outline"
    return doc


def add_field(paragraph, instr: str, cached: str, size=10):
    def mk(xml):
        return parse_xml(xml)
    r1 = paragraph.add_run(); set_run_font(r1, size=size)
    r1._r.append(mk(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
    r2 = paragraph.add_run(); set_run_font(r2, size=size)
    r2._r.append(mk(f'<w:instrText {nsdecls("w")} xml:space="preserve"> {instr} </w:instrText>'))
    r3 = paragraph.add_run(); set_run_font(r3, size=size)
    r3._r.append(mk(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>'))
    r4 = paragraph.add_run(cached); set_run_font(r4, size=size)
    r5 = paragraph.add_run(); set_run_font(r5, size=size)
    r5._r.append(mk(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))


def heading(doc, text, level):
    p = doc.add_heading(text, level=level)
    for r in p.runs:
        set_run_font(r)
    return p


def note(doc, text, label=None, italic=False, keep_next=False):
    p = doc.add_paragraph(style="Outline Note")
    p.paragraph_format.keep_with_next = keep_next or not text
    if label:
        r = p.add_run(label + ": "); set_run_font(r, bold=True)
    r = p.add_run(text); set_run_font(r, italic=italic)
    return p


def bullets(doc, items):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(it); set_run_font(r)


def caption(doc, kind: str, number: int, text: str):
    p = doc.add_paragraph(style="Caption")
    label = "Fig. " if kind == "Figure" else "Outline Table "
    r = p.add_run(label); set_run_font(r, bold=True, size=10)
    add_field(p, f"SEQ {kind.replace(' ', '_')} \\* ARABIC", str(number), size=10)
    p.runs[-1].font.bold = True
    for rr in p.runs:
        rr.font.bold = True
    r = p.add_run(". " + text); set_run_font(r, size=10)
    return p


def table(doc, header, rows, widths_cm):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = doc.styles["Table Grid"]
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.paragraphs[0].style = doc.styles["Table Text"]
        r = c.paragraphs[0].add_run(h); set_run_font(r, size=9.5, bold=True)
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="E7E6E6"/>')
        c._tc.get_or_add_tcPr().append(shd)
    # repeat header row
    trpr = t.rows[0]._tr.get_or_add_trPr()
    trpr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].paragraphs[0].style = doc.styles["Table Text"]
            r = cells[i].paragraphs[0].add_run(str(val)); set_run_font(r, size=9.5)
    for row in t.rows:
        for i, w in enumerate(widths_cm):
            row.cells[i].width = Cm(w)
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths_cm[i] / 2.54 * 1440)))
    tblpr = t._tbl.tblPr
    tblpr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    return t


def equation(doc, eq_id: str):
    desc, omml = EQUATIONS[eq_id]
    p = doc.add_paragraph(style="Equation")
    p.paragraph_format.keep_with_next = True
    r = p.add_run("\t"); set_run_font(r)
    p._p.append(parse_xml(f'<m:oMath {nsdecls("m", "w")}>{omml}</m:oMath>'))
    r = p.add_run(f"\t({eq_id})"); set_run_font(r)
    note(doc, f"{eq_id}: {desc}", italic=True)


def planning_block(doc, sec: dict, figs: dict, counters: dict):
    note(doc, f"Page allocation: {sec['pages']:g} page(s).", label="Outline", keep_next=True)
    for key, label in FIELD_ORDER:
        val = sec[key]
        if isinstance(val, list):
            note(doc, "", label=label)
            bullets(doc, val)
        else:
            note(doc, val, label=label)
    if sec.get("equations"):
        note(doc, "Established formulations to be cited; notation provisional and to be aligned with the "
                  "implementation (docs/EQUATION_REGISTRY.md).", label="Planned equations (editable)",
             keep_next=True)
        for e in sec["equations"]:
            equation(doc, e)
    if sec.get("figure"):
        fid = sec["figure"]
        doc.add_picture(str(figs[fid]), width=Cm(15.0))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.paragraphs[-1].paragraph_format.keep_with_next = True
        counters["fig"] += 1
        title = {"F01": "Overall research methodology workflow",
                 "F02": "Conceptual framework of human–robot attraction"}[fid]
        caption(doc, "Figure", counters["fig"], f"{title} [{fid}; conceptual draft, STEP 01, no data].")
    if sec.get("novelty_table"):
        counters["tab"] += 1
        caption(doc, "Outline Table", counters["tab"], "Candidate novelty matrix (provisional; verification pending)")
        table(doc, ["ID", "Candidate novelty", "Tier", "Verification status"],
              NOVELTIES, [1.2, 8.3, 2.6, 3.8])
        doc.add_paragraph(style="Outline Note")


# --------------------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------------------
def build() -> Path:
    figs = make_conceptual_figures()
    doc = setup_document()
    counters = {"fig": 0, "tab": 0}

    # TITLE
    p = doc.add_paragraph(style="Title")
    r = p.add_run(TITLE); set_run_font(r, size=16, bold=True)
    p = doc.add_paragraph(style="Outline Note"); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Manuscript Outline — STEP 01 Planning Document (working title; provisional internal formatting)")
    set_run_font(r, italic=True)

    # Outline control sheet (not a manuscript heading)
    note(doc, "Text in grey with bold labels (\"Outline\", \"Scientific purpose\", etc.) is a planning instruction, "
              "not manuscript text. This outline contains no manuscript-ready scientific claims, no experimental "
              "findings, and no bibliography; citations are descriptive placeholders to be resolved in STEP 02. "
              "All research questions and candidate novelties are provisional. Formatting (A4, Times New Roman, "
              "12 pt, 1.15 spacing, 2.54 cm margins) is an internal drafting setting, not a verified publisher "
              "requirement.", label="Reading convention")
    counters["tab"] += 1
    caption(doc, "Outline Table", counters["tab"], "Page budget of the completed manuscript (planning target 38 pages; ceiling 40)")
    rows = [(n, f"{p_:g}") for n, p_ in PAGE_BUDGET] + [("Total", f"{sum(p_ for _, p_ in PAGE_BUDGET):g}")]
    t = table(doc, ["Manuscript part", "Planned pages"], rows, [11.0, 4.0])
    for c in t.rows[-1].cells:
        for r in c.paragraphs[0].runs:
            r.font.bold = True
    doc.add_paragraph(style="Outline Note")

    # AUTHOR INFORMATION
    heading(doc, "AUTHOR INFORMATION", 1)
    note(doc, "[Author Name 1]¹*, [Author Name 2]², [Author Name 3]¹ — placeholders only; final authorship "
              "and order decided by the Research Lead.", label="Authors")
    note(doc, "¹[Department, Institution, City, Country]; ²[Department, Institution, City, Country].", label="Affiliations")
    note(doc, "*[Corresponding author e-mail]; ORCID: [to be provided].", label="Correspondence")

    # ABSTRACT
    heading(doc, "ABSTRACT", 1)
    note(doc, "Approximately 0.85 page within the 1-page Abstract and Keywords budget; single paragraph of "
              "approximately 200–250 words (to be adjusted to the target journal).", label="Outline")
    note(doc, "", label="Planned structure")
    bullets(doc, ["Background and problem: attraction toward robots and possible discordance between self-report and other responses.",
                  "Objective: multidimensional modelling, discordance quantification with uncertainty, explainable heterogeneity analysis.",
                  "Methods: eligible datasets, grouped subject-independent evaluation, model families, HRA-DI (if validated), explainability.",
                  "Results: [PENDING — to be written only from actual experiments].",
                  "Conclusion and implications: [PENDING]."])
    note(doc, "RQ1–RQ6; N01–N06 (only verified contributions mentioned).", label="Alignment")

    # KEYWORDS
    heading(doc, "KEYWORDS", 1)
    note(doc, "Human–robot interaction; attraction; affective computing; psychophysiological computing; "
              "multimodal machine learning; explainable artificial intelligence; response discordance; "
              "uncertainty quantification. (Candidate list; 5–8 keywords to be finalized against journal guidance.)",
         label="Candidate keywords")

    # I. INTRODUCTION
    heading(doc, "I. INTRODUCTION", 1)
    planning_block(doc, INTRO, figs, counters)
    counters["tab"] += 1
    caption(doc, "Outline Table", counters["tab"], "Provisional research questions")
    table(doc, ["ID", "Research question (provisional)"], RQS, [1.4, 14.5])
    doc.add_paragraph(style="Outline Note")

    chapters = [("II. LITERATURE REVIEW", LIT, None), ("III. RESEARCH METHODOLOGY", METHOD, None),
                ("IV. RESULTS", RESULTS, PENDING), ("V. DISCUSSION", DISC,
                 "Discussion content depends entirely on Chapter IV; only the planned argument structure is given.")]
    for ch_title, subs, ch_note in chapters:
        heading(doc, ch_title, 1)
        budget = dict(PAGE_BUDGET)
        key = ch_title.split(". ", 1)[0] + ". " + ch_title.split(". ", 1)[1].title()
        note(doc, f"Chapter page allocation: {budget.get(key, '')} pages; "
                  f"{len(subs)} subsections.", label="Outline", keep_next=True)
        if ch_note:
            note(doc, ch_note, label="Status", keep_next=True)
        for s in subs:
            heading(doc, f"{s['id']} {s['title']}", 2)
            planning_block(doc, s, figs, counters)

    heading(doc, "VI. CONCLUSION", 1)
    planning_block(doc, CONCLUSION, figs, counters)

    heading(doc, "DECLARATIONS", 1)
    note(doc, "Declarations, Data Availability, and Code Availability together ≈ 0.75 page; References ≈ 3.25 pages "
              "(4 pages in total).", label="Outline")
    bullets(doc, ["Funding: [placeholder].",
                  "Conflicts of interest: [placeholder].",
                  "Ethics approval: secondary analysis of de-identified data; cite original ethics approvals and licences of each source dataset.",
                  "Author contributions (CRediT taxonomy): [placeholder].",
                  "Use of generative AI tools: disclosure statement required per journal policy (AI-assisted planning and code generation)."])
    heading(doc, "DATA AVAILABILITY", 1)
    note(doc, "State source datasets, access conditions, and licences. Participant-level data are not "
              "redistributed by this project; derived non-identifiable artefacts may be shared where licences permit.",
         label="Outline")
    heading(doc, "CODE AVAILABILITY", 1)
    note(doc, "Public repository (to be decided) with pipeline code, configurations, seeds, and environment "
              "specification; release archived with a persistent identifier at acceptance.", label="Outline")

    heading(doc, "REFERENCES", 1)
    note(doc, f"IEEE numbered style; at most two adjacent citations in prose; a hard maximum of {REF_MAX} "
              "references, including any correction or erratum notices cited separately, prioritizing Scopus-indexed "
              "journal articles from the latest five years. Every entry must have verified metadata (authors, title, "
              "venue, year, DOI) from authoritative sources. The verified bibliography is maintained outside this "
              "outline (references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris); IEEE numbers are assigned by order of "
              "first citation during drafting. The category targets below are flexible planning allocations.",
         label="Policy")
    counters["tab"] += 1
    caption(doc, "Outline Table", counters["tab"], "Reference category planning allocation (no citations listed)")
    total = sum(n for _, n in REF_PLAN)
    assert total == REF_MAX, total
    table(doc, ["Reference category", "Planning target"],
          [(c, str(n)) for c, n in REF_PLAN] + [("Total (hard maximum)", str(REF_MAX))], [12.0, 3.9])

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_DOCX)
    return OUT_DOCX


if __name__ == "__main__":
    out = build()
    print(f"Wrote {out.relative_to(ROOT)}")
    sys.exit(0)

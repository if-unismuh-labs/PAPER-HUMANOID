# Correction and Erratum Investigation (REF-02 §7)

Date: 2026-12-16 · Sources: Crossref REST API (update relations), publisher landing pages (blocked: HTTP 403 for automated access), web-search index snippets of the notice text.

## R06 — Leshner & Johnson (2024), *Journal of Social and Personal Relationships*

| Field | Value |
|---|---|
| Original DOI | 10.1177/02654075241234377 |
| Notice DOI | 10.1177/02654075241246043 |
| Notice title (Crossref) | Corrigendum to "Technically in love: Individual differences relating to sexual and platonic relationships with robots" |
| Crossref relation | `update-to` → 10.1177/02654075241234377, type `correction`, source `publisher`, dated 2024-04-07 |
| Notice location | *J. Soc. Pers. Relat.* 42, p. 980 |
| Notice text retrieved | PARTIAL — via search-index snippet of the publisher PDF (publisher site returned 403) |
| Content (as retrieved) | The authors had not included a note in the Acknowledgement section; the corrigendum adds an acknowledgement and an Author's Note stating that the research was conducted at the University of Victoria as part of the lead author's Master's thesis. |

Impact assessment:

| Aspect | Affected? |
|---|---|
| Author metadata (names/order) | No evidence |
| Affiliation | Contextual note only (thesis origin) |
| Tables or figures | No evidence |
| Dataset characteristics | No |
| Statistical results | No |
| Methodological interpretation | No |
| Scientific conclusions | No |

Decision: the correction is administrative (acknowledgement/author note). **No separate bibliography slot is required**; cite the original article. The notice DOI is recorded in the RIS note field and in the integrity matrix. Residual uncertainty: the full notice text was only partially visible; verify on the publisher page during drafting.

## R40 — Dang & Liu (2024), *Technological Forecasting and Social Change*

| Field | Value |
|---|---|
| Original DOI | 10.1016/j.techfore.2024.123683 |
| Notice DOI | 10.1016/j.techfore.2024.123804 |
| Notice title (Crossref) | Corrigendum to "Viewing machines as humans but humans as machines? Social connectedness shapes the robot anthropomorphism-dehumanization link" [Technol. Forecast. Soc. Chang. 208 (2024) 1–11/123683] |
| Crossref relation | `update-to` → 10.1016/j.techfore.2024.123683, type `erratum`, source `publisher`, dated 2024-12 |
| Notice location | *Technol. Forecast. Soc. Change* 209, article 123804 |
| Notice text retrieved | PARTIAL — search-index snippet only (ScienceDirect returned 403; Elsevier API requires a key) |
| Content (as retrieved) | "Additionally, the description of dehumanization measurement used in Study 2 (Section 4.1.2.4) should state 'having desire' instead of 'having intent' and 'the capacity for desire and emotions' instead of 'the capacity for intent and emotions'." The word "Additionally" indicates at least one further correction that could not be read. |

Impact assessment:

| Aspect | Affected? |
|---|---|
| Author metadata | Unknown (not visible) |
| Affiliation | Unknown |
| Tables or figures | Unknown (not visible) |
| Dataset characteristics | No evidence |
| Statistical results | No evidence in the visible portion |
| Methodological interpretation | **Yes, partially** — wording of the dehumanization (agency) items in Study 2 is corrected |
| Scientific conclusions | No evidence in the visible portion |

Decision: the manuscript cites R40 only for the moderating role of social connectedness in anthropomorphism (human-related factor, Section 2.1); it does not rely on the Study 2 dehumanization item wording. **No separate bibliography slot is reserved.** Condition: if the manuscript ever describes R40's dehumanization measures or Study 2 results in detail, the corrigendum must be read in full and cited as an additional entry. Status in the integrity matrix: ERRATUM (publisher-sourced).

## Bibliography-slot consequence

Neither notice requires a separate entry under current use, so all five replacement slots remain available (45 retained + 5 new = 50).

## REF-03 update (2026-12-17)

- **R40 removed** from the active bibliography in the REF-03 swap (see exclusion registry). Its erratum (10.1016/j.techfore.2024.123804) no longer requires attention.
- **N-D303 — Welsch et al. (2020), *PLOS ONE* 15(4): e0231539.**
  - Notice: 10.1371/journal.pone.0239935 (Crossref `update-to`, type `correction`, publisher-sourced), 24 Sep 2020.
  - Full notice text was read on the PLOS site (open access). It is a *Notice of Republication*: incorrect versions of Fig. 3 and of the Supporting Information files were published in error, and the article was republished on 18 May 2020.
  - Impact: tables/figures yes (Fig. 3); dataset files yes (Supporting Information). No reported change to statistical results or conclusions.
  - The S1–S3 files used in DATA-01C were downloaded on 2026-12-16 from the current article page, so they are the corrected (republished) versions.
  - Decision: cite the original DOI. **No separate bibliography slot.** Mention the republication in the Data Availability statement if the dataset is used.

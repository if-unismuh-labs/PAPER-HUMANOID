# DATA-01 candidate record schema (JSON object per dataset)
dataset_id            string (assigned range per agent)
name                  string
repository            Zenodo/OSF/Figshare/Dataverse/OpenNeuro/Mendeley/IEEE DataPort/GitHub/Kaggle/PhysioNet/University/Supplementary/Other
dataset_doi           string or ""
landing_url           string
download_files        list of {name, url, size_bytes, md5 or ""}  (from repository metadata; "" if unknown)
linked_publication_doi string or ""   (verify via Crossref if given)
year_published        int (dataset or paper)
collection_period     string (e.g. "2021-03..2021-07", "not reported")
n_participants_independent  int or "not reported"
n_participants_basis  METADATA | PAPER | INSPECTED | ESTIMATE
n_sessions            int or text
n_observations        text with unit (e.g. "~146 participants x 3 scenes; E4 EDA 4 Hz") and basis
n_features            text
attraction            {present: true/false/"unclear", types: [social, physical, emotional, romantic, sexual, task, attractiveness, other], instrument: text, item_level: true/false/"unclear", construct_validity: text}
physiological         list of {signal, sampling_rate_hz or "", device}
emotional             list (e.g. SAM valence/arousal, PANAS, anxiety, stress)
behavioral            list (eye tracking, gaze, RT, proximity, movement, interaction logs)
individual            list (demographics, personality, NARS, experience)
robot                 list (robot identity, anthropomorphism level, condition)
raw_media_only        true if the only response data are raw video/audio/images
participant_id        true/false/"unclear";  session_id: same;  condition_labels: same
paired_same_participants true/false/"unclear"   (attraction label and response modality from the SAME participants under compatible conditions)
format                text;  total_size_bytes int or "";  version text;  license text
access                OPEN | REGISTRATION | ON_REQUEST | RESTRICTED | NOT_AVAILABLE
access_contact        public contact route only (repository request button, corresponding-author institutional email as printed in the paper), "" otherwise
quality_notes, leakage_risks, cross_dataset_compatibility, storage_compute   text
evidence_level        METADATA_ONLY | DOCUMENTATION_READ | SAMPLE_INSPECTED
evidence_urls         list
proposed_tier         A | B | C | D | E | X
tier_rationale        text
novelty_support       {N01..N06: SUPPORTS | PARTIAL | NO, plus "note"}
exclusion_reason      text ("" if not excluded)
notes                 text

Tiers: A attraction + physiology + emotion + behavior paired (same participants); B attraction + >=1 additional paired modality;
C attraction-specific questionnaires/surveys only; D psychophysiological/behavioral HRI without a direct attraction label;
E contextual/comparator (e.g., human-human attraction with physiology, robot-appearance norm databases); X not eligible.
Construct rule: attraction is present ONLY if an instrument explicitly measures attraction/attractiveness (social, physical, emotional,
romantic, sexual, task attraction; interpersonal attraction scales; rated attractiveness; desire for romantic/sexual relationship with the robot).
Liking/likeability, trust, acceptance, engagement, arousal are NOT attraction (record them in emotional/other fields). Do not join participants
across studies. Never fabricate numbers; write "not reported".
Search log entry: {query, source, date (UTC), n_results_screened, n_kept, note}.

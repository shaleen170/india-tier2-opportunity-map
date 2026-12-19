# India Tier-2 Opportunity Map — Decision Pack

This repository contains the complete Decision Pack for the **Consumer Brand Market Expansion (India)** problem statement: scoring Tier-2 districts to build a launch shortlist for a consumer brand expanding into new Indian cities. All data is synthetic and generated deterministically by `generate_data.py`.

## Run Order

Run all commands from the **repository root** (do not run scripts from inside `code/`):

```bash
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

Running these four commands in order regenerates `data/` (not committed) and reproduces every file in `outputs/` verbatim.

## Data Fingerprint

Verified in `outputs/fingerprint.txt`:

```text
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Pinned Cleaning Rules Rationale (Part A)

Values used for imputation (`median_valid_literacy = 75.4000`, `mean_internet_observed = 27.9530`, and `mean_smartphone_observed = 25.1102`) were computed strictly **before** any replacements or joins were applied so that imputed figures could not distort the summary statistics used to fill them.

1. **Drop exact duplicate rows (`duplicate_rows = 12`)**: Exact copies inflate district counts and distort averages without adding new information, so keeping the first occurrence preserves every unique district while removing double-counting.
2. **Count defects before replacement**: Auditing raw defects right after deduplication establishes a clean baseline of data quality before any values are modified.
3. **Standardise state names (`19` raw spellings to `12` states)**: Stripping whitespace, lower-casing, and mapping abbreviations (`M.P.`, `U.P.`, `TamilNadu`, `W. Bengal`) prevents the same state from splitting into fragmented groups during aggregation.
4. **Replace impossible literacy values above 100 (`impossible_literacy = 3`) with the pre-computed median of valid values (`75.4000`)**: A literacy rate over 100% is a data-entry error (stray leading digit), and replacing it with the valid-value median preserves the district record without letting an outlier skew the distribution.
5. **Fill blank digital indicators (`blank_internet = 14`, `blank_smartphone = 11`) with pre-computed full-table means (`27.9530` and `25.1102`)**: Retaining districts that have valid demographic and income records avoids unnecessary sample loss while mean imputation keeps the overall indicator average unchanged.
6. **Inner join on `district_id` (`inner_merge_rows = 236`, `economy_only_rows = 10`)**: Scoring requires both demographic and digital-economy attributes, so districts missing from the demographic table cannot be assigned a city tier or growth rate and are excluded from the analytical frame.
7. **Drop joined rows with `population_2021 == 0` (`2` districts dropped, leaving `234`)**: A zero 2021 population represents a missing census estimate that would produce an invalid `-100%` growth rate, so those rows must be removed before computing growth.
8. **Derive `growth_pct`**: Computing percentage growth over the 2011–2021 interval normalises expansion across districts of different baseline population sizes.
9. **Filter to the Tier-2 pool (`districts_Tier_2 = 107`)**: Leadership's expansion mandate targets Tier-2 cities specifically, so restricting scoring to Tier-2 prevents Tier-1 metros or smaller Tier-3 districts from distorting z-score means and standard deviations.

## Repository Layout

- `generate_data.py` — Provided synthetic data generator (verbatim).
- `helpers.py` — Provided shared helper functions (verbatim).
- `requirements.txt` — Exact Python package versions (`pandas`, `numpy`, `scipy`).
- `code/part_a.py` — Data loading, fingerprinting, pinned cleaning, and Tier-2 pool construction.
- `code/part_b.py` — State-level Tier-2 aggregation and indicator correlation matrix.
- `code/part_c.py` — Z-score standardisation, weighted launch scoring, top-10 shortlist, and sensitivity checks.
- `outputs/fingerprint.txt` — Raw data verification fingerprint.
- `outputs/part_a_results.txt` — Part A cleaning audit and Tier-2 summary metrics.
- `outputs/part_b_results.txt` — Part B state leaders and correlation metrics.
- `outputs/part_b_state_table.csv` — State-level Tier-2 averages sorted by growth descending.
- `outputs/part_b_correlation.csv` — 4x4 Pearson correlation matrix for the Tier-2 pool.
- `outputs/part_c_results.txt` — Part C top ranks, cut-off scores, and weight-sensitivity stability counts.
- `outputs/part_c_top10.csv` — Ranked top-10 Tier-2 district shortlist with z-scores and composite score.
- `docs/kpi_tree.md` — North Star KPI tree, drivers, guardrails, and metric owners.
- `docs/data_dictionary.md` — Column-level schema, owners, and data-quality risks.
- `docs/part_b_findings.md` — Written diagnostic findings on state spread, multicollinearity, and limitations.
- `docs/part_c_findings.md` — Written shortlist recommendation, stability tiers, and caveats.
- `docs/chart_spec.md` — Specifications and source tables for three decision charts and dashboard layout.
- `docs/executive_memo.md` — Executive memo (under 300 words) for leadership.
- `agent/agent_spec.md` — Insight assistant specification, autonomy level, and guardrails.
- `agent/grounding_pack.md` — Verified facts and decision guidelines for the assistant.
- `agent/baseline_run.md` — Unguided baseline chat prompt and reply log.
- `agent/run_1.md` — Guided chat prompt (with spec and grounding pack) and reply log.
- `agent/verification_log.md` — Claim-by-claim audit, defect analysis, and baseline-vs-guided comparison.

## AI Assistance Note

An AI assistant helped draft and structure the Python scripts (`code/part_a.py`, `code/part_b.py`, `code/part_c.py`) and edit the Markdown documentation for clarity and formatting. Every script was executed locally from the repository root, every numerical output in `outputs/` was generated directly by those scripts, and all quoted numbers across `docs/` and `agent/` were verified against the committed output files.

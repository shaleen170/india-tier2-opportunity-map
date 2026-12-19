# KPI Tree — India Tier-2 Launch Shortlist

## Tree Structure

| Level | Metric | Exact Formula / Source Column | Current Value | Owning Team | Relationship / Risk Explanation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **North Star** | Launch attractiveness of the shortlist | Mean of `score` across the 10 rows of `outputs/part_c_top10.csv` | `1.2813` | Corporate Strategy & Market Expansion | Composite index measuring how strongly the 10 shortlisted Tier-2 districts outperform the 107-district Tier-2 pool on growth, literacy, and digital adoption. |
| **Influencing Metric 1** | Shortlist mean standardised population growth | Mean of `z_growth` across the 10 rows of `outputs/part_c_top10.csv`, where `z_growth = (growth_pct - mean) / std` | `1.5227` | Market Intelligence & Demographics Team | Carries a `0.40` weight in the composite score, contributing `0.40 * 1.5227 = 0.6091` directly to the North Star; selecting faster-growing districts raises the shortlist score the fastest. |
| **Influencing Metric 2** | Shortlist mean standardised literacy | Mean of `z_literacy` across the 10 rows of `outputs/part_c_top10.csv`, where `z_literacy = (literacy_pct - mean) / std` | `1.2624` | Brand & Consumer Insights Team | Carries a `0.30` weight in the composite score, contributing `0.30 * 1.2624 = 0.3787` directly to the North Star; selecting higher-literacy districts lifts brand-messaging comprehension and score. |
| **Influencing Metric 3** | Shortlist mean standardised internet adoption | Mean of `z_internet` across the 10 rows of `outputs/part_c_top10.csv`, where `z_internet = (internet_users_pct - mean) / std` | `0.9782` | Digital Growth & E-Commerce Team | Carries a `0.30` weight in the composite score, contributing `0.30 * 0.9782 = 0.2935` directly to the North Star; selecting more digitally connected districts improves online acquisition readiness and score. |
| **Guardrail 1** | Tier-2 mean per-capita income | `tier2_mean_income_inr` in `outputs/part_a_results.txt` | `INR 85,338.1682` | Commercial Finance & Pricing Team | Pushing the North Star by over-weighting population growth can pull in fast-growing but lower-income districts, eroding actual purchasing power even though income is excluded from the weighted score to avoid multicollinearity. |
| **Guardrail 2** | Share of imputed internet values | `blank_internet / economy_rows` from `outputs/part_a_results.txt` (`14 / 246`) | `0.0569` (5.69%) | Data Engineering & Governance Team | Pushing the North Star without monitoring imputation rates risks ranking districts on mean-filled placeholder values rather than observed internet penetration, creating false confidence in digital readiness. |
| **Guardrail 3** | Districts lost to join and zero-population exclusions | `economy_only_rows` (`10`) + (`inner_merge_rows - rows_after_dropping_zero_population` = `236 - 234 = 2`) from `outputs/part_a_results.txt` | `12` districts (`10` unmatched + `2` zero-population) | Data Operations & Master Data Management Team | Pushing the North Star by aggressively dropping incomplete records instead of fixing upstream data joins can silently exclude high-potential Tier-2 districts before they are ever scored. |

## Arithmetic Verification of the North Star

From the 10 rows of `outputs/part_c_top10.csv`:

- `0.40 * 1.5227 + 0.30 * 1.2624 + 0.30 * 0.9782 = 0.60908 + 0.37872 + 0.29346 = 1.28126`, which rounds to **`1.2813`** and reproduces the mean of the ten `score` values (`1.2813`, with a `0.0001` rounding difference if intermediate products are rounded to 4 decimals before summing).

## Why Raising Pool Means Does Not Raise the North Star

Raising the Tier-2 pool means (`tier2_mean_growth_pct = 11.3003`, `tier2_mean_literacy_pct = 75.5271`, `tier2_mean_internet_pct = 27.3951`) would not raise the North Star because z-scores are centred on the pool means, so the pool means set the zero point and only a district's position relative to them moves its score.

## Analytical Role of This Tree

This KPI tree is **descriptive** of how the shortlist's relative attractiveness is currently constructed from historical indicators and data-quality constraints, while Part C adds a **prescriptive** decision layer by applying explicit management weights and sensitivity tests to recommend which specific districts leadership should launch in first.

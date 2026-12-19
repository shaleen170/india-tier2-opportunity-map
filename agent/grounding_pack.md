# Grounding Pack — India Tier-2 Launch Shortlist

## 1. Grounding Data (Verified Facts from Committed Outputs)

1. **Cleaned Tier-2 scoring pool size**: `107` Tier-2 districts across `12` states (`districts_Tier_2 = 107` in `outputs/part_a_results.txt`; `state_count_tier2 = 12` in `outputs/part_b_results.txt`).
2. **Data cleaning audit**: `12` exact duplicate rows were removed from `248` raw demographic rows (`duplicate_rows = 12`), `19` raw state spellings were standardised to `12`, `3` impossible literacy values (>100%) were replaced with `median_valid_literacy = 75.4000`, `14` blank internet values (`5.69%` of `246` economy rows) were filled with `mean_internet_observed = 27.9530`, `10` economy-only districts did not match demographics (`economy_only_rows = 10`), and `2` joined districts were dropped for `population_2021 = 0` (`outputs/part_a_results.txt`).
3. **Tier-2 pool averages**: Mean population growth = `11.3003%`, mean literacy = `75.5271%`, mean internet adoption = `27.3951%`, and mean per-capita income = `INR 85,338.1682` (`outputs/part_a_results.txt`).
4. **State leaders in Tier-2**: Tamil Nadu leads mean growth (`15.7766%`) and mean literacy (`81.8444%`), while Kerala leads mean internet adoption (`46.9667%`) (`outputs/part_b_results.txt`).
5. **Multicollinearity check**: Exactly `1` indicator pair exceeds `|r| > 0.70` — `internet_users_pct & per_capita_income_inr` (`r = 0.8077`) — so `per_capita_income_inr` receives zero weight in the launch score to prevent double-counting (`outputs/part_b_results.txt`, `outputs/part_b_correlation.csv`).
6. **Remaining indicator correlations**: `corr_growth_literacy = 0.1664`, `corr_growth_internet = -0.0237`, `corr_literacy_internet = 0.4018`, and `corr_literacy_income = 0.3111` (`outputs/part_b_results.txt`).
7. **Base scoring formula**: `score = 0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet`, standardised across the `107` Tier-2 districts (`outputs/part_c_top10.csv`).
8. **Top-3 and cut-off scores**: Rank 1 is `1225` (Jainagar, West Bengal, `1.9207`); Rank 2 is `1130` (Jaigarh, Tamil Nadu, `1.5845`); Rank 3 is `1150` (Surnagar, Kerala, `1.5521`); Rank 10 is `1167` (Ramwada, Punjab, `0.8868`); Rank 11 score is `0.7915` — a cut-off gap of `0.0953` (`outputs/part_c_results.txt`, `outputs/part_c_top10.csv`).
9. **Weight-sensitivity overlaps**: Against the base top 10, the growth-heavy weights (`0.60/0.20/0.20`) retain `9` districts, literacy-heavy (`0.20/0.50/0.30`) retain `9`, and digital-heavy (`0.25/0.25/0.50`) retain `7` (`outputs/part_c_results.txt`).
10. **Weight-stable districts (`6` of 10)**: `stable_in_all_four_count = 6`, with IDs `1123; 1130; 1146; 1148; 1150; 1225` (Devora, Jaigarh, Shivgarh, Devganj, Surnagar, Jainagar) (`outputs/part_c_results.txt`, `outputs/part_c_top10.csv`).
11. **Borderline districts (`4` of 10)**: `1210` (Bhaur, Odisha, `1.0724`), `1125` (Lakpally, Tamil Nadu, `1.0523`), `1142` (Laknagar, Kerala, `0.9229`), and `1167` (Ramwada, Punjab, `0.8868`) (`outputs/part_c_top10.csv`).
12. **Geographic spread**: The top 10 span `5` distinct states (`top10_states_distinct = 5`): Kerala (`4`), Tamil Nadu (`3`), West Bengal (`1`), Odisha (`1`), and Punjab (`1`) (`outputs/part_c_results.txt`, `outputs/part_c_top10.csv`).

### Full Top-10 Reference Table (`outputs/part_c_top10.csv`)

| Rank | `district_id` | State | District | `z_growth` | `z_literacy` | `z_internet` | `score` | Stable in All 4? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `1225` | West Bengal | Jainagar | `2.3349` | `2.1200` | `1.1693` | `1.9207` | Yes |
| 2 | `1130` | Tamil Nadu | Jaigarh | `2.4970` | `1.3896` | `0.5629` | `1.5845` | Yes |
| 3 | `1150` | Kerala | Surnagar | `1.4684` | `1.1326` | `2.0833` | `1.5521` | Yes |
| 4 | `1146` | Kerala | Shivgarh | `0.2341` | `1.6331` | `2.7161` | `1.3984` | Yes |
| 5 | `1123` | Tamil Nadu | Devora | `1.4711` | `0.6456` | `1.4857` | `1.2279` | Yes |
| 6 | `1148` | Kerala | Devganj | `1.4948` | `1.2678` | `0.7211` | `1.1946` | Yes |
| 7 | `1210` | Odisha | Bhaur | `2.1119` | `1.6195` | `-0.8608` | `1.0724` | No (Borderline) |
| 8 | `1125` | Tamil Nadu | Lakpally | `1.7750` | `1.0920` | `0.0490` | `1.0523` | No (Borderline) |
| 9 | `1142` | Kerala | Laknagar | `0.2970` | `0.4562` | `2.2239` | `0.9229` | No (Borderline) |
| 10 | `1167` | Punjab | Ramwada | `1.5425` | `1.2678` | `-0.3687` | `0.8868` | No (Borderline) |

## 2. Decision Guidelines

1. **Separate Wave 1 (Stable) from Wave 2 (Borderline)**: Only districts that stay in the top 10 under all four weight sets (`1123`, `1130`, `1146`, `1148`, `1150`, `1225`) qualify for immediate Wave 1 launch commitment; the four borderline districts (`1210`, `1125`, `1142`, `1167`) require leadership alignment on channel strategy and on-ground retail audits before commitment.
2. **Treat the Rank-10 Cut-Off as Soft**: Because the gap between rank 10 (`0.8868`) and rank 11 (`0.7915`) is only `0.0953`—less than a tenth of the `1.0339` top-10 range—never treat rank 10 as a hard boundary or reject rank 11 permanently without field checks.
3. **Never Recommend on One Indicator Alone**: A district with an extreme z-score on one criterion can still lag badly on another (e.g., `1210` Bhaur has `z_growth = 2.1119` but `z_internet = -0.8608`). Always inspect all three criteria plus the `tier2_mean_income_inr` guardrail (`INR 85,338.1682`) before approving a launch.
4. **Do Not Double-Count Collinear Metrics or Claim Causation**: Exclude `per_capita_income_inr` from weights because its `0.8077` correlation with `internet_users_pct` exceeds `0.70`, and state explicitly that all relationships are correlational (`cause unknown` for any causal link to brand sales).
5. **Factor in Geographic Clustering**: Highlight that `7` of the 10 districts sit in Kerala (`4`) and Tamil Nadu (`3`), while West Bengal, Odisha, and Punjab have only `1` district each, creating supply-chain fragmentation risk if all 5 states are launched at once.

## 3. Guardrails

1. **PII Protection**: Never accept, store, echo, or invent personally identifiable information (names of real individuals, phone numbers, emails, government IDs, or personal financial details).
2. **Source Fidelity**: Quote only numbers present in this grounding pack (or exact arithmetic derived from them) and name the source file; refuse to invent missing district details or external market data.
3. **Synthetic Data & Weight Judgement Disclosure**: Always note that the dataset is synthetic, covers one 2011–2021 census interval of district averages, and relies on management-chosen weights rather than empirical sales history.

# Part C Findings — Tier-2 Launch Shortlist and Caveats

## (a) Top-10 Tier-2 Launch Shortlist

Ranked by the base weighted score (`0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet`, from `outputs/part_c_top10.csv`):

| Rank | `district_id` | District | State | Base Score | Stability Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `1225` | Jainagar | West Bengal | `1.9207` | Stable (all 4 weight sets) |
| 2 | `1130` | Jaigarh | Tamil Nadu | `1.5845` | Stable (all 4 weight sets) |
| 3 | `1150` | Surnagar | Kerala | `1.5521` | Stable (all 4 weight sets) |
| 4 | `1146` | Shivgarh | Kerala | `1.3984` | Stable (all 4 weight sets) |
| 5 | `1123` | Devora | Tamil Nadu | `1.2279` | Stable (all 4 weight sets) |
| 6 | `1148` | Devganj | Kerala | `1.1946` | Stable (all 4 weight sets) |
| 7 | `1210` | Bhaur | Odisha | `1.0724` | Borderline |
| 8 | `1125` | Lakpally | Tamil Nadu | `1.0523` | Borderline |
| 9 | `1142` | Laknagar | Kerala | `0.9229` | Borderline |
| 10 | `1167` | Ramwada | Punjab | `0.8868` | Borderline |

## (b) Stable vs. Borderline Districts and How to Use Them

Under the three alternative weightings (`outputs/part_c_results.txt`), the base shortlist retains `9` of 10 districts under the growth-heavy weights (`overlap_with_base_growth = 9`), `9` of 10 under the literacy-heavy weights (`overlap_with_base_literacy = 9`), and `7` of 10 under the digital-heavy weights (`overlap_with_base_digital = 7`). Exactly **`6` districts are stable in all four weightings** (`stable_in_all_four_count = 6`): **`1123` (Devora), `1130` (Jaigarh), `1146` (Shivgarh), `1148` (Devganj), `1150` (Surnagar), and `1225` (Jainagar)**. The remaining **`4` districts are borderline**: **`1210` (Bhaur), `1125` (Lakpally), `1142` (Laknagar), and `1167` (Ramwada)**—each drops out when weights shift away from its particular strength (for example, `1210` Bhaur and `1167` Ramwada have negative `z_internet` values of `-0.8608` and `-0.3687`, while `1142` Laknagar relies heavily on `z_internet = 2.2239` with modest `z_growth = 0.2970`). Because Part C only proves ranking stability across four weight sets on synthetic census averages, leadership should **prioritise the 6 stable districts first for Wave 1 field validation** (distributor readiness, retail infrastructure, and local demand checks) rather than granting immediate launch or capital approval, while holding the **4 borderline districts as Wave 2 candidates** to be evaluated only after leadership settles whether next year's channel mix favours offline growth or digital acquisition.

## (c) Cut-Off Margin Between Rank 10 and Rank 11

The score gap between the tenth district (`1167` Ramwada at `0.8868`) and the eleventh district (`rank_11_score = 0.7915`) is `0.8868 - 0.7915 = 0.0953`, which is less than one-tenth of the spread across the top ten (`1.9207 - 0.8868 = 1.0339`), meaning the 10-district cut-off is soft and sensitive to minor weight or measurement changes rather than a sharp natural boundary.

## (d) Geographic Spread and Operational Risk

The ten shortlisted districts span **`5` distinct states** (`top10_states_distinct = 5`): Kerala (`4` districts), Tamil Nadu (`3` districts), West Bengal (`1`), Odisha (`1`), and Punjab (`1`). Launching simultaneously across five non-contiguous states—including three single-district footholds in West Bengal, Odisha, and Punjab—creates a clear **supply-chain and go-to-market fragmentation risk**: the brand would absorb fixed costs for regional warehousing, state-level distributor compliance, and vernacular marketing in three states without multi-district cluster volume to amortise those overheads.

## (e) Key Caveats and Limitations

1. **Weights are a judgement, not a finding**: The `0.40 / 0.30 / 0.30` base weighting reflects a strategic preference for population growth over literacy and internet use rather than an empirically proven sales elasticity; different commercial priorities legitimately produce different shortlists.
2. **Correlation is not causation**: High scores on growth, literacy, and internet penetration identify attractive statistical profiles, but the dataset cannot prove that any of these indicators causes higher consumer-brand adoption or repeat purchase.
3. **Data limitations**: Every indicator is a district-level average that hides intra-district urban-rural disparities, population growth reflects only a single 2011–2021 census interval (which may not persist into next year), and all rows are synthetic simulated values rather than real census or point-of-sale data.

# Part B Findings — State-Level View and Indicator Diagnostics

## (a) State Leaders Across the Tier-2 Pool

Across the `12` states represented in the `107`-district Tier-2 pool (`outputs/part_b_results.txt` and `outputs/part_b_state_table.csv`), **Tamil Nadu** leads in both mean population growth (`15.7766%`) and mean literacy (`81.8444%`), while **Kerala** leads in mean internet adoption (`46.9667%`). No single state dominates all three criteria: Kerala's internet penetration exceeds Tamil Nadu's (`33.1392%`) by `46.9667 - 33.1392 = 13.8275` percentage points, yet Kerala ranks sixth in population growth at `10.8830%`—trailing Tamil Nadu by `15.7766 - 10.8830 = 4.8936` percentage points. Meanwhile, Odisha (`13.3074%`) and West Bengal (`12.2599%`) rank second and third in growth despite sitting well below Kerala in internet adoption (`21.3281%` and `29.6111%`), confirming that a multi-criteria shortlist must balance trade-offs across states rather than defaulting to one region.

## (b) Multicollinearity Check and Weighting Decision

Only `1` indicator pair exceeds the `0.70` multicollinearity threshold (`pairs_above_0_70_count = 1` in `outputs/part_b_results.txt`): **`internet_users_pct & per_capita_income_inr`**, with a Pearson correlation of `0.8077` (`outputs/part_b_correlation.csv`). Because the two indicators move together so closely, **`per_capita_income_inr` receives zero weight** in Part C while **`internet_users_pct` is retained**—digital adoption is one of leadership's three core launch criteria and directly measures online customer reach, whereas income can still be monitored as a guardrail (`tier2_mean_income_inr = INR 85,338.1682`). If both indicators were given positive weights, the scoring formula would double-count the same underlying affluence-and-connectivity dimension, artificially inflating the scores of wealthy, high-internet districts while diluting the intended weight of population growth and literacy.

## (c) Nearly Independent Indicators

The indicators closest to statistical independence are **`growth_pct` and `internet_users_pct`** (`r = -0.0237`), followed by **`growth_pct` and `literacy_pct`** (`r = 0.1664`), while `literacy_pct` and `internet_users_pct` show only a moderate positive correlation (`r = 0.4018`, well below `0.70`). Because population growth is essentially uncorrelated with digital adoption and weakly correlated with literacy, each of the three surviving criteria captures a distinct dimension of market potential, allowing the weighted score to combine genuinely separate signals without redundancy.

## (d) Correlation vs. Causation (Lurking Variable)

Although `literacy_pct` and `internet_users_pct` have a positive correlation of `0.4018`, this relationship does not prove that literacy causes internet adoption; a lurking variable such as **state-level public infrastructure investment and household prosperity** can independently drive both better schooling outcomes and stronger telecom/broadband access in the same districts.

## (e) Limitation of District Averages as a Stand-In for Target Shoppers

A district average collapses all residents into a single mean and masks within-district inequality, so a Tier-2 district with moderate average internet adoption (`tier2_mean_internet_pct = 27.3951%`) or income (`INR 85,338.1682`) may hide a dense, affluent urban hub where the brand can succeed—or conversely, a skewed mean driven by a tiny wealthy enclave may overstate the true size of the reachable consumer base.

# Chart Specifications and Dashboard Design

No chart images are committed. Each specification below defines the visual design and includes the exact underlying values copied from `outputs/`.

## Chart 1 — Top-10 Tier-2 Shortlist: Launch Score and Stability Tier

- **Question answered**: Which ten Tier-2 districts score highest under the base weights, which six remain safe under every reasonable weighting, and how thin is the cut-off margin above rank 11?
- **Chart type and justifying rule**: **Horizontal bar chart** — justified by the **comparison** rule for ranking discrete named categories (10 districts) by a single quantitative score, with a vertical dashed reference line at `rank_11_score = 0.7915`.
- **Axes and units**: X-axis = Base composite launch score (dimensionless weighted z-score); Y-axis = District label (`district_id` — District, State), sorted descending from rank 1 (`1.9207`) to rank 10 (`0.8868`).
- **Baseline and lie factor**: X-axis baseline starts strictly at **zero (`0.0000`)**, which also marks the Tier-2 pool average. Starting at zero keeps bar lengths proportional to score magnitudes (lie factor = `1.0`); truncating the axis at `0.70` would visually exaggerate the modest `0.0953` gap between rank 10 (`0.8868`) and rank 11 (`0.7915`).
- **Colour usage**: Colour-blind-friendly Okabe-Ito categorical hues — **deep blue (`#0072B2`)** for the 6 Stable districts (Wave 1) and **muted orange (`#E69F00`)** for the 4 Borderline districts (Wave 2), with a neutral dark grey (`#555555`) dashed reference line for rank 11. Hue encodes category only; no rainbow palette is used.

### Table of Values (`outputs/part_c_top10.csv` & `outputs/part_c_results.txt`)

| Rank | `district_id` | State | District | `z_growth` | `z_literacy` | `z_internet` | `score` | Stability Tier |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `1225` | West Bengal | Jainagar | `2.3349` | `2.1200` | `1.1693` | `1.9207` | Stable |
| 2 | `1130` | Tamil Nadu | Jaigarh | `2.4970` | `1.3896` | `0.5629` | `1.5845` | Stable |
| 3 | `1150` | Kerala | Surnagar | `1.4684` | `1.1326` | `2.0833` | `1.5521` | Stable |
| 4 | `1146` | Kerala | Shivgarh | `0.2341` | `1.6331` | `2.7161` | `1.3984` | Stable |
| 5 | `1123` | Tamil Nadu | Devora | `1.4711` | `0.6456` | `1.4857` | `1.2279` | Stable |
| 6 | `1148` | Kerala | Devganj | `1.4948` | `1.2678` | `0.7211` | `1.1946` | Stable |
| 7 | `1210` | Odisha | Bhaur | `2.1119` | `1.6195` | `-0.8608` | `1.0724` | Borderline |
| 8 | `1125` | Tamil Nadu | Lakpally | `1.7750` | `1.0920` | `0.0490` | `1.0523` | Borderline |
| 9 | `1142` | Kerala | Laknagar | `0.2970` | `0.4562` | `2.2239` | `0.9229` | Borderline |
| 10 | `1167` | Punjab | Ramwada | `1.5425` | `1.2678` | `-0.3687` | `0.8868` | Borderline |

*(Reference line: `rank_11_score = 0.7915` from `outputs/part_c_results.txt`.)*

---

## Chart 2 — State-Level Tier-2 Trade-Off: Population Growth vs. Internet Adoption

- **Question answered**: How do the 12 Tier-2 states compare on population growth versus digital adoption, and does any single state dominate all three criteria?
- **Chart type and justifying rule**: **Scatter plot** — justified by the **relationship** rule for showing how two continuous state-level means co-vary across 12 states, with point labels for every state and dashed reference lines at the Tier-2 pool means (`x = 27.3951%`, `y = 11.3003%`).
- **Axes and units**: X-axis = State mean internet adoption (`%` of population); Y-axis = State mean 2011–2021 population growth (`%`).
- **Baseline and lie factor**: Both axes start at **zero (`0.0000%`)** so distances from the origin reflect true ratios and the lie factor remains `1.0` (avoiding visual distortion that would make Bihar's `9.7468%` growth look near zero compared with Tamil Nadu's `15.7766%`).
- **Colour usage**: Single-hue sequential **blue-teal saturation scale** (colour-blind-friendly, light = `70.6889%` Rajasthan to dark = `81.8444%` Tamil Nadu) encoding the ordered magnitude of `mean_literacy_pct`; no rainbow palette.

### Table of Values (`outputs/part_b_state_table.csv`)

| State | `districts` | `mean_growth_pct` | `mean_literacy_pct` | `mean_internet_pct` |
| :--- | :--- | :--- | :--- | :--- |
| Tamil Nadu | `9` | `15.7766` | `81.8444` | `33.1392` |
| Odisha | `9` | `13.3074` | `76.6111` | `21.3281` |
| West Bengal | `9` | `12.2599` | `76.3333` | `29.6111` |
| Madhya Pradesh | `8` | `11.7846` | `73.1000` | `20.8625` |
| Rajasthan | `9` | `11.0295` | `70.6889` | `18.9556` |
| Kerala | `9` | `10.8830` | `81.6444` | `46.9667` |
| Punjab | `9` | `10.7597` | `73.3111` | `32.7562` |
| Gujarat | `9` | `10.4663` | `73.8333` | `30.2111` |
| Uttar Pradesh | `9` | `9.9677` | `76.0778` | `23.3111` |
| Karnataka | `9` | `9.9246` | `74.8778` | `26.2778` |
| Maharashtra | `9` | `9.7517` | `73.5667` | `29.1066` |
| Bihar | `9` | `9.7468` | `74.1667` | `15.4889` |

---

## Chart 3 — Tier-2 Indicator Correlation Matrix (Multicollinearity Diagnostic)

- **Question answered**: Which candidate indicators overlap above the `0.70` multicollinearity warning threshold and should not both be weighted?
- **Chart type and justifying rule**: **Annotated correlation heatmap** — justified by the **relationship** rule for displaying pairwise linear associations across all four candidate indicators simultaneously.
- **Axes and units**: X-axis and Y-axis = Candidate indicators (`growth_pct`, `literacy_pct`, `internet_users_pct`, `per_capita_income_inr`); cell annotations = Pearson correlation coefficient `r` (dimensionless, ranging from `-1.0000` to `+1.0000`).
- **Baseline and lie factor**: Colour scale is symmetrically centred at **zero (`0.0000`)** with fixed bounds at `-1.0` and `+1.0`. Anchoring the midpoint at zero and locking the full theoretical range prevents modest correlations (such as `0.4018`) from appearing artificially saturated, keeping the lie factor at `1.0`.
- **Colour usage**: Colour-blind-friendly **diverging blue–white–vermilion palette** (saturation encodes absolute correlation strength from `0.0` outward; hue separates negative from positive), with a thick dark outline highlighting the single off-diagonal pair above `0.70` (`internet_users_pct & per_capita_income_inr = 0.8077`); no rainbow palette.

### Table of Values (`outputs/part_b_correlation.csv`)

| `indicator` | `growth_pct` | `literacy_pct` | `internet_users_pct` | `per_capita_income_inr` |
| :--- | :--- | :--- | :--- | :--- |
| `growth_pct` | `1.0000` | `0.1664` | `-0.0237` | `0.0356` |
| `literacy_pct` | `0.1664` | `1.0000` | `0.4018` | `0.3111` |
| `internet_users_pct` | `-0.0237` | `0.4018` | `1.0000` | `0.8077` |
| `per_capita_income_inr` | `0.0356` | `0.3111` | `0.8077` | `1.0000` |

---

## Dashboard Layout and Interactivity

The three charts sit in a **tiled layout** (not floating, so panels resize cleanly without overlapping labels): Chart 1 occupies the full left half as the primary decision view, while Chart 2 (top right) and Chart 3 (bottom right) stack on the right half as diagnostic context. **Chart 2 (the state-level scatter plot) acts as the interactive cross-filter** for Chart 1—clicking any state in Chart 2 highlights or filters its shortlisted districts in Chart 1 while keeping Chart 3 fixed as the global Tier-2 correlation reference. At the top of the dashboard, the reader receives a **Stability Tier filter** (`All Top 10`, `Stable Only (6)`, `Borderline Only (4)`) so leadership can immediately isolate the six Wave 1 commitments from the four weight-sensitive candidates.

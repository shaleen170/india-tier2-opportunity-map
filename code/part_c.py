import sys
sys.path.insert(0, ".")

import os
from helpers import count_distinct, fmt
from part_a import load_and_clean


def run_part_c():
    """Score Tier-2 districts using z-scores and run weight sensitivity checks."""
    _, _, tier2 = load_and_clean()
    df = tier2.copy()

    # C.1 Standardise the three surviving criteria (pandas std() with default ddof=1)
    df["z_growth"] = (df["growth_pct"] - df["growth_pct"].mean()) / df["growth_pct"].std()
    df["z_literacy"] = (df["literacy_pct"] - df["literacy_pct"].mean()) / df["literacy_pct"].std()
    df["z_internet"] = (df["internet_users_pct"] - df["internet_users_pct"].mean()) / df["internet_users_pct"].std()

    # Base weighted score
    df["score"] = 0.40 * df["z_growth"] + 0.30 * df["z_literacy"] + 0.30 * df["z_internet"]
    base_sorted = df.sort_values(by="score", ascending=False)

    top10_cols = ["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]
    top10 = base_sorted[top10_cols].head(10).copy()
    base_top10_ids = set(top10["district_id"].tolist())

    # C.2 Alternative weight sets
    alt_weights = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50),
    }

    alt_top10_sets = {}
    overlaps = {}
    for name, (wg, wl, wi) in alt_weights.items():
        alt_score = wg * df["z_growth"] + wl * df["z_literacy"] + wi * df["z_internet"]
        alt_top10 = df.assign(alt_score=alt_score).sort_values(by="alt_score", ascending=False).head(10)
        alt_ids = set(alt_top10["district_id"].tolist())
        alt_top10_sets[name] = alt_ids
        overlaps[name] = int(len(base_top10_ids & alt_ids))

    stable_ids = sorted(
        base_top10_ids
        & alt_top10_sets["growth"]
        & alt_top10_sets["literacy"]
        & alt_top10_sets["digital"]
    )
    stable_in_all_four_count = int(len(stable_ids))
    stable_in_all_four_ids = "; ".join(str(int(x)) for x in stable_ids) if stable_ids else "none"

    top10_states_distinct = count_distinct(top10["state"])

    results = [
        ("rank_1_district_id", int(base_sorted.iloc[0]["district_id"])),
        ("rank_1_score", float(base_sorted.iloc[0]["score"])),
        ("rank_2_district_id", int(base_sorted.iloc[1]["district_id"])),
        ("rank_2_score", float(base_sorted.iloc[1]["score"])),
        ("rank_3_district_id", int(base_sorted.iloc[2]["district_id"])),
        ("rank_3_score", float(base_sorted.iloc[2]["score"])),
        ("rank_10_district_id", int(base_sorted.iloc[9]["district_id"])),
        ("rank_10_score", float(base_sorted.iloc[9]["score"])),
        ("rank_11_score", float(base_sorted.iloc[10]["score"])),
        ("overlap_with_base_growth", overlaps["growth"]),
        ("overlap_with_base_literacy", overlaps["literacy"]),
        ("overlap_with_base_digital", overlaps["digital"]),
        ("stable_in_all_four_count", stable_in_all_four_count),
        ("stable_in_all_four_ids", stable_in_all_four_ids),
        ("top10_states_distinct", top10_states_distinct),
    ]

    return results, top10, base_sorted


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    results, top10, _ = run_part_c()

    top10.to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")

    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")

    print("Wrote outputs/part_c_top10.csv and outputs/part_c_results.txt")

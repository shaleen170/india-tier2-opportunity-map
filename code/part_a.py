import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def standardise_state(val):
    """Strip spaces, lower-case, map known synonyms, and title-case the rest."""
    cleaned = str(val).strip().lower()
    synonyms = {
        "m.p.": "Madhya Pradesh",
        "u.p.": "Uttar Pradesh",
        "tamilnadu": "Tamil Nadu",
        "w. bengal": "West Bengal",
    }
    if cleaned in synonyms:
        return synonyms[cleaned]
    return cleaned.title()


def load_and_clean():
    """Load raw CSVs, apply pinned Part A cleaning rules, and return results, fingerprint, and Tier-2 pool."""
    demo_raw = load_csv("data/demographics_raw.csv")
    econ_raw = load_csv("data/digital_economy_raw.csv")

    fingerprint = [
        ("demographics_raw.csv rows", int(len(demo_raw))),
        ("digital_economy_raw.csv rows", int(len(econ_raw))),
        ("sum of population_2011", int(demo_raw["population_2011"].sum())),
        ("sum of per_capita_income_inr", int(econ_raw["per_capita_income_inr"].sum())),
    ]

    # Rule 1: Drop exact duplicate rows from demographics (keep first)
    raw_demographic_rows = int(len(demo_raw))
    demo = drop_exact_duplicates(demo_raw).copy()
    demographic_rows_after_dedupe = int(len(demo))
    duplicate_rows = raw_demographic_rows - demographic_rows_after_dedupe

    # Rule 2: Count defects after dedupe and before any replacement
    distinct_state_spellings_before = count_distinct(demo["state"])
    impossible_literacy = int((demo["literacy_pct"] > 100).sum())
    zero_population_2021 = int((demo["population_2021"] == 0).sum())

    econ = econ_raw.copy()
    blank_internet = int(econ["internet_users_pct"].isna().sum())
    blank_smartphone = int(econ["smartphone_users_pct"].isna().sum())

    # Rule 3: Standardise state spellings
    demo["state"] = demo["state"].map(standardise_state)
    distinct_state_after = count_distinct(demo["state"])

    # Rule 4: Replace impossible literacy (> 100) with median of valid (<= 100) values
    median_valid_literacy = float(demo.loc[demo["literacy_pct"] <= 100, "literacy_pct"].median())
    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = median_valid_literacy

    # Rule 5: Fill blank digital indicators with means computed over full economy table before join
    mean_internet_observed = float(econ["internet_users_pct"].mean())
    mean_smartphone_observed = float(econ["smartphone_users_pct"].mean())
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_internet_observed)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smartphone_observed)

    # Rule 6: Inner join on district_id
    economy_rows = int(len(econ))
    merged = pd.merge(demo, econ, on="district_id", how="inner")
    inner_merge_rows = int(len(merged))
    economy_only_rows = economy_rows - inner_merge_rows

    # Rule 7: Drop joined rows with population_2021 == 0
    merged = merged[merged["population_2021"] > 0].copy()
    rows_after_dropping_zero_population = int(len(merged))

    # Rule 8: Derived column growth_pct
    merged["growth_pct"] = (
        (merged["population_2021"] - merged["population_2011"]) / merged["population_2011"] * 100.0
    )

    districts_Tier_1 = int((merged["city_tier"] == "Tier-1").sum())
    districts_Tier_2 = int((merged["city_tier"] == "Tier-2").sum())
    districts_Tier_3 = int((merged["city_tier"] == "Tier-3").sum())

    # Rule 9: Tier-2 pool
    tier2 = merged[merged["city_tier"] == "Tier-2"].copy()
    tier2_mean_growth_pct = float(tier2["growth_pct"].mean())
    tier2_mean_literacy_pct = float(tier2["literacy_pct"].mean())
    tier2_mean_internet_pct = float(tier2["internet_users_pct"].mean())
    tier2_mean_income_inr = float(tier2["per_capita_income_inr"].mean())

    results = [
        ("raw_demographic_rows", raw_demographic_rows),
        ("duplicate_rows", duplicate_rows),
        ("demographic_rows_after_dedupe", demographic_rows_after_dedupe),
        ("distinct_state_spellings_before", distinct_state_spellings_before),
        ("distinct_state_after", distinct_state_after),
        ("impossible_literacy", impossible_literacy),
        ("zero_population_2021", zero_population_2021),
        ("median_valid_literacy", median_valid_literacy),
        ("blank_internet", blank_internet),
        ("blank_smartphone", blank_smartphone),
        ("mean_internet_observed", mean_internet_observed),
        ("mean_smartphone_observed", mean_smartphone_observed),
        ("economy_rows", economy_rows),
        ("inner_merge_rows", inner_merge_rows),
        ("economy_only_rows", economy_only_rows),
        ("rows_after_dropping_zero_population", rows_after_dropping_zero_population),
        ("districts_Tier_1", districts_Tier_1),
        ("districts_Tier_2", districts_Tier_2),
        ("districts_Tier_3", districts_Tier_3),
        ("tier2_mean_growth_pct", tier2_mean_growth_pct),
        ("tier2_mean_literacy_pct", tier2_mean_literacy_pct),
        ("tier2_mean_internet_pct", tier2_mean_internet_pct),
        ("tier2_mean_income_inr", tier2_mean_income_inr),
    ]

    return results, fingerprint, tier2


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    results, fingerprint, _ = load_and_clean()

    with open("outputs/fingerprint.txt", "w", encoding="utf-8") as f:
        for k, v in fingerprint:
            f.write(f"{k} = {fmt(v)}\n")

    with open("outputs/part_a_results.txt", "w", encoding="utf-8") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")

    print("Wrote outputs/fingerprint.txt and outputs/part_a_results.txt")

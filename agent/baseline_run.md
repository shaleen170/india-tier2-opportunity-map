# Baseline Run (No Specification, No Grounding Pack)

- **Assistant**: Gemini (fresh isolated session, no specification, no grounding pack)
- **Date**: 2026-12-20

## User Message (Exact)

Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Assistant Reply (Verbatim)

I can’t shortlist ten specific Tier-2 districts or identify which ones hold up under any reasonable weighting without the context behind the question—specifically:

1. **The brand and category** (product type, price tier, online vs. offline format, and any target-customer profile).
2. **The candidate dataset / metrics** for the Tier-2 districts (e.g., income/affluence, population/density, category demand, retail/logistics readiness, competition, cost/CAC), plus the country or market scope if not India.
3. **Any hard constraints or exclusions** (existing Tier-1/Tier-2 presence, minimum store/warehouse thresholds, regulatory or language requirements, or budget limits).
4. **The baseline scoring method**, if one is already defined (criteria, normalization method, and default weights).

### How we can determine the “safe” districts once you share the data
If you paste the district table (or describe the criteria and metrics), I can:
- Rank the top 10 Tier-2 districts using a clear baseline weighting.
- Run a **weight sensitivity / robustness check** (e.g., varying weights across plausible ranges or stress-testing extreme scenarios such as demand-heavy, affordability-heavy, and logistics-heavy) to see which districts stay in the top 10 across *all* or *nearly all* reasonable weightings.
- Flag any **borderline districts** whose inclusion depends heavily on a single metric or assumption, along with the exact weighting shift that drops them out.

Share the brand context and the district data (or tell me if you want a generic illustrative Tier-2 shortlist for a specific industry in India, like D2C beauty, QSR, EVs, or apparel), and I’ll run through it right away.

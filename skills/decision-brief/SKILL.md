---
name: decision-brief
description: Evaluate non-trivial business, product, pricing, vendor, hardware, positioning, or architecture choices with real trade-offs (e.g., "X vs Y", "should I switch/buy/build", "which option is better"). Skip for trivial code choices, simple lookups, or routine bug fixes.
---

# Decision Brief (Fast, Live-Verified Trade-Off Calls)

Turn open-ended "which should I pick?" threads into one clear, live-verified recommendation without dozens of turns of hedged prose.

## 1. Classify the Door First

- **Two-way door** (cheap and fast to reverse): verify live facts, compare the top 2–3 contenders, make one call.
- **One-way door** (hard or costly to undo — incorporation, pricing/payment migration, hardware buy, public positioning, architectural lock-in): run the full check plus an adversarial second opinion before presenting.

## 2. Verify Live & Surface Dealbreakers Early

- **Never decide from stale memory:** Check current live pricing, terms, quotas, and real user complaints (`demand-research` or web search) on the day of the call. Label anything unverified as an estimate or `DATA_GAP`.
- **Pull binding constraints into turn 1:** Region/tax/payout friction, total 12-month cost, solo maintenance burden, lock-in, and hard compatibility limits.
- **Cut to 2–3 real contenders:** Drop obvious non-starters immediately (one short line if worth noting why) instead of padding with 6 options.

## 3. Stress-Test One-Way Doors

Before presenting a one-way door recommendation, run a fresh-context counter-argument on an independent model with one job: try to break the pick and surface missed failure modes or hidden costs. Keep only real surviving risks.

## 4. Present Visually at Operator Altitude

- **Visual matrix first:** Put the 2–3 contenders on identical columns (real cost, biggest upside, main dealbreaker, reversibility) as a rendered visual or tight table instead of paragraphs of pros and cons.
- **Lead with the call:**
  1. **Pick:** One clear recommendation — never fence-sit.
  2. **Accepted downside:** The #1 trade-off you're consciously taking.
  3. **Flip condition:** The exact fact or priority shift that flips the call to #2.
  4. **Next move:** Concrete immediate step once approved.

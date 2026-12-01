# Manual acceptance tests

Restore original inputs after each test. These are proposed manual Excel tests, not claims of executed interactive tests.

| Test | Change | Expected |
|---|---|---|
| Baseline | Original inputs | QA PASS; Outsource heavy ranked first |
| Bad allocation | Hybrid Atlas share 60% → 50%, leave Cedar 40% | QA FAIL; no recommendation |
| Invalid score weights | Quality weight 30% → 40% | QA FAIL |
| Internal capacity stress | FTE ceiling 35 → 10 | In-house fails full fulfillment |
| Provider quality shock | Atlas on-time 96.5% → 90% | Atlas ineligible; affected strategies fail risk gate |
| Concentration stress | Review Vendor exit | 100% single vendor, FAIL risk gate |
| Price shock | Review Vendor inflation | Cost rises above control; operational feasibility unchanged |
| Low-price alternative | Review Low-price vendor | Lower cost but FAIL service and risk gates |
| Baseline savings tie-out | Compare in-house and outsource-heavy totals | Economic savings $180,770.50 |
| Sensitivity monotonicity | Increase hybrid price multiplier | Savings fall with unchanged volume |
| No feasible strategy | Set target on-time 100% | No feasible strategy; dashboard numeric KPIs zero |
| Excel recalculation | Change one valid assumption | Linked results recalculate with no formula errors |

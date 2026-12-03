# Vendor & Scaled Operations Decision Lab

[Operations Management Portfolio — featured projects](https://github.com/StiliIlist/vendor-scaled-operations-lab-Select-Public./blob/main/PORTFOLIO.md)

**Project type:** Independent decision-support model; synthetic data.

**Quick review:** [Excel workbook](Vendor_Scaled_Operations_Lab.xlsx) · [Baseline scenarios](baseline-results.csv) · [Acceptance tests](TEST_PLAN.md)


**Author:** Stilian Gorici | Independent operations management portfolio project

A macro-free Excel decision-support model for a fictional home-services marketplace. It demonstrates make-or-buy analysis, vendor selection, commercial negotiation, capacity planning, performance governance, and program implementation. All inputs are synthetic; this is not Thumbtack data, an internal company model, or a claim about prior employment results.

## Management case brief
**Situation / task:** Minimize modeled economic cost subject to service, eligibility and concentration gates.

**Analysis / solution:** Seven scenarios compare cost, PV cost, on-time performance, rework and risk.

**Recommendation / illustrative result:** Outsource-heavy yields $180,770.50 modeled savings versus in-house; reject the cheaper low-price vendor because risk and service gates fail.

**Validation and lessons:** CSV QA verifies arithmetic and rank, not independent Excel recalculation or real supplier results.

[Continuous improvement history](IMPROVEMENT_LOG.md)

## Executive decision
At the supplied illustrative assumptions, a 90% outsourced / 10% internal strategy with two eligible vendors has the lowest discounted economic cost among feasible base strategies. It serves 152,189 annual cases, costs $2,640,249, and saves $180,771 (6.4%) against the in-house control on an economic-cost basis. Expected on-time delivery is 97.26%; expected rework is 2.19%. Discounted economic savings are $169,288. These figures are simulation outputs, not realized savings. The 55% hybrid alternative costs $2,716,557, giving a lower-outsourcing option for a phased pilot.

## Download and publication status
[Download the interactive Excel workbook](Vendor_Scaled_Operations_Lab.xlsx). The workbook, baseline results and acceptance test plan are published. Excel desktop or Excel Online is required to edit assumptions and recalculate results; GitHub is a file host, not an Excel calculation engine. The dashboard preview is available below.

## Open and use
1. Download `Vendor_Scaled_Operations_Lab.xlsx` and open in Excel desktop or Excel Online with automatic calculation.
2. Review **Read Me**, then change yellow input cells in Assumptions, Vendor Scorecard and Scenarios.
3. Check QA. If FAIL, correct inputs before relying on the recommendation.
4. Review capacity, monthly economics, commercial model and sensitivity. Review the governance plan before executing.
5. Restore the supplied assumptions to reproduce baseline outputs.

## Workbook architecture
| Sheet | Purpose |
|---|---|
| Dashboard | Executive recommendation and scenario results |
| Assumptions | Editable demand, cost, performance, staffing and risk assumptions |
| Scenarios | Seven editable alternatives |
| Capacity | 84 scenario-month rows: demand, FTE, vendor allocations, fulfillment, quality |
| Vendor Scorecard | Weighted vendor assessment, eligibility gates |
| Monthly Economics | Labor, platform, fees, quality, service-impact, transition, discounted cost |
| Commercial Model | Annual totals, risk/service gates and comparable-strategy ranking |
| Sensitivity | Negotiation matrix and hybrid break-even vendor price |
| Governance | Phased rollout, owners, service review, corrective action and replacement |
| QA | Ten formula-driven checks and overall integrity gate |
| Read Me | Competency mapping, usage and limitations |

## Modeling methodology
- Demand = baseline × scenario multiplier × (1 + monthly growth)^(month−1).
- Internal staffing = ceiling(internal demand / productive monthly cases per FTE), capped by available FTE.
- Vendor volumes = planned allocation limited by capacity. No automatic overflow or backlog.
- Expected on-time and rework = volume-weighted provider rates, including internal delivery.
- Economic cost = loaded labor + retained platform + vendor fees + rework + late impact + unserved impact + transition cost.
- Present value discounts each month at the annual discount rate. Transition costs are modeled in month 1.
- Vendor eligibility requires composite score, SLA, rework and risk gates. Feasibility also requires full fulfillment, blended service and concentration gates.
- Only baseline-demand, baseline-price feasible strategies are ranked by present value. Demand surge and vendor inflation are diagnostic scenarios.
- Sensitivity varies hybrid vendor pricing and the economic impact of unserved cases at fixed volumes; it is not an optimized allocation or forecast.

## Red-team results
The cheapest low-price strategy is rejected for poor service and vendor eligibility. The single-vendor exit scenario is rejected for concentration risk. The vendor price shock remains operationally feasible but exceeds control economic cost. The recommended high-outsourcing strategy is conditional on valid inputs and vendor capacity; conduct a phased pilot and validate assumptions before committing.

## Nine competency areas
Make/buy, negotiations, measurable vendor KPIs, vendor replacement, quality/CAPA, executive recommendations, multi-provider management, practical Agile or Waterfall methods, and implementation and risk governance.

## Limits
Deterministic expected-value model, not actual marketplace telemetry or enterprise BPO proof. No stochastic queueing, correlated vendor outages, automatic rerouting, backlog, tax/revenue model, or legal contracting advice. The late and unserved impacts are economic proxies, not necessarily cash expenses. Cash cost includes modeled remediation. No claim that vendor score weights or targets are industry standards. Fixed 12-month horizon and four illustrative providers. Workbook formulas were evaluated in the authoring environment; independent Excel compatibility/user acceptance testing is recommended.

## Validation
Baseline QA: 10/10 checks passed in the authoring environment. See [baseline results](baseline-results.csv) and [manual acceptance tests](TEST_PLAN.md). The workbook is the source of truth after input changes.


## Reviewer guide and worked example

![Executive dashboard preview](dashboard-preview%283%29.png)

**Decision question:** Which comparable operating mix minimizes economic cost while meeting service and risk constraints?

Example: the baseline in-house economic cost of $2,821,019.86 minus the feasible outsource-heavy cost of $2,640,249.36 equals $180,770.50 (6.41%). This is a modeled economic saving, not a realized cash saving. Concentration is measured within outsourced volume, not all cases. Review the [acceptance tests](TEST_PLAN.md) for input perturbations; interactive Excel execution has not been independently verified.

### File map
- `Vendor_Scaled_Operations_Lab.xlsx`: editable model, assumptions, decision gates and QA.
- `baseline-results.csv`: baseline scenario output snapshot, not live calculation.
- `dashboard-preview(3).png`: illustrative dashboard screenshot.
- `TEST_PLAN.md`: proposed manual tests and expected behavior.
- `PORTFOLIO.md`: curated project navigation.
- `.gitignore`: excludes temporary spreadsheet files.

## Continuous improvement update
[Baseline reconciliation script](validate_baseline.py) and [automated model QA](.github/workflows/model-qa.yml) added. Snapshot arithmetic was independently reconciled; workbook recalculation remains unverified.

## Continuous improvement history
[Improvement log](IMPROVEMENT_LOG.md) — dated changes, scoped QA evidence, unresolved defects and next actions.

## Economic cost stress test
[Cost headroom model](cost_headroom.py) tests 0–10% increases in total modeled outsource-heavy economic cost, holding service and risk gates fixed. Headroom is $180,770.50, or 6.85% of candidate economic cost. This is not a vendor-price elasticity. Run `python cost_headroom.py`; the automated workflow executes the checks.

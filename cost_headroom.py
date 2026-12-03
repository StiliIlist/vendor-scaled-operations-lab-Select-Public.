import csv
from pathlib import Path
from math import isclose
root=Path(__file__).parent
with (root/"baseline-results.csv").open() as f: rows={r["Scenario"]:r for r in csv.DictReader(f)}
control=float(rows["In-house"]["Economic cost"])
candidate=float(rows["Outsource heavy"]["Economic cost"])
# Additional total economic cost, not a vendor price increase.
headroom=control-candidate
rate=headroom/candidate
assert isclose(headroom,180770.5,abs_tol=.01)
assert rows["Low-price vendor"]["Feasible?"]=="NO"
assert rows["Vendor exit"]["Feasible?"]=="NO"
assert float(rows["Vendor inflation"]["Economic cost"])>control
print(f"Outsource-heavy economic cost headroom: {headroom:.2f}; {rate:.4%} of modeled candidate total cost")
for uplift in (0,.025,.05,.075,.10):
    cost=candidate*(1+uplift)
    print(f"{uplift:.1%}: cost={cost:.2f}, savings={control-cost:.2f}")
print("This sensitivity holds service/risk gates fixed; not a vendor fee elasticity or Excel recalculation.")

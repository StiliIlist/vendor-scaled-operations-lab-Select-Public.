import csv, math
from pathlib import Path
with (Path(__file__).parent / "baseline-results.csv").open(newline="") as f:
    rows=list(csv.DictReader(f))
assert len(rows)==7
control=next(r for r in rows if r["Scenario"]=="In-house")
for r in rows:
    assert math.isclose(float(r["Served"])/float(r["Demand"]),float(r["Fill rate"]),abs_tol=1e-9)
    assert math.isclose(float(r["Economic cost"])/float(r["Demand"]),float(r["Cost / demand"]),abs_tol=1e-8)
    if r["Savings vs control"]:
        assert math.isclose(float(control["Economic cost"])-float(r["Economic cost"]),float(r["Savings vs control"]),abs_tol=1e-6)
ranked=sorted((r for r in rows if int(r["Rank feasible"])>0),key=lambda r:int(r["Rank feasible"]))
assert [r["Scenario"] for r in ranked]==["Outsource heavy","Hybrid balanced","In-house"]
assert all(r["Feasible?"]=="YES" for r in ranked)
assert [float(r["PV cost"]) for r in ranked]==sorted(float(r["PV cost"]) for r in ranked)
assert all(r["Feasible?"]=="NO" for r in rows if r["Scenario"] in ("Vendor exit","Low-price vendor"))
print("Baseline CSV reconciliation passed; Excel recalculation is a separate test.")

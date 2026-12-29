#!/usr/bin/env python3
"""Read-only, conditional twin examples and dated researcher diagnostics.

No engine or archived witness is modified. These are forward evaluations at
explicitly chosen sample times, not new solver results or historical assertions.
"""
import csv, gzip, json, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))
from reproduce import BODIES, REF_SEED, chart_rows, alignment, lunar_details, write_csv, birth_summary
from variable_phase import FreePhase
from phase_model import SY
from native_model import Native, jdn, EPOCH, date, sunrise_v
from vj import S, M, lon
import numpy as np

OUT = ROOT / "engine" / "derived"
archive = ROOT / "engine" / "constraint_rerun_witnesses.jsonl.gz"
raw = json.loads((ROOT / "engine/constraint_rerun_results.json").read_text())
ref = next(g["example"] for g in raw["groups"] if tuple(g["example"]["seed"]) == REF_SEED and g["example"]["tier"] == "nominal_years" and g["example"]["mode"] == "completed")
seeds = {}
with gzip.open(archive, "rt") as f:
    for line in f:
        r = json.loads(line)
        if r["tier"] == "nominal_years":
            seeds.setdefault(tuple(r["seed"]), r)
        if len(seeds) == 17:
            break
assert len(seeds) == 17

def twins(r, dataset):
    s, sg, anchor = r["seed"]
    seed = ":".join(map(str, r["seed"]))
    m = FreePhase("table", sg, anchor, s, r["epsilon"])
    Y, A = r["local"][0], r["local"][-1]
    # These age conventions mirror constraint_rerun.age. A twin's completed
    # age is 13, or 12 completed years in the running-thirteenth-year branch.
    arrival = Y + r["arrival_ages"][0] * 366
    for i, age in zip((0, 3, 4), r["arrival_ages"]):
        assert abs((arrival-r["local"][i])/366-age) < 1e-7
    a = 13 if r["mode"] == "completed" else 12
    lo = max(A, arrival-(a+1)*SY)
    hi = arrival-a*366
    if hi <= lo + 1/60:
        raise ValueError(f"Empty illustrative twin-age slice {dataset} {seed}")
    # A midpoint is a display convention. Two sample evaluations separated
    # by one ghati (24 minutes), not a claim about the duration of the delivery.
    mid = (lo+hi)/2
    for person, t in zip(("Nakula", "Sahadeva"), (mid-1/120, mid+1/120)):
        assert lo < t < hi and t>A
        assert a*366 <= arrival-t <= (a+1)*SY
        hours, asc, _, _ = m.loc(t)
        v = {g: float(m.graha(t,g)) for g in BODIES}
        v["Lagna"] = float(asc)
        vs, vm = float(lon(t-r["VJ_origin"], S)), float(lon(t-r["VJ_origin"], M))
        summary = dict(dataset=dataset, seed=seed, person=person, relative_day=t-Y,
            local_apparent_hours=float(hours), SS_Moon_deg=v["Moon"],
            SS_Moon_nakshatra=alignment(v["Moon"])["nakshatra"], SS_Moon_pada=alignment(v["Moon"])["pada"],
            VJ_Sun_deg=vs, VJ_Moon_deg=vm, VJ_Moon_nakshatra=alignment(vm)["nakshatra"],
            VJ_tithi=lunar_details(vs,vm)["tithi"], VJ_paksha=lunar_details(vs,vm)["paksha"],
            **lunar_details(v["Sun"],v["Moon"]), lagna_deg=v["Lagna"],lagna_rashi=alignment(v["Lagna"])["rashi"],
            age_mode=r["mode"], arrival_relative_day=arrival-Y, sample_age_years_366=(arrival-t)/366,
            age_slice_min_day=lo-Y, age_slice_max_day=hi-Y, sample_spacing_minutes=24,
            status="Illustrative only; fixed-arrival age slice, midpoint ±12 minutes; no natal time attested")
        yield summary, [dict(dataset=dataset, **x) for x in chart_rows(person, seed, "illustrative_twin_age_sample", t-Y, float(hours),v)]

summaries, charts = [], []
for label, r in [("reference", ref), *[("nominal", r) for r in seeds.values()]]:
    for summary, rows in twins(r,label):
        summaries.append(summary)
        charts.extend(rows)
write_csv("illustrative_twin_alignments.csv", charts)
write_csv("illustrative_twin_summaries.csv", summaries)

# The dates are independent forward diagnostic coordinates only. Calendar
# assumption is explicitly proleptic Julian (a source label need not be Julian).
m = Native("table",1)
records=[]
for who, year, month, day in [("Raman",3228,7,20),("Fagan",3251,7,4),("Bansal",3228,7,21),("Gyananand",3227,7,21)]:
    d = int(jdn(1-year,month,day)-EPOCH)
    t = float(m.solar_event(np.array([d]))[0])
    hr,asc,_,_ = m.loc(t)
    v = {g: float(m.graha(t,g)) for g in BODIES}
    v["Lagna"]=float(asc)
    info=dict(researcher=who, date=date(d), calendar="Proleptic Julian assumption", local_apparent_hours=float(hr),
        weekday_before_sunrise=("Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday")[sunrise_v(d)],
        moon_nakshatra=alignment(v["Moon"])["nakshatra"], lagna_rashi=alignment(v["Lagna"])["rashi"],
        **lunar_details(v["Sun"],v["Moon"]), **{k+"_deg": x for k,x in v.items()})
    records.append(info)
write_csv("researcher_date_diagnostics.csv",records)
print(f"{len(summaries)} explicitly illustrative twin charts ({len(charts)} placements); {len(records)} dated forward diagnostics")

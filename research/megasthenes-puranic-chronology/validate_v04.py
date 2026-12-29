"""R04 source-local diagnostics. Python stdlib only; no fit to Greek counts."""
import csv, hashlib, itertools, json, logging
from pathlib import Path
ROOT = Path(__file__).resolve().parent
logging.basicConfig(level=logging.INFO, format="%(message)s", handlers=[logging.FileHandler(ROOT/"diagnostics_v04.jsonl",mode="w",encoding="utf-8"), logging.StreamHandler()])
LOG=logging.getLogger("chronology.v04")
def emit(event, **values):
    LOG.info(json.dumps({"event":event,**values},ensure_ascii=False,sort_keys=True))
data=json.loads((ROOT/"v04_evidence.json").read_text())
assert data["policy"]=={"epoch":None,"constants_changed":False,"target_used_as_constraint":False,"unknown_years":None,"diagnostic_logging":True}
for name in ("source_ledger.json","v03_evidence.json","hypothesis_153.csv","hypothesis_154.csv"):
    emit("prior_baseline_sha256",file=name,sha256=hashlib.sha256((ROOT/name).read_bytes()).hexdigest())
d=data["duration_variants"]
totals={k:sum(v) for k,v in d["Maurya_individuals"].items()}
assert totals=={"VA_26":123,"VA_BD_36":133}
totals["group"]=d["Maurya_group"]
for key,x in totals.items():
    emit("maurya_sum",reading=key,years=x,residual_from_group=d["Maurya_group"]-x)
matches=[]
for (m,mn),(a,an),target in itertools.product(totals.items(),d["Andhra_group"].items(),d["interval_readings"]):
    y=sum(d["fixed"].values())+mn+an
    row=dict(maurya=m,andhra=a,interval_witness=target,serial_sum=y,residual=y-target)
    emit("interval_matrix",**row)
    if y==target: matches.append(row)
assert matches==[dict(maurya="VA_26",andhra="VA_BD",interval_witness=836,serial_sum=836,residual=0)]
emit("interval_conclusion",exact_tested_matches=len(matches),matched=matches,scope="conditional textual arithmetic; not chronology proof")
groups=data["contemporary_groups"]
assert len(groups)==10
for label,mt,vabd in groups:
    emit("parallel_dynasty",lineage=label,collation_count=mt,va_bd_variant_count=vabd,serial=False)
emit("parallel_counts",collation_slots=sum(x[1] for x in groups),va_bd_count_substitution=sum(x[2] for x in groups),serial=False,scope="pre-Nanda contemporary dynasties; no unique reign schedule")
paths={p["id"]:p for p in data["paths"]}
rows=[]
for p in paths.values():
    assert len(set(p["names"]))==len(p["names"]),p["id"]
    for i,n in enumerate(p["names"],1):
        rows.append((p["id"],i,n,p["source"],p["locus"],p["role"],""))
    emit("source_local_path",path=p["id"],slots=len(p["names"]),transitions=len(p["names"])-1,years=None,serial_reign_proven=False)
assert paths["BP_Kuru_Jahnu_Shantanu"]["names"][0]==paths["BP_Kuru_Sudhanus_Magadha"]["names"][0]=="Kuru"
assert paths["BP_Kuru_Jahnu_Shantanu"]["names"][1]!=paths["BP_Kuru_Sudhanus_Magadha"]["names"][1]
for v in data["path_variants"]:
    emit("path_variant",**v)
    rows.append((v["path"],"",v["name"],v["source"],v["locus"],v["note"],""))
base=len(paths["BP_Postwar_Paurava"]["names"])
for a,b in itertools.product((0,1),repeat=2):
    emit("paurava_parse_sensitivity",include_ukta=bool(a),include_mahipati=bool(b),slots_inclusive_parikshit=base+a+b,after_parikshit=base+a+b-1)
for f in data["family_counts"]:
    assert not f["serial"]
    emit("nonserial_group",**f)
for c in data["commentary_evidence"]:
    emit("commentary_reading",**c)
for i in data["identities"]:
    emit("identity_classification",**i)
for s in data["synchronisms"]:
    emit("relative_event",synchronism=s,epoch=None,reign_duration=None)
for a in data["assembly_rows"]:
    for n in a["names"]:
        rows.append(("MB_Rajasuya","",n,"MB231",a["locus"],a["role"],""))
with (ROOT/"epic_king_register.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.writer(f);w.writerow(["context","position","name_or_descriptor","source","locus","status","reign_years"]);w.writerows(rows)
emit("register",rows=len(rows),distinct_witness_contexts=len(paths)+1,unique_king_count=None)
prior=json.loads((ROOT/"source_ledger.json").read_text())
for witness in ("VP","BP"):
    # No new count is built by linking unrelated branches; original audit retained.
    emit("prior_independent_chain_retained",witness=witness,baseline_rows=sum(r["witness"]==witness for r in prior["rows"]))
emit("result",king_count_153_verified=False,king_count_154_verified=False,reason="different endpoints, branching/parallel states, missing names and incompatible readings; no unique serial route",absolute_epoch=None,constants_changed=False,target_used_as_constraint=False)

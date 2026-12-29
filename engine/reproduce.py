"""Reproduce the archived native SS date comparison and export alignment tables.

No modern planetary ephemeris, fitted mean motion, or new obliquity calibration.
The two dates use the dated V4 reference; the relative witnesses use their own
undated phase family. Angular RMS compares configurations, NOT absolute epochs.
"""
from __future__ import annotations
import csv
import gzip
import hashlib
import json
import math
from pathlib import Path
import numpy as np
from native_model import Native, EPS, EPOCH, jdn, date, sunrise_v, wrap, inside

HERE = Path(__file__).resolve().parent
OUT = HERE / "derived"
BODIES = ("Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn","Rahu","Ketu")
PERSONS = ("Yudhishtira","Balarama","Krishna","Bhima","Arjuna")
NAKSHATRAS = (
    "Ashvini","Bharani","Krittika","Rohini","Mrigashirsha","Ardra",
    "Punarvasu","Pushya","Ashlesha","Magha","Purva Phalguni","Uttara Phalguni",
    "Hasta","Chitra","Svati","Vishakha","Anuradha","Jyeshtha","Mula",
    "Purva Ashadha","Uttara Ashadha","Shravana","Dhanishtha","Shatabhisha",
    "Purva Bhadrapada","Uttara Bhadrapada","Revati",
)
RASHIS=("Mesha","Vrishabha","Mithuna","Karkata","Simha","Kanya","Tula",
        "Vrishchika","Dhanus","Makara","Kumbha","Mina")
YOGAS=("Vishkambha","Priti","Ayushman","Saubhagya","Shobhana","Atiganda",
       "Sukarman","Dhriti","Shula","Ganda","Vriddhi","Dhruva","Vyaghata",
       "Harshana","Vajra","Siddhi","Vyatipata","Variyana","Parigha","Shiva",
       "Siddha","Sadhya","Shubha","Shukla","Brahma","Indra","Vaidhriti")
WEEKDAY=("Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday")
TITHIS=("Pratipada","Dvitiya","Tritiya","Chaturthi","Panchami","Shashthi",
        "Saptami","Ashtami","Navami","Dashami","Ekadashi","Dvadashi","Trayodashi",
        "Chaturdashi","Purnima/Amavasya")
MONTHS=("amanta","purnimanta","solar_proxy")
REF_SEED=(391,-1,42692305)


def alignment(lon):
    """Equal 27 nakshatra division, NOT measured fixed-star coordinates."""
    x=float(lon)%360.; n=math.floor(x*27/360); q=math.floor(x*108/360)
    return dict(longitude_deg=x,rashi=RASHIS[int(x//30)],rashi_deg=x%30,
                nakshatra=NAKSHATRAS[n],nakshatra_number=n+1,pada=q%4+1,
                nakshatra_start_deg=n*360/27,nakshatra_end_deg=(n+1)*360/27,
                degrees_into_nakshatra=x-n*360/27)


def lunar_details(sun,moon):
    e=(moon-sun)%360.; y=(moon+sun)%360.; i=int(e//12)
    t=TITHIS[i%15]
    if t=="Purnima/Amavasya":t="Purnima" if i<15 else "Amavasya"
    return dict(elongation_deg=e,tithi_number=i+1,paksha="Shukla" if i<15 else "Krishna",
                tithi=t,yoga_deg=y,yoga=YOGAS[int(y*27/360)])


def write_csv(name,rows):
    rows=list(rows)
    if not rows:raise ValueError(f"No rows in {name}")
    with (OUT/name).open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def chart_rows(subject,seed,event,relative,hours,values):
    for body,lon in values.items():
        yield dict(subject=subject,seed=seed,event=event,relative_day=relative,
                   local_apparent_hours=hours,body=body,**alignment(lon))


def witness_charts(r):
    seed=":".join(map(str,r["seed"]))
    rows=[]
    for i,p in enumerate(PERSONS):
        v={g:r["grahas"][g][i] for g in BODIES}
        v["Lagna"]=r["SS"]["lagna"][i]
        rows+=list(chart_rows(p,seed,"undated_birth",r["relative"][i],r["SS"]["hours"][i],v))
    return rows


def birth_summary(r):
    for i,p in enumerate(PERSONS):
        ss=r["SS"];vj=r["VJ"];v=r["grahas"]
        yield dict(person=p,relative_day=r["relative"][i],local_apparent_hours=ss["hours"][i],
            SS_Moon_deg=v["Moon"][i],SS_Moon_nakshatra=alignment(v["Moon"][i])["nakshatra"],
            SS_Moon_pada=alignment(v["Moon"][i])["pada"],
            VJ_Sun_deg=vj["Sun"][i],VJ_Moon_deg=vj["Moon"][i],
            VJ_Moon_nakshatra=alignment(vj["Moon"][i])["nakshatra"],
            VJ_tithi=lunar_details(vj["Sun"][i],vj["Moon"][i])["tithi"],
            VJ_paksha=lunar_details(vj["Sun"][i],vj["Moon"][i])["paksha"],
            **lunar_details(v["Sun"][i],v["Moon"][i]),
            lagna_deg=ss["lagna"][i],lagna_rashi=alignment(ss["lagna"][i])["rashi"])


def dated_candidate(year,month,day):
    # Astronomical year numbering: 1 BCE = 0. Reference date is near midnight.
    m=Native("table",1); d=int(jdn(1-year,month,day)-EPOCH)
    mid=float(m.solar_event(np.array([d]))[0])
    rise,res,_,_=m.rise_window(np.array([mid]),"limb",48)
    t=float(rise[0])
    if not math.isfinite(t):raise RuntimeError("No rising upper limb within 48 min")
    h,asc,_,_=m.loc(t); v={g:float(m.graha(t,g)) for g in BODIES}; v["Lagna"]=float(asc)
    bday=d-372
    blo,bhi=m.middle_window(np.array([bday]))
    bt=np.linspace(blo.item(),bhi.item(),3001); b=m.state(bt)
    legal=inside(b["phase"],60,72)&inside(b["lagna"],180,210)&inside(b["moon"],186+2/3,200)
    info=dict(year_BCE=year,reference_Julian_date=date(d),ahargana=d,ayana_sign=1,
        obliquity_deg=float(np.degrees(EPS)),moonrise_minus_midnight_min=(t-mid)*1440,
        moonrise_local_apparent_hours=float(h),midnight_lagna_deg=float(m.loc(mid)[1]),
        weekday_before_sunrise=WEEKDAY[sunrise_v(d)],moonrise_root_residual_deg=float(res[0]),
        moon_nakshatra=alignment(v["Moon"])["nakshatra"],moon_pada=alignment(v["Moon"])["pada"],
        lagna_rashi=alignment(v["Lagna"])["rashi"],months=";".join(MONTHS[i] for i in m.months(t)),
        **lunar_details(v["Sun"],v["Moon"]),balarama_reference_Julian_date=date(bday),
        B_phase_min_deg=float(np.min(b["phase"])),B_phase_max_deg=float(np.max(b["phase"])),
        B_moon_min_deg=float(np.min(b["moon"])),B_moon_max_deg=float(np.max(b["moon"])),
        B_lagna_min_deg=float(np.min(b["lagna"])),B_lagna_max_deg=float(np.max(b["lagna"])),
        B_middle_fifth_points=3001,B_joint_Svati_Shukla_Shasti_Tula_points=int(legal.sum()))
    return info,v,mid,t


def main():
    OUT.mkdir(exist_ok=True)
    raw=json.loads((HERE/"constraint_rerun_results.json").read_text())
    ref=next(g["example"] for g in raw["groups"] if tuple(g["example"]["seed"])==REF_SEED
             and g["example"]["tier"]=="nominal_years" and g["example"]["mode"]=="completed")
    # Retain exactly one nominal-year witness per distinct phase seed. All grouped
    # ranges and all repeated witnesses are separately included in the archive.
    distinct={}
    with gzip.open(HERE/"constraint_rerun_witnesses.jsonl.gz","rt") as f:
        for line in f:
            r=json.loads(line)
            if r["tier"]=="nominal_years":distinct.setdefault(tuple(r["seed"]),r)
    write_csv("reference_birth_chart_alignments.csv",witness_charts(ref))
    write_csv("reference_birth_timing_and_lunar_details.csv",birth_summary(ref))
    write_csv("all_nominal_seed_alignments.csv",
              (row for r in distinct.values() for row in witness_charts(r)))
    write_csv("all_nominal_seed_birth_summaries.csv",
              (dict(seed=":".join(map(str,r["seed"])),**row)
               for r in distinct.values() for row in birth_summary(r)))
    candidates=[dated_candidate(3227,7,10),dated_candidate(4533,6,19)]
    write_csv("dated_candidate_constraints.csv",(r[0] for r in candidates))
    write_csv("dated_candidate_alignments.csv",
              (row for info,v,_,_ in candidates
               for row in chart_rows("Krishna",info["year_BCE"],"dated_moonrise","",
                                     info["moonrise_local_apparent_hours"],v)))
    classical=BODIES[:7]
    reference={g:ref["grahas"][g][2] for g in BODIES};reference["Lagna"]=ref["SS"]["lagna"][2]
    v1,v2=candidates[0][1],candidates[1][1]
    write_csv("angular_residuals.csv",
        (dict(body=g,reference_common_deg=reference[g],BCE3227_deg=v1[g],
              BCE4533_deg=v2[g],abs_3227_vs_4533_deg=abs(float(wrap(v1[g]-v2[g]))),
              signed_3227_vs_reference_deg=float(wrap(v1[g]-reference[g])),
              signed_4533_vs_reference_deg=float(wrap(v2[g]-reference[g]))) for g in reference))
    def rms(v,target):return float(np.sqrt(np.mean([float(wrap(v[g]-target[g]))**2 for g in classical])))
    distances=[]
    for info,v,_,_ in candidates:
        matches=[(rms(v,{g:r["grahas"][g][2] for g in classical}),seed) for seed,r in distinct.items()]
        best,seed=min(matches)
        distances.append(dict(year_BCE=info["year_BCE"],reference_RMS_deg=rms(v,reference),
            closest_nominal_RMS_deg=best,closest_nominal_seed=":".join(map(str,seed)),
            nominal_distinct_seeds=len(distinct)))
    write_csv("dated_candidate_RMS.csv",distances)
    write_csv("nakshatra_sectors.csv",
              (dict(nakshatra_number=i+1,nakshatra=n,start_deg=i*360/27,end_deg=(i+1)*360/27,
                    pada_width_deg=360/108) for i,n in enumerate(NAKSHATRAS)))
    write_csv("constraint_register.csv",[
        dict(subject="Yudhishtira",source_layer="Adi Parva 1.114.4",active_model_gate="Jyeshtha; local apparent noon",status="conditional retained"),
        dict(subject="Balarama",source_layer="Garga 1.10.27-28 and associated witnesses",active_model_gate="Shukla Shashthi; Tula lagna; central daylight fifth; Bhadr(a) proxy; Wednesday; Svati tracked",status="conditional retained; five exaltations not established"),
        dict(subject="Krishna",source_layer="Bhagavata 10.3; Vishnu Purana 5.1; Harivamsha apparatus; Garga 1.11.23-24",active_model_gate="Rohini identification; Krishna Ashtami; Harshana; Vrishabha; Wednesday; upper-limb moonrise within 48 minutes of midnight",status="combined conditional source tier; no exact midnight lock"),
        dict(subject="Bhima",source_layer="Adi Parva 1.114 apparatus",active_model_gate="Magha; Trayodashi both pakshas tested; Jupiter in Simha; midday",status="conditional apparatus layer"),
        dict(subject="Arjuna",source_layer="Adi Parva 1.114 apparatus; Virata reference",active_model_gate="either Phalguni; daytime; conditional Phalguna month",status="conditional; no exact junction"),
        dict(subject="Shared",source_layer="Adi Parva Appendix I No.67",active_model_gate="birth order; arrival ages tested as completed/running; nominal-year sensitivity",status="literal three-month offsets separately fail Garga phases"),
        dict(subject="Twins",source_layer="deferred",active_model_gate="none",status="not solved"),
    ])
    summary=dict(native_kernel_sha256=hashlib.sha256((HERE/"native_model.py").read_bytes()).hexdigest(),
                 reference_seed=REF_SEED,relative_days=ref["relative"],
                 weekday_rule="weekday at preceding local sunrise",
                 obliquity_deg=float(np.degrees(EPS)),date_difference_years=4533-3227,
                 reference_day_difference=candidates[0][0]["ahargana"]-candidates[1][0]["ahargana"],
                 moonrise_elapsed_days=candidates[0][3]-candidates[1][3],
                 dated_comparison=distances,distinct_nominal_seeds=len(distinct),
                 caveat="Nakshatra sectors are computed memberships, not observed physical star positions.")
    (OUT/"comparison_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    for r in distances: print(r)
    print("Wrote",OUT)


if __name__=="__main__":main()

#!/usr/bin/env python3
"""Deterministic R06 logger: validate only text-register structure, arithmetic and freezes."""
import csv, hashlib, json
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parent
D=json.loads((P/'v06_evidence.json').read_text())
records=[]
def log(event,**kw): records.append(dict(run="R06",seq=len(records)+1,event=event,**kw))
def export(name,rows):
    with (P/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)
freeze={
'source_ledger.json':'983bfa74739c90b94a89f509d3bfa0bacd1b2d975e43a987d99cc9b4b9300701',
'v03_evidence.json':'10fb3bb2f0dd5e6b897941fa0602505019e3c9292837545853aa392ded7b2e60',
'v04_evidence.json':'47b152de79064d33a12a13e7f0f2b1ad3ad43caf5bbccb4fc0ffb122f4b3ccf4',
'v05_evidence.json':'a453e905dd300b26bbe98dbc1227099eed89f21305b558a9b63c85d38631f906'}
for file,expected in freeze.items():
    actual=hashlib.sha256((P/file).read_bytes()).hexdigest();assert actual==expected;log("baseline_freeze",file=file,sha256=actual,result="PASS")
assert D['policy']['epoch'] is None and not D['policy']['constants_changed'] and not D['policy']['count_target_fitting']
log("policy",**D['policy'])
for c in D['candidates']: log("candidate_test",**c)
assert [x['years'] for x in D['greek']]==[None,52,20,None,None]
log("greek_duration",known_years=72,unknown_reigns=3,note="52+20, not an estimate for the entire sequence")
edges=[]
for p in D['paths']:
    for i,(a,b,ref) in enumerate(zip(p['names'],p['names'][1:],p['refs']),1):
        e=dict(path=p['id'],step=i,parent=a,child=b,locus=ref,status="conditional source-local ancestry, not reign")
        edges.append(e);log("genealogy_edge",**e)
    n=len(p['names'])-1
    assert len(p['refs'])==n and len(set(p['names']))==n+1
    log("generation_test",path=p['id'],positions=n+1,links=n,greek_report=15,residual=n-15,qualification=p['note'])
assert [len(p['names'])-1 for p in D['paths']]==[15,12,15,12]
export('r06_path_edges.csv',edges)
slots=[]
for convention,start in [('founder_included',1),('founder_excluded',0)]:
    mapped={start+i:g for i,g in enumerate(D['greek'][:4]) if start+i>0}
    mapped[153]=D['greek'][-1]
    for pos in range(1,154):
        g=mapped.get(pos)
        row=dict(convention=convention,ordinal=pos,greek_name=g['name'] if g else None,
                 sanskrit_identity="Candragupta Maurya (conventional endpoint)" if pos==153 else None,
                 reign_years=g['years'] if g else None,source=g['source'] if g else None,
                 status="conditional endpoint position" if pos==153 else "named Greek report; Sanskrit identity open" if g else "unidentified; no forced Sanskrit insertion")
        slots.append(row);log("king_slot",**row)
    k=len(mapped);assert k==(5 if start else 4);log("king_slot_summary",convention=convention,slots=153,greek_labels=k,unidentified=153-k,sanskrit_identities_conditional=1)
export('r06_king_slots.csv',slots)
assert Counter(x['dynasty'] for x in D['nepal'])=={'Gopāla':8,'Mahiṣapāla':3,'Kirāta':32}
for row in D['nepal']: log("nepal_reign",**row)
for group in ['Gopāla','Mahiṣapāla','Kirāta','All']:
    rows=[x for x in D['nepal'] if group=='All' or group==x['dynasty']]
    m=sum(12*x['years']+x['months'] for x in rows)
    log("nepal_aggregate",group=group,count=len(rows),years=m//12,months=m%12,basis="provisional English translated reigns; not national chronology")
export('r06_nepal_reigns.csv',D['nepal'])
assert len(D['chinese'])==39 and sum(x['sanskrit'] is not None for x in D['chinese'])==6
for row in D['chinese']:log("chinese_name",**row)
export('r06_chinese_names.csv',D['chinese'])
log("buddhist_count_variant",locus="Potala",chinese=100,tibetan_blue_annals_translation=100000,unit="generations",merge=False)
for w in D['witnesses']:log("regional_witness",**w)
for p in D['passages']:log("source_passage",region=p['region'],source=p['source'],locus=p['locus'],status=p['status'])
for c in D['commentaries']:log("commentary",author=c['author'],locus=c['locus'],finding=c['finding'])
for x in D['issues']:log("open_issue",description=x)
log("result",validation="PASS",identity="OPEN",full_reconstruction="OPEN",epoch=None,constants_changed=False,meaning="Structural/arithmetic validation only, not historical truth")
(P/'diagnostics_v06.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n' for r in records))
print("PASS",len(records),"deterministic records; 306 conditional slots; 43 Nepal names; 39 Chinese names; Dionysus and full 153 identities OPEN")

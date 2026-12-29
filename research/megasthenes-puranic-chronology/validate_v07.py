#!/usr/bin/env python3
"""Exact pair audit of extracted registers. Never bridge unknown or parallel positions."""
import csv,hashlib,json
from collections import defaultdict
from pathlib import Path
P=Path(__file__).resolve().parent
def read(n):return json.loads((P/n).read_text(encoding='utf8'))
def rows(n):
    with (P/n).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
out=[]
def log(event,**kw):out.append(dict(event=event,**kw))
def export(name,data):
    with (P/name).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
frozen={'source_ledger.json':'983bfa74739c90b94a89f509d3bfa0bacd1b2d975e43a987d99cc9b4b9300701','v03_evidence.json':'10fb3bb2f0dd5e6b897941fa0602505019e3c9292837545853aa392ded7b2e60','v04_evidence.json':'47b152de79064d33a12a13e7f0f2b1ad3ad43caf5bbccb4fc0ffb122f4b3ccf4','v05_evidence.json':'a453e905dd300b26bbe98dbc1227099eed89f21305b558a9b63c85d38631f906','v06_evidence.json':'4bc4e410c4dd57ccdff531c177b47676d9507c4594794e94bdc07973d82fc906'}
for n,h in frozen.items():
    assert hashlib.sha256((P/n).read_bytes()).hexdigest()==h,n
    log('freeze',file=n,sha256=h)
r=read('v07_evidence.json');assert r['policy']['epoch'] is None and not r['policy']['constants_changed'] and not r['policy']['count_target_fitting']
log('policy',**r['policy'])
groups=defaultdict(list)
def add(g,pos,name,y,mos=0):
    try:y=int(y)
    except (ValueError,TypeError):y=None
    groups[g].append((int(pos),name,y,mos))
for x in read('source_ledger.json')['rows']:
    add(('R01 Sanskrit',x['witness']+' / '+x['segment']),x['slot'],x['name'],x['reign_years'])
for x in read('v03_evidence.json')['dynasty_rows']:
    for i,(n,v) in enumerate(x['entries'],1):add(('R03 individual',x['witness']+' / '+x['segment']),i,n,v)
nonserial=0
for x in rows('epic_king_register.csv'):
    if not x['position']:
        nonserial+=1;log('nonserial_not_paired',context=x['context'],name=x['name_or_descriptor']);continue
    add(('R04 epic',x['context']),x['position'],x['name_or_descriptor'],x['reign_years'])
r6=read('v06_evidence.json')
for x in r6['nepal']:add(('R06 Nepal provisional',x['dynasty']),x['position'],x['name'],x['years'],x['months'])
for x in r6['chinese']:add(('R06 Chinese', 'T1450'),x['position'],x['name'],None)
summary=[];findings=[]
for (register,group),seq in groups.items():
    seq.sort(key=lambda x:x[0]);known=0;unknown=0;gaps=0;hits=0
    for a,b in zip(seq,seq[1:]):
        i,first,x,m=a;j,second,y,n=b
        if j!=i+1:
            gaps+=1;log('gap_not_bridged',register=register,group=group,first=i,second=j);continue
        exact=x==52 and y==20 and m==n==0
        if x is None or y is None: unknown+=1
        else:known+=1
        hits+=int(exact)
        log('pair_scan',r=register,g=group,i=i,a=first,b=second,x=x,y=y,m=m,n=n,exact=exact)
        if x==52 or y==20 or x==20 or y==52:
            findings.append(dict(register=register,group=group,first=first,second=second,first_years=x,second_years=y,first_months=m,second_months=n,result='exact numeric candidate; relationship unproven' if exact else 'not exact / incomplete'))
    summary.append(dict(register=register,group=group,positions=len(seq),known_pairs=known,incomplete_pairs=unknown,gaps=gaps,exact_numeric=hits))
assert sum(x['exact_numeric'] for x in summary)==0
assert sum(x['positions'] for x in summary)==496+sum(len(x['entries']) for x in read('v03_evidence.json')['dynasty_rows'])+190-nonserial+43+39
for x in r['pairs']:
    a,b=x['first_years'],x['second_years'];numeric=a==52 and b==20
    independent=x['scope']=='individual' and x['relationship']=='father → son'
    eligible=numeric and independent
    assert not eligible
    log('control',label=x['label'],first_years=a,second_years=b,residual_first=None if a is None else a-52,residual_second=None if b is None else b-20,scope=x['scope'],exact_numeric=numeric,eligible=eligible,reason=x['note'])
for kind in ['identities','ethnonyms','rivers','coverage','commentaries','passages']:
    for x in r[kind]:
        if 'source' in x:assert x['source'] in r['sources'],x
        log(kind,**x)
for x in rows('source_coverage.csv'):log('prior_purana_coverage',**x)
for x in r['issues']:log('open_issue',finding=x)
totals={k:sum(x[k] for x in summary) for k in ('positions','known_pairs','incomplete_pairs','gaps','exact_numeric')}
log('result',groups=len(summary),nonserial_epic=nonserial,**totals,independent_exact_pairs=0,greek_report_153=True,verified_full_sanskrit_sequence=False,identity=None)
export('r07_scan_summary.csv',summary)
export('r07_pair_findings.csv',findings)
export('r07_ethnonyms.csv',r['ethnonyms'])
export('r07_rivers.csv',r['rivers'])
(P/'diagnostics_v07.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in out),encoding='utf8')
print(totals,'groups',len(summary),'candidate rows',len(findings),'log events',len(out))

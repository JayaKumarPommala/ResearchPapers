#!/usr/bin/env python3
"""R05: reproducible, epoch-free event constraint and textual count audit.
No source numbers replaced and no Greek target drives graph construction.
"""
import csv, hashlib, itertools, json, logging
from collections import Counter, deque
from pathlib import Path
P=Path(__file__).resolve().parent
d=json.loads((P/'v05_evidence.json').read_text())
r4=json.loads((P/'v04_evidence.json').read_text())
old=json.loads((P/'source_ledger.json').read_text())
logging.basicConfig(level=logging.INFO,format='%(message)s',handlers=[logging.FileHandler(P/'diagnostics_v05.jsonl',mode='w',encoding='utf-8'),logging.StreamHandler()])
log=logging.getLogger('chronology.v05')
def emit(event_type,**fields):
    log.info(json.dumps(dict(event=event_type,**fields),ensure_ascii=False,sort_keys=True))
assert d['policy']=={'absolute_epoch':None,'constants_changed':False,'target_used_as_constraint':False,'unknown_years':None,'logging':True}
emit('frozen_policy',**d['policy'])
for name in ['source_ledger.json','hypothesis_153.csv','hypothesis_154.csv','v03_evidence.json','v04_evidence.json']:
    emit('baseline_sha256',file=name,sha256=hashlib.sha256((P/name).read_bytes()).hexdigest())
q=d['parallel_witnesses']
sums={}
for w in ('MT','VA','BD','PARGITER'):
    v=q[w]
    assert len(v['counts'])==len(v['raw_names'])==len(q['order'])==10
    for name,raw,n in zip(q['order'],v['raw_names'],v['counts']):
        emit('parallel_witness_slot',witness=w,group=name,raw=raw,count=n,locus=v['locus'],serial=False)
    sums[w]=sum(v['counts'])
    emit('parallel_witness_total',witness=w,slots=sums[w],serial=False,raw_edition=(w!='PARGITER'))
assert sums=={'MT':257,'VA':251,'BD':261,'PARGITER':267}
emit('prior_correction',description='R04 261 was two-substitution sensitivity; actual VA has 26 Kurus (251 total), BD 36 (261); selected MT 26 (257) not edited 36 (267). Kālaka/Śaka labels retained as variants.')
for name,a,b in zip(q['order'],q['VA']['counts'],q['BD']['counts']):
    if a!=b: emit('va_bd_count_difference',group=name,VA=a,BD=b)
for lane in d['dynasties']:
    assert all(s in d['sources'] for s in lane['sources'])
    emit('dynasty_anchor',**lane)
for item in d['late_parallel']:
    emit('late_contemporary_lane',lineage=item[0],region=item[1],locus=item[2],serial=False)
# Directed event order; no synthetic times, no treating co-episode as simultaneous date.
nodes={v['id']:v for v in d['events']}
assert len(nodes)==len(d['events'])
arcs={i:set() for i in nodes}
for a,b,src in d['order_edges']:
    assert a in nodes and b in nodes and a!=b
    arcs[a].add(b)
    emit('order_constraint',before=a,after=b,evidence=src)
def reachable(n):
    seen=set(); queue=list(arcs[n])
    while queue:
        k=queue.pop()
        if k not in seen:
            seen.add(k);queue.extend(arcs[k]-seen)
    return seen
reach={n:reachable(n) for n in nodes}
assert not any(n in r for n,r in reach.items()),'cyclic chronology'
def relation(a,b):
    if b in reach[a]:return 'BEFORE'
    if a in reach[b]:return 'AFTER'
    return 'UNORDERED'
ordered=0;undetermined=0
for a,b in itertools.combinations(nodes,2):
    rel=relation(a,b)
    ordered+=rel!='UNORDERED';undetermined+=rel=='UNORDERED'
    emit('event_pair',left=a,right=b,relation=rel)
assert undetermined>0
emit('graph_result',nodes=len(nodes),direct_edges=sum(map(len,arcs.values())),ordered_pairs=ordered,unresolved_pairs=undetermined,cycles=0,absolute_dates=0)
# Conditional arithmetic from textual interval candidates; endpoint labels retained.
for item in d['relative_intervals']:
    emit('relative_interval',**item)
pns=[x for x in d['relative_intervals'] if (x['from'],x['to'])==('P','N')]
nes=[x for x in d['relative_intervals'] if (x['from'],x['to'])==('N','E')]
for a in pns:
    emit('conditional_interval_composition',from_event='P',to_event='M',birth_to_nanda=a['value'],nanda_group=100,years=a['value']+100,source=a['source'],note='shared endpoint and scope required; not an epoch')
    for b in nes:
        emit('conditional_interval_composition',from_event='P',to_event='E',birth_to_nanda=a['value'],nanda_to_andhra=b['value'],years=a['value']+b['value'],sources=[a['source'],b['source']],note='cross-witness sensitivity not chronology assignment')
for S,U in itertools.product((1498,1500),(1015,1050,1115)):
    emit('conditional_excess_reign_years',aggregate=S,interval=U,excess=S-U,unit='reign-years',note='identity only if equal scope, no gaps and same units; not unique overlap duration')
emit('ordinal_guard',year_ordinal=36,conventional_elapsed_range='[35,36)',parikshit_birth_to_accession=None,nanda_offset_from_accession=None)
# Compare already-extracted source paths, not numerical optimization.
for w in ('VP','BP'):
    counts=Counter(x['segment'] for x in old['rows'] if x['witness']==w)
    n=sum(counts[x] for x in ('puru_genealogy','bārhadratha','pradyota','śiśunāga','nanda'))+1
    emit('source_path',witness=w,start='Pūru',end='first Maurya',inclusive_slots=n,intermediate_slots=n-2,distinct_reigning_kings=None)
    assert n=={'VP':80,'BP':79}[w]
emit('mixed_prthu_path',inclusive_slots=94,intermediate_slots=92,warning='mixed maternal genealogy; not serial reigns')
first=next(x['ordinal'] for x in old['hypothesis'] if x['name']=='Candragupta Maurya')
assert first==100 and len(old['hypothesis'])==153
emit('endpoint_audit',before_first_maurya=first-1,including_first_maurya=first,full_hypothesis_slots=len(old['hypothesis']),hypothesis_154_extra='Bharadvāja',extra_post_nanda_positions=len(old['hypothesis'])-(first-1),warning='153 only with Gupta endpoint substitution; late contemporaneity forbids simple serial inference')
for g in d['greek_witnesses']:
    emit('classical_witness',**g)
assert [g['kings'] for g in d['greek_witnesses'] if g['type']!='translation witness']==[153,153,153]
ar,p,mcc,sol=d['greek_witnesses']
am=ar['years']*12+ar['months'];pm=p['years']*12+p['months'];diff=pm-am
assert diff==4911
emit('greek_endpoint_order_test',assumption='same start, same year units, same elapsed definition; Alexander before Sandrakottos king per independent historical identification',earlier_endpoint_months=pm,later_endpoint_months=am,earlier_minus_later_months=diff,earlier_minus_later_years=diff//12,remaining_months=diff%12,feasible=pm<=am,note='if assumptions hold, reversal cannot be repaired by counting parallel kings; Pliny 154 translation variant is not required')
emit('republic_guard',known_interruption_years=[300,120],third=None,within_arrian_interval=True,added_or_subtracted=False)
emit('literal_duration_guard',bharata_years=27000,greek_max_nominal_years=6451.25,feasible_if_same_literal_serial_scope=False)
for c in d['commentaries']:
    emit('commentary',**c)
for x in d['passages']:
    assert x['source'] in d['sources']
with (P/'synchronized_dynasties.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['dynasty','phase','anchor','locus','status','limit','sources'])
    for x in d['dynasties']:w.writerow([x['name'],x['epoch_group'],x['anchor'],x['locus'],x['status'],x['limit'],'; '.join(d['sources'][s] for s in x['sources'])])
with (P/'event_constraints.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['event_id','label','participants','locus','source','note','direct_successor_ids'])
    for x in d['events']:w.writerow([x['id'],x['label'],'; '.join(x['participants']),x['locus'],d['sources'][x['source']],x['note'],'; '.join(sorted(arcs[x['id']]))])
for x in d['open_issues']:emit('open_issue',issue=x)
emit('result',primary_classical_editions_count=153,alternate_translation_count=154,independent_sanskrit_153_reigns_established=False,independent_sanskrit_154_reigns_established=False,unique_elapsed_chronology=False,constants_changed=False,absolute_epoch=None)

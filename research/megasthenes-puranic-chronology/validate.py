#!/usr/bin/env python3
"""Deterministic source-ledger diagnostics. No dates, fitting, or interpolation."""
import json
from fractions import Fraction
from pathlib import Path
from collections import Counter

data = json.loads((Path(__file__).parent / 'source_ledger.json').read_text(encoding='utf-8'))
rows = data['rows']
hyp = data['hypothesis']
def group(witness, segment):
    return [r for r in rows if r['witness'] == witness and r['segment'] == segment]
def count(witness, segment):
    return len(group(witness, segment))
def emit(event, **fields):
    print(json.dumps(dict(event=event, **fields), ensure_ascii=False, sort_keys=True))
def sum_known(rs):
    return sum(Fraction(str(r['reign_years'])) for r in rs if r['reign_years'] is not None)
def number(x):
    return int(x) if x.denominator == 1 else float(x)

assert data['policy']['absolute_epoch'] is None
assert not data['policy']['constants_changed']
assert not data['policy']['target_count_used_in_independent_paths']
keys = [(r['witness'],r['segment'],r['slot']) for r in rows]
assert len(keys) == len(set(keys))
assert all(r['source'] in data['policy']['citation_keys'] for r in rows+hyp)
assert all(r['reign_years'] is None or r['reign_years'] >= 0 for r in rows)
assert all(not r['name'] for r in hyp if r['status']=='unnamed_count_slot')
emit('policy', epoch=None, constants_changed=False, rows=len(rows), interpolations=0)

for witness in ('VP','BP'):
    g = count(witness, 'puru_genealogy')
    b = count(witness,'bārhadratha')
    p = count(witness,'pradyota')
    s = count(witness,'śiśunāga')
    n = count(witness,'nanda')
    through_maurya = g+b+p+s+n+1
    assert group(witness,'maurya')[0]['name']=='Candragupta Maurya'
    emit('source_path', witness=witness, start='Pūru', end='Candragupta Maurya',
         inclusive_slots=through_maurya, intermediate_slots=through_maurya-2,
         named_or_collective_slots=through_maurya-sum(not r['name'] for r in group(witness,'nanda')),
         role='genealogical and dynastic slots; NOT verified reigning monarchs',
         puru_to_jarasandha=g, sahadeva_to_ripunjaya=b)
    if witness=='VP':
        total=count('VP','early_genealogy')+through_maurya
        emit('prthu_maternal_descent_candidate', witness=witness, inclusive_slots=total,
             intermediate_slots=total-2, collective_pracetases=1, endpoint='Candragupta Maurya',
             roles_warning='female ancestors, divine beings, collective, adopted son; not all kings')
    for seg, declared in [('nanda',9),('maurya',10),('āndhra',30)]:
        records=group(witness,seg)
        named=sum(bool(r['name']) and not r['name'].startswith('Unnamed') for r in records)
        emit('name_count', witness=witness, segment=seg, stated=declared,
             explicit_rows=len(records), named=named, name_gap=declared-named,
             status='OPEN' if declared!=named else 'MATCH')

n = Counter(r['segment'] for r in hyp)
assert len(hyp)==sum(n.values())==153
assert [r['ordinal'] for r in hyp]==list(range(1,154))
assert len([r for r in hyp if not r['name']])==7
maurya_before=next(r['ordinal'] for r in hyp if r['name']=='Candragupta Maurya')-1
assert maurya_before==99
emit('published_hypothesis', counts=dict(n), intermediate_slots=len(hyp),
     with_separate_bharadvaja=len(hyp)+1, unnamed=7, nonempty_labels=146,
     before_maurya=maurya_before, missing_to_153=153-maurya_before,
     status='ARITHMETIC_ONLY; endpoint change and mixed witness selection')

for witness,seg,total in [('MT','bārhadratha_postwar',1000),
                          ('MT','śiśunāga_raw',360),
                          ('MT','āndhra_raw',460),
                          ('PARGITER_COLLATION','bārhadratha_postwar',1000),
                          ('PARGITER_COLLATION','āndhra',460)]:
    rs=group(witness,seg); x=sum_known(rs); missing=sum(r['reign_years'] is None for r in rs)
    emit('duration_comparison',witness=witness, segment=seg,
         explicit_slots=len(rs), known_reign_sum=number(x),
         declared_or_collated_total=total, arithmetic_difference=number(Fraction(total)-x),
         missing_durations=missing, status='NOT a reconciliation; differing scope or readings')
vp_years=[r['years'] for r in data['durations'] if r['witness']=='VP']
assert sum(vp_years)==2350
emit('hypothetical_serial_sums',vp_total=sum(vp_years),
     vp_before_nanda=sum(vp_years[:3]),vp_nanda_to_andhra=sum(vp_years[3:]),
     caution='dynasty scopes and overlap unproven; not epoch dates')
for it in data['intervals']:
    emit('native_interval', **it)
emit('saptarshi_nominal', stations=27, years_per_station=100, cycle_years=2700,
     magha_to_purvashadha_steps=10, nominal_years=1000, status='phase/endpoint not fixed')
for key,greek in data['greek'].items():
    if not isinstance(greek,dict): continue
    # Literal lower bound conditional on Bharata included in same sequential scope
    if 27000>greek['years']:
        emit('literal_duration_incompatibility', witness='BP 9.20.32', greek=key,
             bharata_years=27000, greek_years=greek['years'],
             excess=27000-greek['years'], status='FAIL conditional on literal same-year-unit serial chronology')
emit('direct_garuda_postwar', named_after_sahadeva=count('GARUDA','bārhadratha')-1, source='1.141.9–11')
emit('matsya_andhra_count', explicit_name_or_descriptor_positions=count('MT','āndhra_raw'), stated=19, status='OPEN; Saumya uncertain')
emit('verdict', named_153_154_continuous_kings='NOT_ESTABLISHED', absolute_epoch=None,
     text_corrections=0, remaining='missing names, incompatible duration witnesses, endpoint, parallel rulers, full manuscript coverage')

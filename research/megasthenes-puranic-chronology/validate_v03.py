#!/usr/bin/env python3
"""Witness-local audit; no epoch, calibration, invented names or duration filling."""
import json
import logging
from pathlib import Path
from fractions import Fraction
from collections import Counter

root = Path(__file__).parent
d = json.loads((root / 'v03_evidence.json').read_text())
old = json.loads((root / 'source_ledger.json').read_text())
logging.basicConfig(level=logging.INFO, format='%(message)s')
log = logging.getLogger('puranic_chronology')
def emit(event, **data):
    log.info(json.dumps({'event':event, **data}, ensure_ascii=False, sort_keys=True))

assert d['policy']['epoch'] is old['policy']['absolute_epoch'] is None
assert not d['policy']['constants_changed'] and not old['policy']['constants_changed']
assert not d['policy']['target_used_as_constraint']
assert d['policy']['unknown_years'] is None
assert len(old['hypothesis']) == 153
assert sum(not r['name'] for r in old['hypothesis']) == 7
emit('policy', **d['policy'], baseline_slots=len(old['rows']), baseline_hypothesis_untouched=True)
found=set()
for row in d['dynasty_rows']:
    key=(row['witness'],row['segment'])
    assert key not in found
    found.add(key)
    assert row['witness'] in d['sources']
    terms = [y for _,y in row['entries'] if y is not None]
    assert all(isinstance(y,int) and y>=0 for y in terms)
    individual=sum(terms)
    known=individual+row.get('group_years',0)
    declared=row['stated_years']
    names=sum(bool(n) and not n.startswith('Unnamed') for n,y in row['entries'])
    # Not elapsed years; can only evaluate the raw textual sum.
    emit('direct_witness', witness=row['witness'], segment=row['segment'], locus=row['locus'],
         stated_count=row['stated_count'], label_count=names, visible_clauses=len(row['entries']),
         group_count=row.get('group_count',0), known_individual_years=individual,
         aggregate_group_years=row.get('group_years',0), known_sum=known,
         unknown_individual_years=len(row['entries'])-len(terms), stated_years=declared,
         raw_difference=None if declared is None else declared-known,
         status='MATCH_ARITHMETIC_ONLY' if declared==known and len(terms)==len(row['entries']) else 'OPEN_SCOPE_OR_READING')
# Commentary witnesses independently supply distinct rules.
c=d['commentarial_totals']
serial=sum(c['sridhara_bp_12_2_26'])
assert serial==1498
emit('commentarial_rule', commentator='Śrīdhara', locus='BP 12.2.26', serial_years=serial,
     interpretation='verse interval has qualified intent; other dynasty totals sum 1498')
emit('commentarial_rule', commentator='Viśvanātha', locus='BP 12.2.26',
     interpretation=c['visvanatha_bp_12_2_26'])
steps=(c['purvashadha_index']-c['magha_index'])%c['stations']
cycle=c['stations']*c['years_per_station']
nominal=steps*c['years_per_station']
assert (steps,cycle,nominal)==(10,2700,1000)
for v in d['interval_witnesses']:
    y=v['years']
    # Feasibility test ONLY if the respective events belong to the two named stations.
    # Exact offset unknown; interval is open at both ends with real phases [0,100).
    k=(y-nominal+cycle//2)//cycle
    phase_difference=y-nominal-k*cycle
    width=c['years_per_station']
    feasible=abs(phase_difference)<width
    # integer-phase solutions; continuous phase set has positive length if feasible
    count=sum(0<=p+phase_difference<width for p in range(width))
    emit('conditional_clock_test', **v, conditional_overlap_if_serial_scope_equal=serial-y,
         cycle_index=k, phase_difference=phase_difference, possible_integer_phase_pairs=count,
         station_window_feasible=feasible, caveat='endpoint and cycle assignments conditional')
assert sum(d['post_nanda']['stated_durations'])==850
emit('post_nanda_interval', serial=850, stated=d['post_nanda']['relative_interval'],
     difference=850-d['post_nanda']['relative_interval'], status='OPEN; no years allocated or corrected')
# Diagnostic one-at-a-time substitutions, not a fitted chronology. Only source-complete
# numeric clauses with a stated aggregate, including group duration where attested.
post_segments={'Nanda','Maurya','Śuṅga','Kāṇva','Āndhra'}
for r in d['dynasty_rows']:
    if r['segment'] not in post_segments or r['stated_years'] is None or any(y is None for _,y in r['entries']):
        continue
    known=sum(y for _,y in r['entries'])+r.get('group_years',0)
    test_total=850-r['stated_years']+known
    emit('single_aggregate_substitution_diagnostic', witness=r['witness'], segment=r['segment'],
         aggregate=r['stated_years'], explicit_sum=known, counterfactual_total=test_total,
         residual=test_total-836, exact=(test_total==836), adopted=False,
         caution='mixed aggregate/explicit sums are diagnostic only; no constants changed')
# Utpala's divmod formula, relative Śaka count only; no BCE/CE input.
for saka in [0, 1, 73, 74, 174, 2700]:
    elapsed=saka+c['utpala_saka_offset']
    stations,phase=divmod(elapsed,c['years_per_station'])
    offset=stations%c['stations']
    emit('utpala_relative_clock', saka_elapsed_example=saka, yudhisthira_relative_elapsed=elapsed,
         stations_elapsed=stations, stations_mod_27=offset, station_index=(c['magha_index']-1+offset)%27+1,
         year_in_station=phase, years_remaining=100-phase)
    assert ((elapsed+cycle)//100)%27==offset
# Counterfactual Greek comparison, not input to reconstruction.
for name,g in old['greek'].items():
    if isinstance(g,dict):
        excess=Fraction(c['sridhara_bharata_years'])-Fraction(str(g['years']))
        assert excess>0
        emit('bharata_bound', greek_witness=name, bharata_years=c['sridhara_bharata_years'],
             excess_years=str(excess), verdict='FAIL if same literal serial years')
nd=d['nanda_external']
assert len(nd['pali_names'])==9 and nd['purana_missing_names']==7
emit('nanda_external_crosscheck', pali_count=len(nd['pali_names']), primary_names_inspected=False,
     unresolved_puranic_names=7, difference=nd['purana_total_years']-nd['pali_total_years'],
     identities_promoted=0, relationship='Pāli brothers vs Purāṇic father and sons')
for i in d['issues']:
    emit('issue', **i)
assert len(d['issues'])==6
emit('verdict', distinct_sources=len(d['sources']), direct_dynasty_groups=len(found),
     named_153_154_kings='NOT_ESTABLISHED', era_solution=None, changed_constants=0,
     manuscript_folios_collated=0, issue_status=dict(Counter(i['status'] for i in d['issues'])))

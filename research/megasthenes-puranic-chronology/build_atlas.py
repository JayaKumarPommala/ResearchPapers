#!/usr/bin/env python3
"""Build the atlas HTML from frozen registers. Keep the regional map PNG beside it."""
import csv, json
from pathlib import Path
P=Path(__file__).resolve().parent
def read_json(name): return json.loads((P/name).read_text(encoding='utf-8'))
def read_csv(name):
    with (P/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def read_log(name):
    rows=[]
    for line in (P/name).read_text(encoding='utf-8').splitlines():
        try: rows.append(json.loads(line))
        except json.JSONDecodeError: continue
    return rows
s=read_json('source_ledger.json')
r3=read_json('v03_evidence.json');r4=read_json('v04_evidence.json');r5=read_json('v05_evidence.json');r6=read_json('v06_evidence.json');r7=read_json('v07_evidence.json')
datasets={
 'Sanskrit witness ledger (496)':s['rows'],
 'Epic context register (190)':read_csv('epic_king_register.csv'),
 'Synchronized dynasties (19)':read_csv('synchronized_dynasties.csv'),
 'Event constraints (17)':read_csv('event_constraints.csv'),
 'Historical hypothesis 153':read_csv('hypothesis_153.csv'),
 'Historical hypothesis 154':read_csv('hypothesis_154.csv'),
 'Dynasty duration ledger':read_csv('duration_ledger.csv'),
 'R03 individual dynasty terms':[{'witness':x['witness'],'segment':x['segment'],'locus':x['locus'],'declared_count':x['stated_count'],'declared_years':x['stated_years'],'name':n,'years':v} for x in r3['dynasty_rows'] for n,v in x['entries']],
 'R04 genealogy paths':[{'path':x['id'],'source':x['source'],'locus':x['locus'],'position':i,'name':n,'role':x['role']} for x in r4['paths'] for i,n in enumerate(x['names'],1)],
 'R04 name variants':r4['path_variants'],
 'R05 classical witnesses':r5['greek_witnesses'],
 'R05 relative intervals':r5['relative_intervals'],
 'R06 conditional king slots (306)':read_csv('r06_king_slots.csv'),
 'R06 genealogy edges':read_csv('r06_path_edges.csv'),
 'R06 Nepal reigns (43)':read_csv('r06_nepal_reigns.csv'),
 'R06 Chinese names (39)':read_csv('r06_chinese_names.csv'),
 'R07 succession controls':r7['pairs'],
 'R07 register scan summary':read_csv('r07_scan_summary.csv'),
 'R07 succession candidate edges':read_csv('r07_pair_findings.csv'),
 'R07 epic ethnonyms':read_csv('r07_ethnonyms.csv'),
 'R07 river comparisons':read_csv('r07_rivers.csv'),
 'R07 regional coverage':r7['coverage'],
 'Historical Association · Seven contingents':read_csv('external_groups.csv'),
 'Historical Association · Source passages':read_csv('external_passages.csv'),
 'Historical Association · Name search':read_csv('war_name_screen.csv'),
 'Historical Association · External search':read_csv('external_screen.csv'),
 'Historical Association · Additional number matches':read_csv('variant_candidates.csv'),
 'Historical Association · Kadesh poem':read_csv('kadesh_copies.csv'),
 'Historical Association · People details':read_csv('people_details.csv'),
 'Corpus coverage':read_csv('source_coverage.csv')
}
logs={k:read_log(n) for k,n in [('R01','diagnostics.jsonl'),('R03','diagnostics_v03.jsonl'),('R04','diagnostics_v04.jsonl'),('R05','diagnostics_v05.jsonl'),('R06','diagnostics_v06.jsonl'),('R07','diagnostics_v07.jsonl')]}
assert len(datasets['Sanskrit witness ledger (496)'])==496
assert len(datasets['Epic context register (190)'])==190
assert len(logs['R05'])==280
# Script literal must not contain a closing HTML-script tag.
payload=json.dumps({'r5':r5,'r4':r4,'r6':r6,'r7':r7,'sources':{**s['policy']['citation_keys'],**r3['sources']},'datasets':datasets,'logs':logs},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
template=(P/'atlas.template.html').read_text(encoding='utf-8')
assert template.count('__RESEARCH_DATA__')==1
(P/'index.html').write_text(template.replace('__RESEARCH_DATA__',payload),encoding='utf-8')
print('Built static atlas:',(P/'index.html').stat().st_size,'bytes')

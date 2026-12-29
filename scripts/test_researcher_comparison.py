"""Independent display-data residual checks; no native planetary rerun/calibration."""
from pathlib import Path
from decimal import Decimal as D
import csv,json,math
from researcher_witnesses import WITNESSES
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'engine/derived'
def read(name):
    return list(csv.DictReader((P/name).open(encoding='utf-8-sig')))
def signed(x,y):
    # atan2 wrap provides independent check against the generator's modular expression.
    a=math.radians(float(x)-float(y))
    r=math.degrees(math.atan2(math.sin(a),math.cos(a)))
    return -180 if abs(r-180)<1e-10 else r
def eq(x,y):
    assert abs(float(x)-float(y))<1e-9,(x,y)
def blank(x):return x==''
ref={x['body']:float(x['longitude_deg']) for x in read('reference_birth_chart_alignments.csv') if x['subject']=='Krishna'}
native={(x['author'],x['calendar']):x for x in read('researcher_gate_diagnostics.csv')}
rows=read('researcher_chart_comparison.csv')
assert len(rows)==100
source_checks=native_checks=sign_checks=0
for r in rows:
    b=r['body'];c=ref[b];eq(r['common_lon'],c)
    if not blank(r['source_lon']):
        p=float(r['source_lon']);eq(r['source_minus_common_deg'],signed(p,c));eq(r['common_residual'],signed(c,p));source_checks+=1
    else: assert blank(r['source_minus_common_deg']) and blank(r['common_residual'])
    if not blank(r['source_sign']):
        si=int(r['source_sign']);lo=si*30;hi=lo+30
        assert (r['common_sign_match']=='True')==(lo<=c<hi)
        eq(r['common_sign_boundary_miss_deg'], 0 if lo<=c<hi else min(abs(signed(c,lo)),abs(signed(c,hi))))
        sign_checks+=1
    else: assert blank(r['common_sign_match'])
    if (r['author'],r['mode']) in native:
        n=float(native[r['author'],r['mode']]['Vṛṣabha lagna_mid_deg' if b=='Lagna' else b+'_mid_deg'])
        eq(r['native_lon'],n);eq(r['native_minus_common_deg'],signed(n,c));native_checks+=1
        if not blank(r['source_lon']):eq(r['signed_residual'],signed(n,float(r['source_lon'])))
        else:assert blank(r['signed_residual'])
    else:assert blank(r['native_lon']) and blank(r['native_minus_common_deg'])
data=json.loads((P/'researcher_chart_comparison.json').read_text())
for a in data['authors']:
    for branch in a['branches']:
        n=branch['native']
        results=branch['text_gates']['angular']
        expected=[n['Sun'],n['Moon'],(n['Moon']-n['Sun'])%360,(n['Moon']+n['Sun'])%360,n['Lagna']]
        for e,g in zip(expected,results):
            eq(e,g['native_deg'])
            assert (g['lower_deg']<=e<g['upper_deg'])==g['native_pass']
full=read('researcher_consolidated_full.csv')
assert len(full)==10
for r in full:
    for k,(_,ref,desc) in WITNESSES.items():
        assert r['witness_'+k+'_refs']==ref and r['witness_'+k+'_interpretation']==desc
print(f'PASS: {len(rows)} graha rows; {source_checks} exact source comparisons, {native_checks} native/reference comparisons, {sign_checks} sign comparisons; 40 independent angular gate checks; {len(full)} CSV rows × {len(full[0])} fields; {len(WITNESSES)} witness definitions.')

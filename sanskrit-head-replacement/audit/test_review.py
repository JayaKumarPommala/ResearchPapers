"""Check all anchors against the recorded corpus. Supply the source root as the argument."""
import sys
from pathlib import Path
from expand import expand
from sync_review import read,compile_review,payload,PAGE

def check(root=None):
    html=PAGE.read_text(encoding='utf8')
    review=compile_review(html)
    assert review==payload(html,'review-data')
    rows=review['rows']
    assert len(rows)==len({r[0] for r in rows})==765
    expected={p:[] for p in 'EAP'}
    for r in read('hits.csv'):
        layer=r['layer']
        p='E' if layer in ('base','edition') else 'P' if layer=='presentation' else 'A'
        for n in map(int,r['head_join'].split()):
            expected[p].append((int(r['source_id']),n,[i for i in map(int,r['join'].split()) if abs(n-i)<=5],layer))
    if root is not None:expected['X']=[(int(f),n,j,k) for f,n,j,k in expand(root)]
    for p,values in expected.items():
        assert [(*a[1:4],a[6]) for a in rows if a[0][0]==p]==values,p
    grouped={p:[r for r in rows if r[0].startswith(p)] for p in 'EXAP'}
    assert [len(grouped[p]) for p in 'EXAP']==[463,143,89,70]
    assert not {(r[1],r[2]) for r in grouped['E']}&{(r[1],r[2]) for r in grouped['X']}
    for a in rows:assert a[3] and all(abs(a[2]-n)<=5 for n in a[3])
    assert [a[0] for a in grouped['E'] if review['notes'][a[5]][0]=='a']==['E38','E45','E46','E69','E368','E455','E456','E459','E465','E466','E470']
    for rid,num in [('E472',128),('X55',129),('X56',129),('X27',130),('X150',131),('X26',132)]:
        assert review['notes'][next(a[5] for a in rows if a[0]==rid)][2]==num
    for d in payload(html,'data'):
        if int(d['id'][6:])<128:continue
        for u in d['full']:
            assert u['text'].strip()[0] not in '।॥',u
    for p,last,skip in [('E',479,{*range(113,126),132,133,134}),('X',151,set(range(65,73))),('A',89,set()),('P',70,set())]:
        assert [a[0] for a in grouped[p]]==[p+str(n) for n in range(1,last+1) if n not in skip]
    return len(rows)
if __name__=='__main__':
    print(check(Path(sys.argv[1])),'rows checked')

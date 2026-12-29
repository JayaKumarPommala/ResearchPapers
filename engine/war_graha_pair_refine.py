"""Independent focused replay of every archived J/M longitude intersection."""
from pathlib import Path
import json, math
import numpy as np
from native_model import EPS,wrap
from variable_phase import FreePhase
from ray_lookup import BODIES,ray_lookup
P=Path(__file__).resolve().parent/'derived/war_graha_backprop'
D=json.loads((P/'results.json').read_text())
def meet(a,b):
    return [(max(l,x),min(h,y)) for l,h in a for x,y in b if max(l,x)<min(h,y)]
def fd(m,t):
    return wrap(m.graha(np.asarray(t)+.01,'Mars')-m.graha(np.asarray(t)-.01,'Mars'))/.02
def neg_windows(m,bands,step,method):
    f=(lambda t:m.native_bhukti(t,'Mars')) if method=='native' else (lambda t:fd(m,t))
    result=[]
    for l,h in bands:
        g=np.linspace(l,h,max(2,math.ceil((h-l)/step)+1));v=f(g)
        cuts=[l,h]
        for i in np.flatnonzero((v[:-1]<0)!=(v[1:]<0)):
            a,b=map(float,g[i:i+2]);s=bool(v[i]<0)
            for _ in range(40):
                x=(a+b)/2
                if bool(f(x)<0)==s:a=x
                else:b=x
            cuts.append((a+b)/2)
        cuts=sorted(set(cuts))
        for a,b in zip(cuts,cuts[1:]):
            if b>a and f((a+b)/2)<0:result.append([a,b])
    return result
out=[]
for r in D['rows']:
    i=r['family'];slow,sign,anchor=map(int,r['seed'].split(':'))
    m=FreePhase('table',sign,anchor,slow,float(np.degrees(EPS)))
    a=r['life'];p=meet(a['J'],a['Mars']);tr=meet(p,a['S'])
    x={}
    for name in ['native','fd']:
        coarse=neg_windows(m,p,.03125,name);fine=neg_windows(m,p,.015625,name)
        err=max([abs(a-b) for q,s in zip(coarse,fine) for a,b in zip(q,s)] or [0.0]) if len(coarse)==len(fine) else None
        x[name]=dict(intervals=fine,stable=err is not None and err<.002,max_endpoint_delta_days=err,triples=meet(fine,a['S']),war_pairs=meet(fine,[D['war_window']]))
    row=dict(family=i,position_pairs=p,position_triples=tr,
             position_pairs_war=meet(p,[D['war_window']]),
             SS_position_pairs=meet(p,[r['broad_SS_observation_hull']]),
             VJ_position_pairs=meet(p,[r['broad_VJ_observation_hull']]),**x)
    if i==5:row['K_neighbor_lookup']={b:ray_lookup(m,r['K_t'],b) for b in BODIES}
    out.append(row)
    print(i,'pos',len(p),'triples',len(tr),'retro',len(x['native']['intervals']),'FD',len(x['fd']['intervals']),'stable',[x[n]['stable'] for n in x])
summary=dict(position_pairs=sum(len(r['position_pairs']) for r in out),position_triples=sum(len(r['position_triples']) for r in out),
    native_retro_pairs=sum(len(r['native']['intervals']) for r in out),fd_retro_pairs=sum(len(r['fd']['intervals']) for r in out),
    native_triples=sum(len(r['native']['triples']) for r in out),fd_triples=sum(len(r['fd']['triples']) for r in out),
    SS_chronology_pairs=sum(len(r['SS_position_pairs']) for r in out),VJ_chronology_pairs=sum(len(r['VJ_position_pairs']) for r in out),
    unstable=[[r['family'],n] for r in out for n in ['native','fd'] if not r[n]['stable']])
(P/'pair_refinement.json').write_text(json.dumps(dict(summary=summary,rows=out),indent=2,allow_nan=False))
print(summary)

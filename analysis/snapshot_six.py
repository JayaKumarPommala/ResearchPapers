"""Prepare an additive snapshot from raw files. Pass a cache directory and the previous geological series CSV. Requires pandas and openpyxl."""
import sys,hashlib,json
import pandas as pd
from pathlib import Path
src=Path(sys.argv[1])
out=Path('docs/six')
out.mkdir(exist_ok=True)
w=pd.read_csv('docs/flood/windows.csv')
w=w[w.Boundary.str.contains('→')].reset_index(drop=True)
m=pd.read_csv(src/'macrostrat.csv')
o=pd.read_excel(src/'o2.xlsx')
s=pd.read_csv(src/'sedflux_vs_marinebio.csv')
a=pd.read_csv(sys.argv[2])
a=a[a.id=='Sulfate']
counts=[];samples=[];kept=[];bins=[]
for i,r in w.iterrows():
    j=i+1
    lo,hi=r.Younger_Ma,r.Older_Ma
    f,g=('anc','old.csv') if j<5 else ('sil','mid') if j==5 else ('apt','young')
    z=pd.read_csv(src/f,skiprows=2)
    x=z[(z.min_ma<=hi)&(z.max_ma>=lo)].drop_duplicates('collection_no')
    y=x[(x.min_ma>=lo)&(x.max_ma<=hi)]
    u=pd.read_csv(src/g,low_memory=False)
    u=u[u.collection_no.isin(x.collection_no)]
    v=u[u.collection_no.isin(y.collection_no)]
    def mode(col):
        p=col.dropna().str.strip('"').value_counts()
        return f'{p.index[0]} ({p.iloc[0]})'
    counts.append([j,len(x),x.cc.nunique(),round((x.max_ma-x.min_ma).median(),3),len(y),len(u),u.genus.nunique(),len(v),v.genus.nunique(),mode(x.lithology1),mode(x.environment),len(x[~x.collection_no.isin(u.collection_no)])])
    for row in y.itertuples():
        b=v[v.collection_no==row.collection_no]
        kept.append([row.collection_no,row.formation,row.early_interval,row.max_ma,row.min_ma,row.lat,row.lng,row.lithology1.strip('"'),row.environment,row.reference_no,len(b),b.genus.nunique()])
    for k,name in [(1,'older'),(0,'inside'),(-1,'younger')]:
        def mask(t):return t.between(lo+1.728*k,hi+1.728*k)
        for row in m[mask(m.Time)].itertuples():
            samples.append([j,name,row.Time,'Macrostrat',row.Coverage,row.Volume])
        for row in o[mask(-o.Time)].itertuples():
            samples.append([j,name,-row.Time,'atmosphere',row.Mid,row.Min,row.Max])
        for row in s[mask(-s.iloc[:,0])].itertuples(index=False):
            samples.append([j,name,-row[0],'flux',row[1],row[2]])
    for row in a.iloc[(a.age-(lo+hi)/2).abs().argsort()[:2]].itertuples():
        bins.append([j,row.age,row.y,25])
def save(name,cols,rows):
    pd.DataFrame(rows,columns=cols.split()).to_csv(out/(name+'.csv'),index=False)
save('fossils','id overlap country_codes median_span_Myr contained occurrences genus_labels contained_occurrences contained_genus_labels modal_lithology modal_environment unmatched_collections',counts)
save('sites','collection_no formation interval older_Ma younger_Ma latitude longitude lithology environment reference_no occurrences genus_labels',kept)
save('samples','id period Ma series coverage_or_MidO2_or_flux volume_or_MinO2_or_family_curve MaxO2',samples)
save('sulfate','id representative_Ma delta_prime_17O_permil bin_Myr',bins)
n=json.loads((src/'nasaCMR').read_text())['feed']['entry']
save('nasa','product concept start end',[[t['short_name'],t['id'],t['time_start'][:10],t.get('time_end','')[:10]] for t in n if t['short_name'] in ['NASA_SSH_GMSL_INDICATOR','JPL_RECON_GMSL','MERGED_TP_J1_OSTM_OST_GMSL_ASCII_V52']])
urls={'nasaCMR':'https://cmr.earthdata.nasa.gov/search/collections.json?keyword=global%20mean%20sea%20level&page_size=100'}
for f,g,i,j in [('anc','old.csv',540,2100),('sil','mid',427,433),('apt','young',119,125)]:
    for file,kind,fields in [(f,'colls','coords,loc,lith,env,strat'),(g,'occs','class,genus,coords')]:
        urls[file]=f'https://paleobiodb.org/data1.2/{kind}/list.csv?min_ma={i}&max_ma={j}&show={fields}'
for t in json.loads(Path(sys.argv[3]).read_text()):
    if t['file'] in ['macrostrat.csv','o2.xlsx','sedflux_vs_marinebio.csv']:
        urls[t['file']]=t['url']
        assert hashlib.sha256((src/t['file']).read_bytes()).hexdigest()==t['sha256']
save('sources','input sha256 url',[[f,hashlib.sha256((src/f).read_bytes()).hexdigest(),url] for f,url in urls.items()]+[['series.csv',hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest(),'Vedic Discovery geology archive, 25 Myr sulfate medians from Wang et al. 2025']])

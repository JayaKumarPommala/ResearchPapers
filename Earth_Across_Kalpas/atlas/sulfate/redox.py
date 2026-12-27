"""python redox.py 005_Seng_Ludik_Rev.pdf (requires pdftotext -layout).
From https://eprints.whiterose.ac.uk/id/eprint/124177/3/005_Seng_Ludik_Rev.pdf
Checks the four Table 2 cores and the existing non-Cuddapah sulfate windows.
"""
from pathlib import Path
from statistics import median
import csv,json,hashlib,subprocess,sys
root=Path(__file__).resolve().parent
def read(name):
    with (root/name).open() as f:return list(csv.DictReader(f))
def save(name,rows):
    with (root/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
config=json.loads((root.parent/'data/freeze.json').read_text())
A,B=config['targets_Ma']
widths=sorted([config['primary_half_width_Myr'],*config['sensitivity']])
assert [A,B,widths]==[1972.949127,1955.885127,[5,10,20]]
def inside(age,t,w):return t-w<=age<t+w
def extract(pdf):
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='73ac2596814700b49d0c2682dce7f664349ecf21524548e0d01c11ab8ea1a9df'
    table=subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode().split('Table 2. Geochemical data.')[1]
    samples=[]
    for line in table.splitlines():
        p=line.split()
        if not p or p[0] not in ['C-175','C-5190','Strat2','EBA2']:continue
        # Missing FeOx or HCl shifts printed ratios. Other blanks follow the ratios.
        if (p[0],p[1]) in [('C-175','38.4'),('C-5190','156.0'),('C-5190','245.0')]:
            p.insert(8 if p[0]=='C-175' else 11,'')
        hr,py=map(float,p[14:16])
        assert (0<=hr<=1 or (p[:2]==['C-175','96.9'] and hr==1.03)) and 0<=py<=1,p
        samples.append(dict(row=len(samples)+1,core=p[0],depth_m=p[1],Mo_ppm=p[5],d98Mo_NIST_plus025_permil=p[3],
            FeHR_FeT=p[14],Fepy_FeHR=p[15],passes=int(hr>0.38 and py>=0.7)))
    assert len(samples)==62
    save('shales.csv',samples)
if __name__=='__main__':extract(Path(sys.argv[1]))
samples=read('shales.csv')
stats=[]
for key in ['C-175','C-5190','Strat2','EBA2']:
    rows=[s for s in samples if s['core']==key]
    stats.append(dict(core=key,n=len(rows),passes=sum(int(s['passes']) for s in rows),
      Mo=median(float(s['Mo_ppm']) for s in rows),delta=median(float(s['d98Mo_NIST_plus025_permil']) for s in rows)))
ages=[]
for label,age,error,kind in [
 ('Jangozero · Ru1104',1975.3,2.8,'Flow interpretation'),
 ('Kondopoga · Ru1106',1967.6,3.5,'Detrital maximum'),
 ('Konchezero',1963,6,'Sill crystallization'),
 ('Pazha · Ru1108',1961.6,5.1,'Intrusive gabbro'),
 ('Lebeshchina · 1114-2',1956,5,'Quartz dolerite'),
 ('Timeball Hill · EBA2',2320,None,'Approximate formation label'),
 ('Sengoma · Strat2',2150,None,'Approximate formation label'),
 ('Franceville · FD',2083,6,'Nearby tuff'),
 ('Upper Zaonega · both cores',2060,None,'Legacy label only'),
 ('Belcher · sulfate',2017,None,'Compilation age'),
 ('Tulomozero · sulfate',2000,None,'Compilation age'),
 ('Gibraltar · Canada',1890,None,'Approximate formation label'),
 ('Wollogorang · Australia',1730,None,'Outside frozen domain')]:
    row=dict(record=label,age_Ma=age,error_Myr=error,kind=kind)
    for k,t in zip('AB',[A,B]):
        row[k+'_offset']=round(age-t,6)
        row[k+'_reported_interval']=int(abs(age-t)<=error) if error else ''
        for w in widths:row[k+str(w)]=int(inside(age,t,w))
    ages.append(row)
controls=read('controls.csv')
remaining=[float(x['age']) for x in read('../data/context.csv') if x['id']=='Sulfate' and float(x['age'])!=1950]
assert len(remaining)==7
tests=[]
for k,t in zip('AB',[A,B]):
    for w in widths:
        field=k+str(w)
        selected=[s for s in read('samples.csv') if s['basin']!='Cuddapah' and inside(float(s['age_Ma']),t,w)]
        frozen,=[x for x in read('windows.csv') if x['label']==k and int(x['half_width'])==w]
        assert len(selected)==int(frozen['outside_Cuddapah'])==sum(inside(a,t,w) for a in remaining)==0
        grid=[float(c['center_Ma']) for c in controls if int(c['half_width'])==w]
        pair=[ages[i]['age_Ma'] for i in [0,4]]
        tests.append(dict(target=k,width=w,low=round(t-w,6),high=round(t+w,6),pair=sum(inside(a,t,w) for a in pair),
            other_centres=sum(x[field] for x in ages[5:]),sulfate=len(selected),
            grids_with_remaining_sulfate=sum(any(inside(a,c,w) for a in remaining) for c in grid),grids=len(grid)))
if __name__=='__main__':
    save('dates.csv',ages)
    save('exclusion.csv',tests)
    print(stats)
    print([s for s in samples if s['Fepy_FeHR']=='0.70'])

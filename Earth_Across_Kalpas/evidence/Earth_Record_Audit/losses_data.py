from pathlib import Path
import pyreadr,pandas as pd,numpy as np,openpyxl
f=pyreadr.read_r('work/sepkoski.rda')['sepkoski']
f=f[f.max_ma>f.min_ma]
for dt in (5,10):
 rows=[]
 for a in np.arange(0,500,dt):
  cross=(f.max_ma>=a+dt)&(f.min_ma<a+dt)
  ends=cross&(f.min_ma>=a)&(f.min_ma>0)
  rows.append((a+dt/2,cross.sum(),ends.sum()))
 pd.DataFrame(rows,columns=['age','exposed','lost']).to_csv(f'data/loss{dt}.csv',index=False)
s=openpyxl.load_workbook('work/orog6.xlsx',read_only=True,data_only=True).worksheets[2]
a=pd.DataFrame(s.iter_rows(min_row=2,max_col=21,values_only=True)).iloc[:,[3,4,15,20]]
a.columns=['age','err','area','group'];a=a.apply(pd.to_numeric,errors='coerce').dropna(subset=['age','group'])
a[a.age<500].to_csv('data/igneous.csv',index=False)

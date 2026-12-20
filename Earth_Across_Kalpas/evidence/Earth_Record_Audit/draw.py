import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
D=Path('results')
s=pd.read_csv('data/belts.csv');x=s.age_Ma
ink='#182e40';sea='#00766F';blue='#23699a';rust='#ab502c';grey='#506274'
plt.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'xtick.color':grey,'ytick.color':grey,'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
f,axes=plt.subplots(3,1,figsize=(13.2,9.5),sharex=True)
f.subplots_adjust(left=.076,right=.961,bottom=.163,top=.805,hspace=.56)
f.text(.075,.934,'Ice, continental collisions and marine fossil losses',weight='bold',fontsize=23)
f.text(.076,.889,'Each panel uses the same geological ages. The shaded intervals mark evidence of ice in the reconstruction.',fontsize=13,color=grey)
for i,ax in enumerate(axes):
 ax.set_xlim(520,0);ax.set_xticks(np.arange(500,-1,-50));ax.tick_params(length=0,pad=6)
 ax.grid(axis='y',color='#dae3e8',lw=.7)
 for t in x[s.ice_extent>0]:ax.axvspan(t-2.5,t+2.5,color='#e5eff8',lw=0)
 ax.set_axisbelow(True)
 ax.set_title(['Collision zones within 15° of the equator  ·  thousand km','Ice extent  ·  degrees from the pole','Marine genera with last appearances in each 5 Myr interval  ·  % of those present at its start'][i],loc='left',weight='bold',pad=10,fontsize=13)
axes[0].plot(x,s.within_15_suture/1000,lw=2.4,color=sea)
axes[0].set_yticks([0,4,8,12]);axes[0].set_ylim(0,14)
axes[1].fill_between(x,0,s.ice_extent,color=blue,alpha=.75);axes[1].plot(x,s.ice_extent,color=blue,lw=1.6)
axes[1].set_yticks([0,20,40]);axes[1].set_ylim(0,62)
for a,t in [(445,'445 Ma'),(300,'300 Ma'),(5,'Recent')]:
 axes[1].text(a if a!=5 else 0,53,t,ha='center' if a!=5 else 'right',weight='bold',color=blue,fontsize=10)
a=pd.read_csv('data/loss5.csv');axes[2].bar(a.age,100*a.lost/a.exposed,width=4.15,color=rust)
axes[2].set_ylim(0,92);axes[2].set_yticks([0,25,50,75])
for u,y,label in [(252.5,79,'End-Permian'),(67.5,55,'End-Cretaceous')]:
 axes[2].text(u,y,label,ha='center',color=rust,fontsize=10,weight='bold')
axes[2].set_xlabel('Millions of years ago  ·  older on the left',labelpad=8)
f.text(.075,.048,'Source data    Macdonald et al. (2019) and Sepkoski (2002). Fossil ranges are rounded to stratigraphic intervals.\nThe fossil panel starts at 500 Ma. A last appearance can reflect sampling or preservation as well as extinction.',fontsize=10.6,color=grey,linespacing=1.45)
f.savefig('Earth_Record.png',dpi=165)
plt.close(f)
f,ax=plt.subplots(2,1,figsize=(13,7),sharex=True);f.subplots_adjust(top=.76,bottom=.22,left=.075,right=.95,hspace=.53)
f.text(.075,.91,'Do geological changes cluster at the seven starts?',weight='bold',fontsize=22)
f.text(.075,.853,'The line averages change ranks across six geological groups. Dots show the nearest tested boundary to each start.',color=grey,fontsize=12)
for a,dt in zip(ax,[25,50]):
 d=pd.read_csv(D/f'changes_deep{dt}.csv')
 u=pd.read_csv(D/'boundaries.csv').query('dt==@dt')
 a.plot(d.age,d.score,color=sea,lw=1.9)
 for v in u.start:a.axvline(v,color=rust,ls=':',lw=1,alpha=.75)
 a.scatter(u.nearest,u.score,color=rust,s=55,zorder=5,edgecolor='white')
 a.axhline(.5,color=grey,lw=.8,alpha=.5);a.set_ylim(.1,.9);a.set_xlim(2000,0);a.set_yticks([.2,.5,.8]);a.set_title(str(dt)+' million year bins',loc='left',weight='bold',fontsize=13)
 a.tick_params(length=0)
ax[1].set_xlabel('Millions of years ago',labelpad=10)
f.text(.075,.058,'Vertical guides use the fixed Manvantara starts. With all seven dates moved together and kept within the record,\n46.7% of placements scored as high in the first panel and 100% in the second. The time bins limit resolution.',fontsize=11,color=grey,linespacing=1.5)
f.savefig('Boundary_check.png',dpi=160)

"""Build opening chronology from the immutable text register and fixed dates."""
import csv,html,json
from pathlib import Path
d=Path('docs')
out=d/'origins'
out.mkdir(exist_ok=True)
reg={int(r['id']):r for r in csv.DictReader(open(d/'texts/combined.csv'))}
A,B=[round(t*1e6) for t in json.loads((d/'data/freeze.json').read_text())['targets_Ma']]
Y=4320000
K=1000*Y
J=1728000
M=71*Y
assert 14*M+15*J==K
assert 6*M+7*J+27*Y+J+1296000+864000+5127==A
assert A-B==474*100*360
assert 720*K*100==311040000000000
starts=[(name,A+i*K) for i,name in enumerate(['Current day begins','Previous night begins','Previous day begins','Earlier night begins','Earlier day begins'])]
with open(out/'boundaries.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['Traditional boundary','Years before reference','Ga before reference'])
 for label,t in starts:w.writerow([label,t,t/1e9])
def record(i):
 r=reg[i]
 return (r['source'],r['number'],r['text'],r['translation'],r['edition'])
vp='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_viSNupurANa.htm'
extra={
 'v41':('Viṣṇu Purāṇa','1.7.41','नैमित्तिकः प्राकृतिकस्तथैवात्यन्तिको द्विज । नित्यश्च सर्वभूतानां प्रलयो ऽयं चतुर्विधः ॥','O twice-born one, the dissolution of beings is fourfold — occasional, elemental, ultimate and continual.',vp),
 'v42':('Viṣṇu Purāṇa','1.7.42','ब्रह्मो नैमित्तिकस्तत्र च्छेतेयं जगतीपतिः । प्रयाति प्राकृतं चैव ब्रह्मण्डं प्रकृतौ लयम् ॥','The occasional belongs to Brahmā and involves the world-lord’s repose. In elemental dissolution the cosmic egg resolves into nature. The first line is difficult in this electronic witness. This rendering follows the sense of the parallel at 1.3.24–25.',vp),
 'v43':('Viṣṇu Purāṇa','1.7.43','ज्ञानादात्यन्तिकः प्रोक्तो योगिनः परमात्मनि । नित्यः सदैव भूतानां यो विनाशो दिवानिशम् ॥','The yogin’s ultimate dissolution in the highest self comes through knowledge. The passing of beings day and night is continual dissolution.',vp),
 'k23':('Bhāgavata Purāṇa','12.2.23','यदावतीर्णो भगवान् कल्किर्धर्मपतिर्हरिः । कृतं भविष्यति तदा प्रजासूतिश्च सात्त्विकी ॥','When Hari, guardian of dharma, has descended as Kalki, Kṛta will come, and the generation of offspring will be marked by sattva.', 'https://vedabase.io/en/library/sb/12/2/23/')}
groups={'ladder':[30,31,32,33,437,438,439,440,441,442,443,444,445,446,447,448,449],'kalpa':[37,38,39,40,41,42,43],'three':[96,97],'four':['v41','v42','v43',321],'change':[317,318,319,320],'night':[285,286,287,288,289,686,687],'fish':['k23',229,253,254,255,256,257,259],'motion':[459,690,688,689]}
s=Path('analysis/origins.html').read_text()
with open(out/'readings.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['Topic','Record','Source','Location','Sanskrit','English','Edition'])
 for name,ids in groups.items():
  content=''
  for i in ids:
   item=extra[i] if i in extra else record(i)
   w.writerow([name,i,*item])
   source,verse,sa,en,url=map(html.escape,item)
   content+=f'<article class="originverse"><a href="{url}">{source} · {verse}</a><p lang="sa">{sa}</p><p>{en}</p></article>'
  s=s.replace('@'+name+'@',content)
s=s.replace('@boundaries@',''.join(f'<tr><td>{label}</td><td>{t/1e9:.6f}</td></tr>' for label,t in starts))
s=s.replace('@progress@',f'{100*A/K:.2f}')
(out/'sections.html').write_text(s)

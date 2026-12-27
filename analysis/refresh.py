"""Regenerate the static atlas with no build-time web services."""
from pathlib import Path
import pandas as pd
import re,html,json
root=Path(__file__).resolve().parents[1];out=root/'docs';src=root/'atlas'
def read(n):return (src/n).read_text(encoding='utf8')
def rows(n):return pd.read_csv(out/'data'/(n+'.csv')).to_json(orient='records')
def options(a):return ''.join(f'<option value="{k}">{v}</option>' for k,v in a)
chapters=dict(re.findall('<section id="([^"]+)">(.*?)</section>',read('original.html')+read('study.html'),re.S))
books=[];verses='';jump=[]
for i,line in enumerate(read('verses.txt').splitlines(),1):
 book,num,path,sa,en,note=line.split('|')
 if book not in books:books.append(book)
 jump.append(('v'+str(i),book+' '+num))
 verses+=f'<div class="verse" id="v{i}" data-book="{book}"><a href="#v{i}">{book} {num}</a> · <a href="https://sa.wikisource.org/wiki/{path}">Edition ↗</a><p class="sa" lang="sa">{sa}</p><p class="en">{en}</p><small class="en">{note}</small></div>'
chapters['reader']=f'''<div class="k">Original text and translation</div><h2>Sanskrit reader</h2><p>Selected passages and half-verses. English renderings and interpretive notes distinguish each source. Spacing and punctuation are normalized. The linked transcriptions are not a manuscript collation.</p>
<div class="controls readerbar"><input type="search" id="query" placeholder="Search Sanskrit or English…" aria-label="Search verses"><select id="source" aria-label="Filter source"><option value="">All sources</option>{options((b,b) for b in books)}</select><select id="mode" aria-label="Reading mode"><option value="parallel">Parallel</option><option value="sanskrit">Sanskrit</option><option value="english">English</option></select><label>Sanskrit size <input id="size" type="range" min="18" max="38" value="23"></label><select id="jump" aria-label="Jump to passage"><option value="">Jump to passage</option>{options(jump)}</select></div><output id="count"></output><div id="passages">{verses}</div>'''
from extension import augment,mineral
mineral(None,src,out)
db=['search-audit','onega']+sorted(p.stem for p in (out/'data').glob('clean-*.csv'))+['epochs','blocks','ranks','sensitivity','contrasts','halves','ds24','studies','profile','paired','changes','regions','omit','nearest','summary','context']
chapters['datasets']=f'''<div class="k">Numerical archive</div><h2>Dataset viewer</h2><p>Preview up to 100 rows and download the full CSV. The six original shifted-control files remain in the <a href="https://github.com/JayaKumarPommala/ResearchPapers/tree/research/varaha-kalpa-geology/docs/data">GitHub archive</a>.</p><div class="controls"><select id="dataset" aria-label="Dataset">{options((v,v+'.csv') for v in db)}</select><button id="load">Load first 100 rows</button><a id="download" download>Download CSV</a></div><output id="total"></output><div class="table" id="preview" tabindex="0" style="max-height:540px"></div><h3>Reading the columns</h3><p>Files prefixed clean- exclude DS24. Unprefixed tables preserve the original baseline. Width is the half-window in Myr for the new tests. Dual and strict are fractions with low Lu and low normalized Lu/Dy. Balanced gives each reference equal weight. Soft uses age-probability weights. Sample and ign summarize per-sample εHf for detrital and igneous material. The first two rows in contrasts and ds24 are A and B. Remaining rows are control blocks. The profile includes target-adjacent bins excluded from controls.</p>'''
epochs=pd.read_csv(out/'data/epochs.csv')
for label,title,details in [('A','Kalpa opening','The older-crust signal is strongest in detrital samples. Five of six mineral matches come from DS24. Removing this rock leaves one of 55. There is no increase in modelled upper terrain across the date.'),('B','Planetary reckoning','The later interval shows low igneous sample εHf as well as high reconstructed terrain. Five of ten mineral matches come from DS24. Its exclusion leaves five of 58. The median and high end of the terrain distribution are different measures.')]:
 a=epochs[epochs.label==label];e=a[a.width==10].iloc[0]
 table=''.join(f'<tr><td>±{x.width} Myr</td><td>{x.sample:.3f}</td><td>{x.ign:.3f}</td><td>{x.hits}/{x.n}</td><td>{x.soft:.2%}</td></tr>' for x in a.itertuples())
 chapters['epoch'+label]=f'''<div class="k">Independent test {label}</div><h2>{title} · {e.age:,.6f} Ma</h2><p>{details}</p><table><tr><th>Window</th><th>Detrital εHf</th><th>Igneous εHf</th><th>Mineral matches</th><th>Age weighted</th></tr>{table}</table><p>Both isotope columns use sample medians. The ±10 Myr window contains {e.studies} trace studies and {e.n} analyses, of which {e.spans_both} have reported age ranges that cover both dates.</p><h3>What changes across the date?</h3>'''
 j=0 if label=='A' else 1
 chapters['epoch'+label]+=['<p>In the older half 2/29 meet the mineral criteria. In the younger half 4/33 do. The increase of 5.22 percentage points falls to approximately zero with equal study weighting. Among 32 comparison blocks, 15 show an absolute raw change at least as large.</p>','<p>In the older half 4/32 meet the mineral criteria. In the younger half 6/33 do. The increase of 5.68 percentage points compares with 14 of 32 blocks having changes at least that large in magnitude. It does not securely date a new mountain belt.</p>'][j]+'<p><a href="#explorer">Compare the full distribution</a> · <a href="#errors">Inspect the reported errors</a></p>'
chapters['files']+='<h3>Mineral and isotope audit</h3><p><a href="https://github.com/JayaKumarPommala/ResearchPapers/blob/research/varaha-kalpa-geology/analysis/roots.py">Source code and checksums</a> · <a href="https://github.com/cverdel/zircon_petrochronology/tree/dd7da35e477fee208fa1b04e0d023e107b5e42c8">Verdel v0 trace compilation</a> · <a href="#datasets">Browse the tables</a></p><p>Verdel compiles multiple published studies. DS24 refers to Bold et al. 2016 Lith in this compilation. Our trace classifications are exploratory. No root chronology was fitted to the Sanskrit dates. The site retains the original analysis alongside the new non-overlapping controls.</p>'
groups=[('Start here',[('overview','Overview'),('dates','Fixed chronology'),('explorer','Geological explorer')]),('Sanskrit & sources',[('reader','Sanskrit reader'),('uddhara','Pṛthivī Uddhāra'),('giri','Giricayana'),('texts','Parallel readings'),('ss','Sūrya Siddhānta')]),('Crust & minerals',[('reworking','Crustal reworking'),('roots','Mountain roots'),('rocks','Oceans, fossils & oxygen')]),('Independent tests',[('epochA','A · Kalpa opening'),('epochB','B · SS reckoning'),('tests','Paired controls')]),('Astronomy',[('moon','Earth–Moon reconstruction')]),('Research library',[('datasets','Dataset viewer'),('files','Sources & code')])]
subs={'reader':[(v,b) for v,b in jump if v in ('v1','v2','v3','v7','v8','v14','v18')],'roots':[('screen','Lu and Dy screen'),('ds24','Mongolia · DS24'),('errors','Age uncertainty')],'reworking':[('isotopes','Hafnium isotopes'),('weighting','Regional sensitivity')],'explorer':[('profile','700 Myr profile')]}
extra=augment(src,out,chapters,groups,subs)
nav='';main=''
for i,(group,items) in enumerate(groups):
 nav+=f'<div class="groupbox"><button class="group" aria-expanded="false" aria-controls="group{i}">{group}</button><div class="links" hidden id="group{i}">'
 for k,name in items:
  btn=children=''
  if k in subs:
   btn=f'<button class="child" aria-label="Subtopics for {name}" aria-expanded="false" aria-controls="sub{k}"></button>'
   children=f'<div class="subs" id="sub{k}" hidden>'+''.join(f'<a href="#{v}">{b}</a>' for v,b in subs[k])+'</div>'
  nav+=f'<div class="entry" data-key="{k}"><div class="navrow"><a data-group="{group}" data-section="{k}" href="#{k}">{name}</a>{btn}</div>{children}</div>'
  body=re.sub(r'<div class="k">0\d &nbsp; ','<div class="k">',chapters[k])
  main+=f'<section id="{k}">{body}</section>'
 nav+='</div></div>'
assert len(chapters)==main.count('<section')
tables='{'+','.join('"'+k+'":'+rows(k) for k in db)+'}'
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Varāha | Research atlas</title><style>{read('base.css')}{read('atlas.css')}</style></head>
<body><div class="shell" id="shell"><div class="rail"><div class="brand"><a href="#overview"><span class="mark">व</span><span><strong>Varāha</strong><small>Pṛthivī · Research atlas</small></span></a><button id="menu-toggle" aria-controls="atlas-nav" aria-expanded="false">☰ Menu</button></div><nav id="atlas-nav" aria-label="Research navigation"><input type="search" id="nav-search" aria-label="Search research menu" placeholder="Find a topic…">{nav}<p hidden id="notice">No matching topic</p></nav></div>
<div class="content"><div class="top"><div class="barhead"><button id="hide" aria-controls="atlas-nav"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" style="width:20px;display:block"><rect x="2" y="4" width="20" height="16" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M9 4v16" stroke="currentColor" stroke-width="2"/></svg></button><span id="active">Start here / Overview</span></div><small>VARĀHA · EARTH HISTORY</small><div id="progress"></div></div><main>{main}<div class="pager"><a id="prev"></a><a id="next"></a></div></main></div></div>
<script>const DB={tables};
const data=DB.summary;
{read('baseline.js')}
{extra}
{read('atlas.js')}
</script></body></html>'''
(out/'index.html').write_text(page,encoding='utf8')

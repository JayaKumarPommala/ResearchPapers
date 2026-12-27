from html import escape
import json,pandas as pd
def augment(src,out,chapters,groups,subs):
 read=lambda name:(src/name).read_text()
 data=lambda name:pd.read_csv(out/'data'/('clean-'+name+'.csv'))
 links,records=json.loads(read('corpus.json'))
 q=json.loads(read('witnesses.json'))
 notes={}
 for row in read('notes.txt').splitlines():
  k,i,v=row.split(' ',2);notes.setdefault(k,{})[int(i)]=v
 anchors={};corpus=[];booklist=[];jumps=[];ranges={}
 for k,b,n,t in records:
  num=int(n.split('.')[-1]);j=max(i for i in notes[k] if i<=num)
  key=k.replace('.','-')+'-'+str(num)
  if b not in booklist:booklist.append(b)
  url=links[k[:2] if k.startswith(('vp','bp')) else k]
  if num==j:
   anchors[k,j]=key
   ranges[key]=[b,n,n,notes[k][j],url]
  ref=anchors[k,j];ranges[ref][2]=n
  corpus.append([key,b,n,t,ref])
 assert len(ranges)==sum(map(len,notes.values()))
 base='https://github.com/JayaKumarPommala/ResearchPapers/blob/fba736dfb0651d89122051286ca1aa0de775a7db/'
 def dist(x):return x[1]+('–'+x[2].split('.')[-1] if x[2]!=x[1] else '')
 def link(key):
  a=ranges[key];return f'<a href="#{key}">{a[0]} {dist(a)}</a>'
 for a in ['Earth across kalpas','Dhruva supplement']:booklist.append(a)
 for i,((name,t,path),note) in enumerate(zip(q,read('witness-notes.txt').splitlines(),strict=True)):
  key='paper'+str(i+1);b=booklist[-2 if i<11 else -1];ranges[key]=[b,name,name,note,base+path]
  corpus.append([key,b,name,t,key])
 english=json.loads(read('english.json'))
 assert len(corpus)==581 and set(english)=={row[0] for row in corpus} and all(t.strip() for t in english.values())
 meta=json.dumps([corpus,ranges,english],ensure_ascii=False)
 opt=''.join(f'<option value="{key}">{x[0]} {dist(x)}</option>' for key,x in ranges.items())
 bookopt=''.join(f'<option value="{b}">{b}</option>' for b in booklist if b not in ['Ṛgveda','Taittirīya Saṃhitā','Viṣṇu Purāṇa','Vāyu Purāṇa','Brahmāṇḍa Purāṇa','Liṅga Purāṇa','Matsya Purāṇa'])
 bar=chapters['reader'].split('<div class="controls readerbar">')[1]
 bar=bar.replace('</select>',bookopt+'</select>',1).replace('Jump to passage</option>','Jump to passage</option>'+opt).replace('id="passages">','id="passages"><div id="fulltext"></div><h3 id="extracts">Earlier annotated selections · 19</h3>')
 chapters['reader']=f'''<div class="k">Text in context · {len(records)} numbered entries</div><h2>From submerged Earth to mountains</h2><p>Start at {link('vp1-4-12')} or {link('vayu-23')}. Read in source order within each passage. Each entry has its own English translation. The expandable notes explain the surrounding passage. Where a Sanskrit sentence crosses a verse boundary, read the English lines together. Uncertain renderings are marked. These working translations have not received independent philological review. The last two source filters reproduce all 39 block quotations in both reference papers in their paper order, including fragments and commentary.</p><p>Devanagari follows Wikisource or the linked Sanskrit edition. GRETIL IAST is converted to Devanagari with normalized word division and punctuation. Its numbering sometimes differs from the papers. Taittirīya 7.1.5 is the opening prose selection. Āryabhaṭa retains segmented forms. These are digital witnesses with occasional suspect readings. <a href="#sequence">Compare actions across texts</a> · <a href="#register">Final table</a></p><div class="controls readerbar">'''+bar
 chapters['sequence']=read('sequence.html')
 chapters['overview']=chapters['overview'].replace('href="#reader"><strong>19</strong>Sanskrit passages','href="#reader"><strong>542</strong>Text entries').replace('href="#roots"><strong>2,090</strong>Lu and Dy analyses','href="#cratons"><strong>114</strong>Mapped provinces').replace('<h2>One rock changes the comparison</h2>','''<h2>What can be dated?</h2><p lang="sa" style="font:24px/1.8 serif;color:#844510">त्वयाहमुद्धृता पूर्वं त्वन्मयाहं जनार्दन ।</p><p>“You raised me before.” Earth remembers an earlier rescue in <a href="#vp1-4-13">Viṣṇu 1.4.13</a>. The later verbs distinguish raising, levelling and building. The rocks record several episodes of deep burial, heating and cooling. Neither fixed date identifies a simultaneous worldwide reconstruction.</p><div class="grid2"><article><h3><a href="#sequence">Read the sequence →</a></h3>Follow each action across witnesses, then open the complete surrounding verses in the reader.</article><article><h3><a href="#minerals">Examine the mineral ages →</a></h3>Compare garnet growth, rutile cooling and metamorphic localities. <a href="#register">See all results</a>.</article></div><h2>Why exclude DS24?</h2>''')
 chapters['explorer']=chapters['explorer'].replace('Choose a measurement','DS24 is removed before every calculation here. Choose a measurement')
 for name in ['roots','reworking','tests']:
  chapters[name]='<aside>Earlier baseline retained for comparison. Use the <a href="#explorer">DS24-free explorer</a> and <a href="#cratons">province tests</a> for the current results.</aside>'+chapters[name]
 clean=data('epochs')
 for l in 'AB':
  e=clean[(clean.label==l)&(clean.width==10)].iloc[0]
  title=['Kalpa opening','Planetary reckoning'][int(l=='B')]
  x=clean[clean.label==l]
  table=''.join(f'<tr><td>±{r.width}</td><td>{r.sample:.3f}</td><td>{r.ign:.3f}</td><td>{r.hits}/{r.n}</td><td>{r.balanced:.2%}</td><td>{r.soft:.2%}</td></tr>' for r in x.itertuples())
  h=data('halves');h=h[(h.label==l)&(h.width==5)]
  a,b=[h[h.side==s].iloc[0] for s in ('older','younger')]
  chapters['epoch'+l]=f'''<div class="k">DS24 excluded · {l}</div><h2>{title} · {e.age:,.6f} Ma</h2><p>The primary interval contains {e.n} analyses across {e.studies} references. The reported age ranges of {e.spans_both} span both centres. Nine central ages fall inside both primary windows. Testing the dates separately does not make the samples statistically independent.</p><table><tr><th>Half-width Myr</th><th>Detrital εHf</th><th>Igneous εHf</th><th>Hits</th><th>Equal studies</th><th>Age weighted</th></tr>{table}</table><p>Moving from the older to the younger half of the primary window, the count changes from {a.hits}/{a.n} to {b.hits}/{b.n}. The raw change is {100*(b.dual-a.dual):+.2f} percentage points and the equal-study change is {100*(b.balanced-a.balanced):+.2f} points. Each half has its own study mix.</p><p><a href="#explorer">Compare control blocks</a> · <a href="#cratons">Check sample coverage</a> · <a href="#minerals">Test direct clocks</a></p>'''
 chapters['minerals']=read('mineral.html')+mineral(data,src,out)
 chapters['cratons']=read('cratons.html')
 chapters['register']='''<div class="k">Consolidated evidence</div><h2>Final comparison tables</h2><p><a href="#unitRows">All provinces</a> · <a href="#minRows">Direct mineral ages</a> · <a href="#siteRows">Metamorphic sites</a> · <a href="#fullRows">Every Sanskrit entry</a></p><div id="finalstats"></div><h3 id="unitRows">All map features · ±10 Myr</h3><div id="unitsFinal"></div><h3 id="minRows">Mineral determinations</h3><div id="minFinal"></div><h3 id="siteRows">Sites by centre</h3><div id="sitesFinal"></div><h3>Garnet and rutile occurrences · 272 records</h3><div id="occFinal"></div><h3 id="fullRows">Texts, sequence, context and sources</h3><p>The table follows the reader. Each numbered entry links back to the passage. Shared notes identify the reading unit. The paper extracts retain the paper’s numbering. <a download href="data/passages.csv">Download the full text table</a>.</p><div id="textsFinal"></div>'''
 chapters['fields']=read('fields.html')
 chapters['direct']=read('direct.html')
 chapters['overview']=chapters['overview'].replace('<h2>What can be dated?', '<aside><b>Frozen study</b> · <a href="#fields">Eight evidence fields</a> · <a href="#direct">Direct mineral dates</a> · <a href="#reader">Individual English translations</a></aside><h2>What can be dated?')
 chapters['register']=chapters['register'].replace('<div id="finalstats">','<h3>Frozen fields and direct ages</h3><div id="allFields"></div><div id="finalstats">')
 groups[0][1].insert(1,('fields','Eight evidence fields'))
 groups[2][1].insert(0,('direct','Direct dating audit'))
 subs['fields']=list(zip(['sea','recycle','burial','oxygen','relief','deposition','chemical','rockrecord','onega'],json.loads(read('freeze.json'))['scope']+['Onega chronology']))
 groups[1][1].insert(0,('sequence','Verse alignment'))
 groups[2][1][:0]=[('cratons','All cratons'),('minerals','Garnet & rutile')]
 groups[-1][1].append(('register','Final evidence tables'))
 subs['reader']=[('vp1-4-12','Earth speaks'),('bp3-13-15','Submergence'),('bp8-24-34','The boat'),('vayu-23','Mountain sequence'),('ss1-24','Creation allowance'),('paper1','Earth paper'),('paper12','Dhruva paper'),('extracts','Annotated excerpts')]
 subs['minerals']=[('occurrences','Occurrence ages')]
 subs['register']=[('unitRows','Provinces'),('minRows','Minerals'),('siteRows','Metamorphism'),('fullRows','Text concordance')]
 csv=[[b,n,t,english[key],ranges[k][3],ranges[k][4]] for key,b,n,t,k in corpus]
 for line in read('verses.txt').splitlines():
  b,n,url,t,en,note=line.split('|');csv.append([b,n,t,en,note,'https://sa.wikisource.org/wiki/'+url])
 pd.DataFrame(csv,columns=['source','number','text','translation','guide','edition']).to_csv(out/'data/passages.csv',index=False)
 return 'const [corpus,ranges,english]='+meta+';\n'+read('extension.js').replace('/*FIELD_TABLES*/',read('fields.js'))
def mineral(data,src,out):
 a=pd.read_csv(src/'minerals.csv')
 for label,t in [('A',1972.949127),('B',1955.885127)]:
  a['delta'+label]=(a.Ma-t).round(6)
  a['in'+label]=(a.Ma>=t-10)&(a.Ma<t+10)
  a['covers'+label]=(abs(a.Ma-t)<=a.error).astype('boolean').mask(a.error.isna())
 a.to_csv(out/'data/clean-minerals.csv',index=False)
 tests=[]
 for w in [5,10,20]:
  v=a[a.Ma.between(1800,2500,inclusive='left')]
  for k in ['Garnet','Rutile']:
   s=v[v.clock.str.startswith(k)|((k=='Garnet')&v.clock.str.startswith('Grt'))]
   for t in [1972.949127,1955.885127]+[z for z in range(1800+w,2501-w,2*w) if min(abs(z-1972.949127),abs(z-1955.885127))>=2*w]:
    hit=(s.Ma>=t-w)&(s.Ma<t+w)
    covers=(s.Ma-t).abs()<=s.error
    tests.append([k,w,t,len(s),hit.sum(),covers.sum(),(hit&covers).sum(),(hit&s.error.isna()).sum()])
 pd.DataFrame(tests,columns=['family','width','age','eligible','hits','covers','joint','missing_error_hits']).to_csv(out/'data/clean-direct.csv',index=False)
 return ''

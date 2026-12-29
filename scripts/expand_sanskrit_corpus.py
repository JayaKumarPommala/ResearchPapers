from pathlib import Path
from lxml import html
import csv,re,collections,json
import argparse
parser=argparse.ArgumentParser(description='Build complete research-range root Sanskrit corpus from retrieved digital witness files. Requires lxml.')
parser.add_argument('source_dir',type=Path,help='Directory of source HTML and line-preserving extracted text snapshots')
S=parser.parse_args().source_dir
R=Path(__file__).resolve().parents[1]/'research'
source={k:(S/(k+'.txt')).read_text() for k in ('mb','virata','hv','bp','vp','ss','rv','brahma','b182','agni','a12')}
base='https://tylergneill.github.io/gretil-mirror/gretil/'
out=['# Complete research-range Sanskrit corpus','', 'This is the complete reading of the finite source ranges listed below: full birth and chronology chapters, all Bhāgavata 10.1–33, both Vedāṅga recensions, and all 14 chapters of the native Sūrya Siddhānta witness. It does not reproduce every unrelated chapter in every Purāṇa or the entire Mahābhārata. The separate selected-witness register supplies interpretations, manuscript variants and active/inactive computational tiers. Full linked works remain available for independent review.','', 'Root text only; reference identifiers, split numbered verses, speaker labels where recoverable and source numbering are preserved. No commentary was input to computation. Digital sources differ, and transcription artefacts or absent passages are identified rather than silently reconstructed.','']
coverage=[]; ledger=[]
def clean(s):return ' '.join(s.strip().split())
def head(title,src,note=''):
 out.extend(['','## '+title,'',src,'',note,''])
def block(title,items):
 assert items,title
 out.extend(['','### '+title,''])
 for identifier,verse in items:
  verse=clean(verse)
  out.append('> '+identifier+' — '+verse)
  ledger.append((title,identifier,verse))
 out.append('')
 coverage.append((title,len(items),items[0][0],items[-1][0]))
# BORI CE: root base vs all apparatus of natal chapters. Never merge.
head('1. Mahābhārata — complete relevant CE chapters and Appendix I No. 67',f'[Ādi Parva GRETIL CE]({base}1_sanskr/2_epic/mbh/mbh_01_u.htm) · [Virāṭa Parva]({base}1_sanskr/2_epic/mbh/mbh_04_u.htm)','All constituent verse segments in the specified chapters and the complete 62-line Appendix I No. 67. Star passages shown separately, with original apparatus IDs.')
for c in (114,115,116,117,133,177):
 p=f'01,{c:03}.'
 rows=[(m[1],m[2]) for m in re.finditer(r'^('+p.replace('.','\\.')+r'\d{3}[a-z]?)\t([^\n]+)',source['mb'],re.M)]
 block(f'Ādi {c} · constituted text (all segments)',rows)
 # retain only actual star readings from these chapters
 variants=[(m[1],m[2]) for m in re.finditer(r'^('+p.replace('.','\\.')+r'[^\t\n]*\*\d+_\d+)\t([^\n]+)',source['mb'],re.M)]
 if variants:block(f'Ādi {c} · separately transmitted star lines',variants)
block('Ādi Appendix I No. 67 · every line 1–62',[(m[1],m[2]) for m in re.finditer(r'^(01,115\.028d@067_\d+)\t([^\n]+)',source['mb'],re.M)])
assert coverage[-1][1]==62
block('Virāṭa 4.39 · constituted text (all segments)',[(m[1],m[2]) for m in re.finditer(r'^(04,039\.\d{3}[a-z]?)\t([^\n]+)',source['virata'],re.M)])
head('2. Harivaṃśa — complete birth chapters 47–48',f'[Vaidya constituted text and apparatus]({base}1_sanskr/2_epic/mbh/ext/hv_conpu.htm)','Root text kept separate from variants. Chronology words in neighboring verses provide context, not extra numerical constraints.')
arr=[s.strip() for s in source['hv'].splitlines() if s.strip()]
for c in (47,48):
 rows=[]
 for i,s in enumerate(arr):
  m=re.search(r'// HV_('+str(c)+r'\.\d+) //$' ,s)
  if not m:continue
  prev=i-1
  while prev>=0 and arr[prev].endswith('/') and not arr[prev].endswith('//'):prev-=1
  rows.append(('HV '+m[1], ' '.join(arr[prev+1:i]+[s[:m.start()]])))
 block(f'HV {c} · all {len(rows)} constituted verses',rows)
 v=[(f'HV apparatus {c}',s) for s in arr if re.match(r'\*HV_'+str(c)+r'\.',s)]
 if v:block(f'HV {c} · separate star witnesses',v)
head('3. Bhāgavata Purāṇa — full Book 10.1–33 and specified later chapters',f'[GRETIL complete text]({base}corpustei/transformations/html/sa_bhAgavatapurANa.htm)','Chapters 10.1–33 are complete, including non-astronomical verses to preserve narrative sequence. Also complete 10.45, 11.6, 1.15 and 12.2. Split IDs (_1, _2) retained. Editorial metrical separators ($, %, &) are rendered as slashes. Identically repeated text segments in the e-text are not repeated in this reading.')
bpm={}
pat=r'//\s*(BhP_(\d+)\.(\d+)\.(\d+)(?:[_*][0-9*]*)?)\s*//'
prev=0
for m in re.finditer(pat,source['bp']):
 chunk=source['bp'][prev:m.start()];prev=m.end()
 b,c,n=map(int,m.groups()[1:]);full_id=m[1]
 if not ((b==10 and (1<=c<=33 or c==45)) or (b,c) in [(11,6),(1,15),(12,2)]):continue
 lines=[]
 for line in chunk.splitlines():
  line=clean(line)
  if not line:continue
  # Root speaker labels /0 are retained. Skip headings from previous book.
  if re.match(r'BhP_(?!'+rf'{b:02}\.{c:02}\.'+r')',line):continue
  line=line.replace('&amp;','&')
  if line in lines:continue
  lines.append(line)
 raw=' '.join(lines)
 raw=re.sub(r'\s*[$%&]\s*',' / ',raw)
 bpm.setdefault((b,c),[]).append((full_id,raw))
for b,c in sorted(bpm, key=lambda x:(x[0]!=10,x[0],x[1])):
 rows=bpm[b,c]
 ids={int(re.search(r'\.(\d{3})(?:[_*]|$)',i)[1]) for i,_ in rows}
 assert ids==set(range(1,max(ids)+1)),(b,c,sorted(set(range(1,max(ids)+1))-ids))
 block(f'BhP {b}.{c} · all numbered verse records',rows)
# Lexical audit: broad stems, false positives retained for manual review.
stems={'season':r'prāvṛ|varṣā|varṣar|śarad|śarat|śārada|hemant|śiśir|vasant|grīṣm|ṛtu','month':r'śrāvaṇ|bhādra|nabhas|phālgun|mārgaśīrṣ|māgh|vaiśākh|caitra|kārttik|kārtik|pauṣ|jyeṣṭha|āṣāḍh|āśvin|māsa','phase/tithi':r'pūrṇim|paurṇamās|amāvāsy|tithi|pakṣ|aṣṭamī|navamī|saptamī|ekādaś|dvādaś|trayodaś|caturdaś|pratipad|ṣaṣṭhī','sky/age':r'janmarkṣ|janmaṛkṣ|nakṣatr|ṛkṣ|candram|candra|śaśāṅk|indu|muhūrt|śaradas|vatsar|varṣa'}
with (R/'Bhagavata_10_1_33_lexical_candidates.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['verse_id','candidate_categories','matched_stems','root_sanskrit','status'])
 for (b,c),rows in sorted(bpm.items()):
  if b!=10 or c>33:continue
  for ident,v in rows:
   hits={k:sorted(set(re.findall(p,v.lower()))) for k,p in stems.items() if re.search(p,v.lower())}
   if hits:w.writerow([ident,'; '.join(hits),'; '.join(x for a in hits.values() for x in a),v,'Lexical candidate only; distinguish simile, person, number, chronology, observation'])
head('4. Viṣṇu Purāṇa — complete birth and Kali passages',f'[Critical Sanskrit text]({base}corpustei/transformations/html/sa_viSNupurANa-crit.htm)')
h=html.parse(str(S/'vp.html'))
for b,c in ((5,1),(5,2),(5,3),(5,4),(4,24)):
 pat=f'ViP_{b},{c}.'
 rows=[]
 for e in h.xpath('//p[starts-with(@id,$id)]',id=pat):
  ident=e.get('id');t=clean(e.text_content());rows.append((ident,t.removesuffix(ident).strip()))
 block(f'ViP {b}.{c} · whole chapter',rows)
head('5. Brahma Purāṇa — complete chapters 181–182','[Chapter 181](https://library.livingbliss.org/puranas/brahma/181) · [Chapter 182](https://library.livingbliss.org/puranas/brahma/182)')
def liball(file,prefix):
 rows=[]
 arr=[s.strip() for s in source[file].splitlines() if s.strip()]
 for i,s in enumerate(arr):
  m=re.search('('+prefix+r'\d+[a-z]*)$',s)
  if not m:continue
  ident=m[1]
  reading=[]
  for x in arr[i+1:i+7]:
   if re.match(r'^(?:AP|BrP)_',x) or len(x)>300:break
   if re.search(r'[\u0900-\u097f]',x):continue
   if x.startswith(('←','All chapters','Next chapter','Previous chapter')):break
   reading.append(x)
  if reading:rows.append((ident,' '.join(reading)))
 return rows
for name,c in [('brahma',181),('b182',182)]:block(f'BrP {c} · complete chapter',liball(name,f'BrP_{c}\\.'))
head('6. Agni Purāṇa — complete narrative and ritual chapters','[Chapter 12](https://library.livingbliss.org/puranas/agni/12) · [Chapter 183](https://library.livingbliss.org/puranas/agni/183)','The latter is an observance witness; no chronological inference from rite rules.')
for name,c in [('a12',12),('agni',183)]:block(f'AP {c} · complete numbered half-verse records',liball(name,f'AP_{c}\\.'))
head('7. Garga Saṃhitā — whole natal and prediction chapters','[1.10 Balarāma](https://book.yugala.org/garga-samhita/1/10) · [1.11 Kṛṣṇa](https://book.yugala.org/garga-samhita/1/11) · [4.5 prediction](https://book.yugala.org/garga-samhita/4/5)','Yugala root witness, complete; alternate Wisdomlib readings are in the selected source register. Each line includes original IAST rather than synthetic star assignments.')
for f,id in [('garga10','1.10'),('garga11','1.11'),('garga45','4.5')]:
 h=html.parse(str(S/(f+'.html')))
 rows=[(f'GS {id}.{a.get("id").split("-")[-1]}',a.xpath('.//p[@lang="sa-Latn"]')[0].text_content()) for a in h.xpath('//article[contains(@class,"verse-entry")]')]
 block(f'Garga {id} · full chapter',rows)
 assert len(rows)=={'1.10':45,'1.11':75,'4.5':22}[id]
head('8. Vedāṅga Jyotiṣa — entire Ṛg and Yajur root recensions',f'[Ṛg VJ]({base}corpustei/transformations/html/sa_lagadha-RgvedavedAGgajyotiSa.htm) · [Yajur VJ](https://indike.org/pramana/in.vedanga.jyotisa.yajus)','Not the commentary. The Yajur source includes nonstandard identifiers 0, 0_2 and 43.p1 separately, not assigned to canonical sequence.')
arr=[s.strip() for s in source['rv'].splitlines() if s.strip()]
rows=[]
for v in range(1,36):
 i=next(i for i,s in enumerate(arr) if s.endswith('// '+str(v)))
 rows.append((f'RV VJ {v}',arr[i-1]+' '+arr[i]))
block('Ṛg Vedāṅga Jyotiṣa · 35 numbered verses',rows)
h=html.parse(str(S/'yajus.html'))
rows=[];extra=[]
for e in h.xpath('//section[./p[@lang="sa-Latn"]]'):
 ident=e.get('id');p=e.xpath('./p[@lang="sa-Latn"]')[0];r=('YV VJ '+ident,' '.join(p.itertext()))
 (rows if ident.isdigit() and int(ident)>0 else extra).append(r)
rows.sort(key=lambda r:int(r[0].split()[-1]))
assert [int(i.split()[-1]) for i,_ in rows]==list(range(1,44))
block('Yajur Vedāṅga Jyotiṣa · 43 numbered verses',rows)
if extra:block('Yajur witness · supplementary nonstandard identifiers',extra)
head('9. Sūrya Siddhānta — complete 14-chapter root witness','[GRETIL legacy Sanskrit text](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/8_jyot/surysidu.htm) · [mirror]('+base+'1_sanskr/6_sastra/8_jyot/surysidu.htm)','Every numbered line in the source. Modern editorial parentheticals stripped; source labels remain unchanged (including the known 3.34b reading in the physical sequence of chapter 2). H is displayed as ḥ. The + and * editorial marks are stripped. No constants or readings are fitted to a date.')
ssgroups=collections.defaultdict(list);active=1
for m in re.finditer(r'^(\d+)\.(\d+[a-z]?):\s*([^\n]+)',source['ss'],re.M):
 c=int(m[1]);label=f'{m[1]}.{m[2]}'
 if label=='3.34b' and active==2:label+=' [source label in chapter 2]'
 else:active=c
 val=re.sub(r'\s*\([^)]*\)','',m[3]).replace('checked','').replace('H','ḥ').replace('*','').replace('+','').strip()
 ssgroups[active].append((label,val))
for c in range(1,15):block(f'SS chapter {c} · every numbered root line',ssgroups[c])
head('10. Matsya Purāṇa — cited departure witness remains unresolved','[Matsya chapter 271, Yugala witness](https://book.yugala.org/matsya-purana/1/271) · [alternate digitization](https://lalbaug.dharmasthan.in/books/matsya-purana/adhyaya-271)','Raman cites Matsya 271.51–52 for the departure/Kali relation. The independently retrieved chapter 271 in these witnesses ends at verse 30. Thus the cited verse numbering is not independently verified in these readings. Do not insert a verse from a different Purāṇa or count Raman’s quotation as root evidence until the edition is identified. BhP 12.2.33 and ViP 4.24.32 independently express the same-day relation.')
h=html.parse(str(S/'matsya271.html'))
block('Matsya 271 · all 30 retrieved verses',[(f'Matsya 271.{a.get("id").split("-")[-1]}',a.xpath('.//p[@lang="sa-Latn"]')[0].text_content()) for a in h.xpath('//article[contains(@class,"verse-entry")]')])
# Write coverage table and a flat ledger for all extracted Sanskrit records.
summary=['## Coverage and completeness ledger','','| Reading range | Digitized records | First ID | Last ID |','|---|---:|---|---|']+[f'| {t} | {n} | {first} | {last} |' for t,n,first,last in coverage]+['',f'Total: {len(ledger)} numbered records (verse, split verse, half-verse, or apparatus line; not a śloka count).']
out[6:6]=summary+['']
(R/'Complete_Sanskrit_Research_Corpus.md').write_text('\n'.join(out)+'\n',encoding='utf-8')
with (R/'Complete_Sanskrit_Verse_Ledger.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['range','source_id','root_text']);w.writerows(ledger)
with (R/'Sanskrit_Coverage_Ledger.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['range','records','first_id','last_id']);w.writerows(coverage)
print('ranges',len(coverage),'records',len(ledger))

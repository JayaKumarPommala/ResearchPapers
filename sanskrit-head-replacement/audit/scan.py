"""Run python3 scan.py DATA. DATA contains the four project trees named in sources.csv.
The optional --fetch flag retrieves missing files only. No source texts are redistributed.
"""
from pathlib import Path
import argparse, csv, html, hashlib, re, unicodedata
from urllib.request import urlopen
from urllib.parse import quote
from collections import defaultdict
from bisect import bisect_left

HOME = Path(__file__).resolve().parent
# Indices are one-based source file lines, never verse numbers.
# Broad lexical stems intentionally capture case forms and unrelated homographs.
TERMS = {
 'head': r'śira|śiro|śirāṃs|cchira|cchiro|cchīrṣ|śīrṣ|mastak|muṇḍ|शिर|च्छिर|च्छीर्ष|शीर्ष|मस्तक|मुण्ड',
 'join': r'sa[ṃn]dh(?:ā|a|i|ī|e|u)|sa[ṃn]dadh|sa[ṃn]dad|pratisa[ṃn]d|pratyadha|pratidadh|pratidh|pratidat|saṃyoj|saṃyuj|samayoj|ayojay|yojan|saṃśleṣ|vinimay|yojita|saṃhit|samāhita|स(?:ं|न्)ध[ािीेु]|स(?:ं|न्)दध|स(?:ं|न्)दद|प्रतिस(?:ं|न्)ध|प्रत्यध|प्रतिदध|प्रतिध|प्रतिदत|संयोज|संयुज|समयोज|योजय|योजन|संश्लेष|विनिमय|योजित|संहित|समाहित',
 'cut': r'chinn|ścittv|chittv|chind|cchin|ched|chett|nikṛt|kṛtta|छिन्न|श्चित्त्व|छित्त्व|छिन्द|च्छिन|छेद|छेत्त|निकृत|कृत्त',
 'form': r'kāmarūp|icchārūp|svecchārūp|yathākāmarūp|parakāya|rūpaṃbubhūṣ|कामरूप|इच्छारूप|स्वेच्छारूप|परकाय|रूपंबुभूष',
 'sage': r'dadhya[ñṅgc]|dadhī[cj]|dādhīc|दध्य[ञङगच]|दधी[चज]|दाधीच',
 'animal': r'(?:aśva|haya|vāji|gaja|hasti|kari|aja|chāga|meṣa|basta|kapi|siṃha)(?:śir|śīrṣ|mastak|mukh|vaktr|grīv|ānana)|gajānana|hayānana|ajānan|(?:अश्व|हय|वाजि|गज|हस्ति|करि|अज|छाग|मेष|बस्त|कपि|सिंह)(?:शिर|च्छिर|च्छीर्ष|शीर्ष|मस्तक|मुख|वक्त्र|ग्रीव)|गजानन|हयानन|अजानन',
 'rite': r'yajñasya(?:hi)?śir|yajñaśir|makhasyaśir|śiroyajñ|यज्ञस्य(?:हि)?शिर|यज्ञशिर|मखस्यशिर|शिरोयज्ञ',
}
RX={k:re.compile(v) for k,v in TERMS.items()}
TAG = re.compile('<[^>]*>')
CLEAN = re.compile(r"[^a-zāīūṛṝḷḹṅñṭḍṇśṣṃḥऀ-ॣॱ-ॿ]+")
def norm(s):
    s=unicodedata.normalize('NFD',html.unescape(TAG.sub('',s)).lower())
    s=s.replace('s\u0301','ś')
    s=unicodedata.normalize('NFC',re.sub('[\u0300\u0301\u0302\u030d\u0331\u0951-\u0954]','',s))
    return CLEAN.sub('',s.replace('ṁ','ṃ').replace('ऽ',''))
def scan(path):
    # A physical line counts once per pattern. Medical annotations retain independent labels.
    layers=defaultdict(list)
    active=path.suffix=='.md'
    layer='edition'
    for i,line in enumerate(path.read_text(encoding='utf-8').split('\n'),1):
        if not active:
            m=re.search('<body[^>]*>',line,re.I)
            if not m: continue
            active=True
            line=line[m.end():]
        if path.suffix=='.md':
            if '<summary>' in line:
                label=line.split('<summary>')[1].split('</summary>')[0]
                layer=('base' if label=='मूलम्' else 'Dalhana' if label.startswith('डल्हण') else
                       'Cakrapani' if label.startswith('चक्रपाणि') else 'Gangadhara' if label.startswith('गङ्गाधर') else
                       'Sivadasa' if label.startswith('शिवदास') else 'presentation' if label.startswith('विश्वास') else 'other')
                continue
            if '</details>' in line:
                layer='edition'
                continue
            if line.startswith(('+++','title =','unicode_script','##')): continue
        if '</body>' in line.lower(): break
        s=norm(line)
        if not s: continue
        if path.suffix=='.md' and not re.search('[ऀ-ॿ]',s): continue
        layers[layer].append((i,s))
    result=[]
    for key,rows in layers.items():
        hits={t:[] for t in TERMS}
        for i,s in rows:
            for t,rx in RX.items():
                if rx.search(s): hits[t].append(i)
        for kind in ('join','cut'):
            v=hits[kind]
            hits['head_'+kind]=[i for i in hits['head'] if (j:=bisect_left(v,i-5))<len(v) and v[j]<=i+5]
        result.append([key,len(rows),hits])
    return result
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('data',type=Path)
    p.add_argument('--fetch',action='store_true')
    args=p.parse_args()
    sources=list(csv.DictReader((HOME/'sources.csv').open(encoding='utf8')))
    results=[]
    for row in sources:
        n=int(row['id'])
        repo,rev,path=row['repository'],row['revision'],row['path']
        f=args.data/repo/path
        if args.fetch and not f.exists():
            url='https://raw.githubusercontent.com/'+repo+'/'+rev+'/'+quote(path)
            f.parent.mkdir(exist_ok=True,parents=True)
            with urlopen(url,timeout=90) as resp: f.write_bytes(resp.read())
        buf=f.read_bytes()
        if hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\x00'+buf).hexdigest()!=row['blob']: raise ValueError(f'Source mismatch: {f}')
        for layer,count,hits in scan(f) or [('empty',0,{key:[] for key in [*TERMS,'head_join','head_cut']})]:
            results.append([n,layer,count,hits])
    with (HOME/'hits.csv').open('w',encoding='utf8',newline='') as o:
        w=csv.writer(o,lineterminator='\n')
        w.writerow(['source_id','layer','searchable_lines',*TERMS,'head_join','head_cut'])
        for n,layer,count,hits in results:
            w.writerow([n,layer,count,*(' '.join(map(str,v)) for v in hits.values())])
    print(len(sources),'files checked,',len(results),'sections,',sum(r[2] for r in results),'lines')
if __name__=='__main__': main()

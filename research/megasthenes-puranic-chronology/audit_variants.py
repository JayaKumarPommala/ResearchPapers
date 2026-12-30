"""Check Greek indirect counts and adjacent Egyptian records, then compare §58.
Use the cache populated by audit_external.py. AES sources and terms in README.
The variants supplement the base screen. No record here asserts a war match.
"""
import argparse,csv,json,zipfile,re
from pathlib import Path
from urllib.request import urlopen
from collections import defaultdict
from audit_war_names import BASE, editions, fold, units
from audit_external import AES

KADESH = {
    'HQQLA7JR7FBMTCLQDB3ZQVNXHE': 'R',
    'YHSQGU4ZORF5LP2FZ7YEGJ57QY': 'K1',
    'ZGA6QTAVA5FJTPJEJFFDNROTFY': 'L2',
    'KHSOIEZJJFFWJMTR26DED232WI': 'ChB1 + ChB2',
    'KAMEJLADXBCYBBJS7452FPF4BM': 'Rf-S',
    'QELW6L6HYRGOJOXPU5KCJXVCJM': 'A',
    'YY7S4XAC3RH2RHCKRU4NI5HYB4': 'L1',
    'FNHGQPAXVBFYNP5CGOTEXAXTCQ': 'Lp',
    'CMPV2P5VWNH5NAFJXOKLLNBHRM': 'K2',
    'O5EZYMBOT5BRPEWTMGAU5GG7EM': 'L3',
}
def greek(cache,offline):
    for title,author,work in [('Seven against Thebes',85,4),('Antigone',11,2)]:
        code=f'tlg{author:04}.tlg{work:03}'
        filename=code+'.perseus-grc2.xml'
        url=BASE+code.replace('.','/')+'/'+filename
        if not (cache/filename).exists() and not offline:
            with urlopen(url,timeout=60) as f:(cache/filename).write_bytes(f.read())
        yield title,filename,url
    for title,lang,filename,url in editions():
        if lang=='Greek':yield title,filename,url

def indirect(cache,offline):
    trials={
        '18 by addition or subtraction':r'δεκα (?:και )?οκτω|οκτω (?:και |επι )?δεκα|(?:δυοιν|δυειν|δυο) (?:δε |μεν |τε |γε )?δε(?:ου|ο)\w* (?:\w+ ){0,2}εικοσιν?|εικοσιν? (?:\w+ ){0,2}(?:δυοιν|δυειν) δε(?:ου|ο)\w*',
        '6 plus a seventh or 10 plus an eleventh':r'εξ (?:\w+ ){0,4}εβδομ(?:οσ|ω)|δεκα (?:\w+ ){0,4}ενδεκατοσ',
        '11 and 7 close together':r'(?:ενδεκα|δεκα και εισ) (?:\w+ ){0,8}(?:επτα|εβδομ[ωη])|επτα (?:\w+ ){0,8}(?:ενδεκα|δεκα και εισ)',
    }
    for title,fn,url in greek(cache,offline):
        pairs=[(key,w) for key,text in units((cache/fn).read_bytes(),'Greek') for w in re.findall('[α-ω]+',fold(text))]
        flat=' '.join(w for key,w in pairs)
        for trial,pat in trials.items():
            for hit in re.finditer(r'\b(?:'+pat+r')\b',flat):
                i=flat.count(' ',0,hit.start())
                yield [title,trial,pairs[i][0],hit[0],url]

def egypt(cache):
    def numeral(s,n):
        return bool(re.search(r'\b'+str(n)+r'\b',s))
    with zipfile.ZipFile(cache/'aes.zip') as z:
        assert z.comment.decode()==AES
        for fn in sorted(z.namelist()):
            if '/_aes_' not in fn or not fn.endswith('.json'):continue
            previous={}
            for sid,row in json.loads(z.read(fn)).items():
                key=row['text']
                text=' '.join(w.get('written_form','') for w in row['token'])
                url='https://github.com/simondschweitzer/aed-tei/blob/master/files/'+key+'.xml'
                marks={n for n in (7,11) if numeral(text,n)}
                if key in previous:
                    other,nums=previous[key]
                    if len(nums)==len(marks)==1 and nums!=marks:
                        yield [key,'Adjacent sentences',other+' / '+sid,str(next(iter(nums)))+' then '+str(next(iter(marks))),url]
                previous[key]=(sid,marks)
                if key in KADESH:
                    # Section numbers locate the passage. Read only written forms as evidence.
                    yield (key,sid,text,'§58]' in row.get('sentence_translation',''),url)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('--out',type=Path,default=Path('.'))
    p.add_argument('--offline',action='store_true')
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    candidates=list(indirect(a.cache,a.offline))
    bytext=defaultdict(list)
    for r in egypt(a.cache):
        if isinstance(r,tuple):bytext[r[0]].append(r)
        else:candidates.append(r)
    results=[]
    for key,siglum in KADESH.items():
        data=bytext[key]
        assert data
        available=[(sid,text) for _,sid,text,match,_ in data if match]
        assert len(available)<=1
        sid,text=available[0] if available else ('','')
        if not available:reading='No §58 entry located'
        elif 'Pꜣ-Rꜥw' in text:reading='Pre preserved'
        elif 'Pꜣ-[Rꜥw]' in text:reading='Pre partly restored'
        else:reading='Name missing'
        results.append([siglum,len(data),reading,' '.join(text.split()[:6]),sid,data[0][-1]])
    for fn,head,rows in [('variant_candidates.csv',['work_or_id','test','location','matched_form','url'],candidates),
                         ('kadesh_copies.csv',['witness','sentences','division_at_58','opening_words','sentence_id','url'],results)]:
        with (a.out/fn).open('w',encoding='utf-8',newline='') as f:
            w=csv.writer(f,lineterminator='\n');w.writerow(head);w.writerows(rows)
        print(fn,len(rows))

if __name__=='__main__':main()

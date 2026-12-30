"""Count spelling and number candidates in the four selected traditions.

Run beside audit_war_names.py. The Egyptian archive is the AES research
edition by Simon D. Schweitzer and contributors, CC BY-SA 4.0. The code
uses written forms only. Counts are search leads, never identifications.
"""
from audit_war_names import editions, fold, units
import csv, hashlib, json, re, zipfile
from pathlib import Path
from urllib.request import urlopen
import argparse
from lxml import html

AES = '35276d2527cca1a055e31ed5f6683e777717170f'
AES_URL = 'https://codeload.github.com/simondschweitzer/aes/zip/' + AES
# Greek and Iranian word starts are deliberately broad. Egyptian tests
# are exploratory consonant sequences in the edition's written forms.
KEYS = ['Yavanas','Śakas','Kāmbojas','Bāhlīkas','Pahlavas','Pāradas','Tukhāras']
PROBES = {
 'Greek': [r'(?:ιαον|ιωνεσ|ιωνων|ιωνασ|ιωσι|ιωνικ)', r'σαα?κ(?:αι|ασ|ων|εων|ησ|εσ|αϲ|ισ|οι)',
           r'καμ[βπ](?:ο|ω|υ|ου)[ζσγτ]', r'βακτρ', r'παρθ(?:οι|ου|ω|ισ|υ|ια)', r'παραδ(?:α|οι|ου|ω)', r'[τθ](?:ο|ου|υ|ω)[κχ]αρ'],
 'Iranian': [r'(?:yaun|yavan|yaon)', r'sak(?:a|ā|i|ə)', r'ka(?:m)?b(?:u|o|au|uu|a)[jzž]', r'ba[xk](?:tr|δi|δr)',
             r'pa(?:r[ϑθt]av|hlav)',r'parad',r't(?:u|o|au)[xk]ar'],
 'Egyptian': [r'(?:jwnn|wjnn|ywn|jwnjꜣ)',r's(?:gš|gsk|ghk|gsh|kꜣy|ꜣkꜣ)',r'k(?:m)?b[wjꜣ]*[gšḏ]',r'b[ꜣj]*[xḫk]t[rłl]',
              r'p[ꜣj]*[rl][tṯṱ]w',r'p[ꜣj]*r[ꜣj]*d',r't[wꜣ]*[kḫx][ꜣj]*r']
}
GNUM = [r'επτα$|εβδομ(?:οσ|ου|η|ησ|ον|ω|αν)$',r'ενδεκα(?:τοσ|τη|τον|του|τω|τησ)?$',r'οκτω(?:και|κα)?δεκ|δεκαοκτ']
INUM = [r'hapta(?:$|[ϑθ])',r'aeuuandasa?|aeuuand|aevand',r'astadas|astad[aə]s']
def screen(lang, records):
    variant=lang if lang in ('Greek','Egyptian') else 'Iranian'
    rex=[re.compile(fold(x)) for x in PROBES[variant]]
    nums=[re.compile(x) for x in (GNUM if lang=='Greek' else INUM)]
    hits=[0]*7
    pairs=[]; eighteens=[]; count=0; last={}; block=None; size=0
    for key,txt in records:
        count+=1
        if lang=='Egyptian':
            # No digitisation of signs here. Match only digits in the transcription.
            if re.search(r'\b18\b',txt):eighteens.append(key)
            if re.search(r'\b11\b',txt) and re.search(r'\b7\b',txt):pairs.append(key)
            words=[re.sub(r'[^\wꜣꜥ]','',fold(w)) for w in txt.split()]
        else:
            words=re.findall(r'[^\W_]+',fold(txt))
            scope=key.split('_')[1] if '_' in key else 'work'
            if scope!=block:block=scope;last={}
        for w in words:
            if not w:continue
            size+=1
            for i,r in enumerate(rex):
                if r.match(w):hits[i]+=1
            if lang=='Egyptian':continue
            for i,r in enumerate(nums):
                if not (r.match(w) or w==['7','11','18'][i]):continue
                if i==2:eighteens.append(key);continue
                if 1-i in last and size-last[1-i][0]<=120:
                    pairs.append(last[1-i][1]+' / '+key)
                last[i]=(size,key)
    return [size,*hits,len(eighteens),len(pairs),' | '.join(eighteens),' | '.join(pairs)]

def persian(raw):
    # Figures outside the word links must be kept. Ignore the sign-by-sign doublet.
    key=None
    for m in re.finditer(r'<a name="(OPers\.[^"]+)"|<span id=ceopi16>(.*?)</span>',raw.decode(),re.I|re.S):
        if m[1]: key=m[1]
        elif key: yield key,html.fragment_fromstring(m[2],create_parent='span').text_content()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('cache',type=Path)
    p.add_argument('--output',default='external_screen.csv');p.add_argument('--offline',action='store_true')
    a=p.parse_args();a.cache.mkdir(exist_ok=True,parents=True)
    def fetch(name,url):
        path=a.cache/name
        if not path.exists() and not a.offline:
            with urlopen(url,timeout=180) as r:path.write_bytes(r.read())
        return path
    rows=[]
    for name,lang,fn,url in editions():
        raw=fetch(fn,url).read_bytes()
        r=screen(lang,persian(raw) if lang=='Old Persian' else units(raw,lang))
        assert r[0]>500
        rows.append([name,lang,'words',*r,hashlib.sha256(raw).hexdigest(),url])
    with zipfile.ZipFile(fetch('aes.zip',AES_URL)) as z:
        assert z.comment.decode()==AES
        for fn in sorted(z.namelist()):
            if '/_aes_' not in fn or not fn.endswith('.json'):continue
            raw=z.read(fn); data=json.loads(raw)
            rs=((d['text']+'/'+k,' '.join(w.get('written_form','') for w in d['token'])) for k,d in data.items())
            r=screen('Egyptian',rs)
            url='https://github.com/simondschweitzer/aes/blob/'+AES+'/'+fn.split('/',1)[1]
            rows.append([Path(fn).stem[5:],'Egyptian','sentences',len(data),*r[1:],hashlib.sha256(raw).hexdigest(),url])
            del data,raw
    with open(a.output,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['source','language','unit','screened',*KEYS,'eighteen','eleven_seven','eighteen_locations','pair_locations','sha256','url'])
        w.writerows(rows)
if __name__=='__main__':main()

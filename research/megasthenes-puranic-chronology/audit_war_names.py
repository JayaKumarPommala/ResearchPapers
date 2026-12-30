#!/usr/bin/env python3
"""Reproduce the name search in the Historical Association section.

Run with Python 3 and lxml. The only downloads are the public source editions.
This is a spelling search. It cannot decide whether two accounts cover one event.
"""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import unicodedata
from urllib.request import urlopen
from lxml import etree, html

GREEK = [
    ('Iliad',12,1), ('Odyssey',12,2), ('Persians',85,2),
    ('Histories',16,1), ('History of the Peloponnesian War',3,1),
    ('Anabasis',32,6), ('Hellenica',32,1), ('Cyropaedia',32,7),
    ('Agesilaus',32,9), ('Memorabilia',32,2), ('Airs, Waters, Places',627,2),
    ('Politics',86,35), ('Republic',59,30), ('Laws',59,34)
]
BASE = 'https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/master/data/'
TITUS = 'https://titus.uni-frankfurt.de/texte/etcs/iran/airan/'
# Trial stems, including spelling variants. They are search keys, not
# reconstructions or assertions that ancient writers used these forms.
G_PATTERNS = {
    'Kurukṣetra': r'(?:κουρου|κουρο|κορο|κυρου|κουρυ)(?:ξ|κσ|χσ|κζ|κσε|ξε|χε|ση|σε|κε|χετ|κχε|κση|κσετ|ξετ)',
    'Samantapañcaka': r'(?:σαμαντα|σαμανδα|σαμαντο|σαμανθα|σαμαντε)(?:π|φ|β)',
    'Hiraṇvatī': r'(?:ιραν|ειραν|ηραν|ιρην|ειρην)(?:ουατ|ουαθ|βατ|βαθ|ϝατ|υατ|ουαδ)',
    'Kauravas': r'(?:καυρα|καορα|καουρα|κορα|κουρα)(?:υα|ουα|βα|ϝα|βοι|υοι|ουοι)',
    'Pāṇḍavas': r'(?:πανδα|παντα|πανδη)(?:υα|ουα|βα|ϝα|βοι|υοι|ουοι)',
    'Bhārata': r'(?:βαρατα|βαραθ[αο]|φαρατα|φαραθα|μπαρατα|βαρατοι|φαρατοι)',
    'Mahābhārata': r'(?:μαχα|μαα|μαγα)(?:βαρ|φαρ|μπαρ)',
    'Pāñcāla': r'(?:παντσαλ|παντζαλ|πανχαλ|πανσαλ|παγκαλα)',
}
I_PATTERNS = {
    'Kurukṣetra': r'(?:kuru|kuruš|kuro|kouru|kurū)(?:xš|xs|ks|xsa|s[eai]|š[eai]|x[ae]|kš)',
    'Samantapañcaka': r'(?:saman[dt]|haman[dt])[aoi]?[pfb](?:an|am)',
    'Hiraṇvatī': r'(?:hiran|ziran|zairan|hirin|hiren)(?:v|uua|w|b|uu|β)',
    'Kauravas': r'(?:kaura|kaora|kauru|kaouru|kaur|kao?ra)(?:va|uua|wa|βa|uui|voi)',
    'Pāṇḍavas': r'(?:panda|panta|paṇda|paṇta)(?:va|uua|wa|βa|uui|voi)',
    'Bhārata': r'(?:barata|baratha|bharata|baraϑa|barəta|barataha|barataš)',
    'Mahābhārata': r'(?:maha|maza|masa)(?:bar|bhar|var|βar)',
    'Pāñcāla': r'(?:pancal|panc[aə]r|panjal|pantsal|pansal)',
}

def fold(s):
    s = unicodedata.normalize('NFD',s.lower()).replace('ς','σ')
    return ''.join(ch for ch in s if not unicodedata.combining(ch))

def editions():
    for title,author,book in GREEK:
        a,b = f'tlg{author:04}', f'tlg{book:03}'
        name = f'{a}.{b}.perseus-grc2.xml'
        yield title, 'Greek', name, BASE+f'{a}/{b}/'+name
    yield 'Avesta','Avestan','avestt.htm',TITUS+'avesta/avestt.htm'
    yield 'Old Persian corpus','Old Persian','aperst.htm',TITUS+'apers/aperst.htm'

def units(raw,lang):
    if lang=='Greek':
        root=etree.fromstring(raw,etree.XMLParser(no_network=True,resolve_entities=False))
        body=root.find('.//{*}body')
        for node in body.xpath('.//*[local-name()="note" or local-name()="head" or local-name()="bibl" or local-name()="speaker"]'):
            node.clear(keep_tail=True)
        for s in body.xpath('.//text()'):
            e=s.getparent()
            if s.is_tail:e=e.getparent()
            ref=[x.get('n') for x in [*reversed(list(e.iterancestors())), e]
                 if x.get('n') and not x.get('n').startswith('urn:')]
            yield '.'.join(ref),str(s)
    else:
        # TITUS repeats the Old Persian text in script, sign readings and
        # normalised words. Use the normalised words only. Exclude glosses.
        style='ceopi16' if lang=='Old Persian' else 'iija[a-z]*[0-9]+'
        rx=r'(?i)<a\s+name="((?:Avest|OPers)\.[^"]+)"|<a\s+id='+style+r'\s+[^>]*>(.*?)</a>'
        key='?'
        for m in re.finditer(rx,raw.decode('utf8'),flags=re.S):
            if m[1]:key=m[1]
            else:yield key,html.fragment_fromstring(m[2],create_parent='span').text_content() if '<' in m[2] else m[2]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('--output',type=Path,default=Path('war_name_screen.csv'))
    p.add_argument('--offline',action='store_true')
    opt=p.parse_args()
    opt.cache.mkdir(parents=True,exist_ok=True)
    rows=[]
    for title,lang,fn,url in editions():
        path=opt.cache/fn
        if not path.exists() and not opt.offline:
            with urlopen(url,timeout=90) as r: path.write_bytes(r.read())
        raw=path.read_bytes()
        patterns=G_PATTERNS if lang=='Greek' else I_PATTERNS
        regex={k:re.compile(fold(v)) for k,v in patterns.items()}
        words=0
        hits=[]
        for key,part in units(raw,lang):
            for w in re.findall(r'[^\W\d_]+',fold(part)):
                words+=1
                for name,pat in regex.items():
                    if pat.match(w):hits.append(f'{name} {key} {w}')
        if words<500:raise ValueError(f'Check extraction of {fn}')
        print(title,words,len(hits),hits[:6])
        rows.append([title,lang,words,len(hits),' | '.join(hits),hashlib.sha256(raw).hexdigest(),url])
    with opt.output.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['work','language','word_tokens','candidate_tokens','matches','source_sha256','source_url'])
        w.writerows(rows)
if __name__=='__main__':main()

"""Report Sanskrit matches from a pinned kalpAntaram checkout. Python 3, standard library."""
from pathlib import Path
import argparse
import csv
import re
import subprocess
import sys
from unicodedata import normalize

REV = '09af89d8bc885e521ee0c1cd199cf02c1ff9881e'
BASE = f'https://github.com/vishvAsa/kalpAntaram/blob/{REV}/AyurvedaH/'
FOLD = str.maketrans('०१२३४५६७८९', '0123456789')
TEXTS = [
    ('Caraka', 'charaka-saMhitA/sarva-prastutiH', 120),
    ('Bhela', 'prakIrNam/bhelAchAryaH/sarva-prastutiH', 8),
    ('Kasyapa (Vrddhajivakiya)', 'pramANa-sankalanam/kaumara_kasyapa/sarva-prastutiH', 8),
    ('Kasyapa (snakebite)', 'prakIrNam/mArIchakAshyapaH/kAshyapasaMhitA.md', 1),
]
# Preserve links to physical lines, including the 1933 print's repeated number 5.
STARTS = [581,825,1035,1165,1524,1832,2103,2201,2424,2723,2891,3187,3426,3571]
BLOCK = re.compile(r'<details><summary>मूलम्</summary>\s*(.*?)\s*</details>',re.S)
HEAD = r'शिर|शीर्[षश]|मस्तक|मूर्ध|मूर्द्ध|उत्तमांग|कबन्ध|मु(?:ण्|ं)ड|ग्रीव|कण्ठ|उत्तमाङ्ग|कपाल|स्कन्ध'
ACTION = (r'छेद|च्छि[नतद]|छिन्न|छित्त|छेत्|छिद्य|अपहृत|कृत्त|विशिर|कृन्त|कबन्ध|प्रतिदध|'
          r'स[ंन]्?ध(?:ान|ीय|त्त)|सन्दध|संधि|पुनर्दध|समादध|समाहि|संहित|स[ंङ]्?घट|स[ंम]्?यु[कज]|'
          r'संयोज|समायोज|योजय|योज्य|वियोज|आरोप|प्रतिसन्ध|स्थापय|संलग्न')
PATTERNS = {
    'Revival compound': r'मृतस(?:ं|ञ्|न्)जीव',
    'Revival and resemblance':r'स(?:ं|ञ्|न्)जीव|पुनर्जीव|प्रत्युज्जीव|जीवय|मृत(?:कल्प|प्राय|वत|इव|ोपम|तुल्य)',
    'Mortality and life':r'म्रियमाण|जीवत्पुत्र|(?:मृत|प्राणहीन|गतासु|गतप्राण).{0,33}(?:जीव|चेत|संज्ञ|सञ्ज्ञ)|(?:जीव|चेत|संज्ञ|सञ्ज्ञ).{0,33}मृत',
    'Mantra stem':r'मन्त्र|मंत्र|स्वाहा',
    'Agni syllables':r'(?:ॐ(?:म्)?|ओ[ंँ]|ओम्)ह्रू(?:[ंँ]|म्)स(?![ा-ौ्])',
    'Agni ingredient strings':r'शुण्ठीविडङ्ग|बलयानिम्बपञ्चकै|खदिरेणचनिर्गुण्ड्या',
    'Middle syllable':r'ह्रू[ंँ]|ह्रूम्',
    'Syllable pair':r'हिलिमिलि',
    'Head near action': HEAD,
    'Head and mantra':r'शिरोमन्त्र|शीर्षमन्त्र|शिरोमंत्र',
}
def compact(s):
    s=re.sub(r'[^ऀ-ॣॐ]', '', normalize('NFC',s))
    # Preserve the raw source. Match the irregular conjunct in Caraka 6.23.58.
    return s.replace('स्ंजीव','संजीव')

def read(base, filename):
    return subprocess.check_output(['git','-C',str(base),'show',f'{REV}:AyurvedaH/{filename}']).decode()

def parts(s):
    last=None
    labels=iter(re.finditer(r'^## (.*)$',s,re.M))
    nxt=next(labels,None)
    for match in BLOCK.finditer(s):
        while nxt and nxt.start()<match.start():
            last=nxt.group(1).translate(FOLD)
            nxt=next(labels,None)
        assert last
        yield last,s.count('\n',0,match.start(1))+1,match.group(1)

def snake(s):
    for n,line in enumerate(s.splitlines(),1):
        if STARTS[0]<=n<STARTS[-1] and not line.startswith('[^'):
            line=re.sub(r'\[\^\d+\]', '', line)
            if compact(line):
                chapter=sum(start<=n for start in STARTS)
                yield f'ch{chapter}.L{n}',n,line

def scan(base, show=False):
    for book, folder, count in TEXTS:
        paths=subprocess.check_output(['git','-C',str(base),'ls-tree','-r','--name-only',REV,'--','AyurvedaH/'+folder],text=True)
        files=[s.split('/',1)[1] for s in paths.splitlines() if count==1 or re.search(r'/[0-9]+\.md$',s)]
        assert len(files)==count
        for f in files:
            s=read(base,f)
            units=list(snake(s) if count==1 else parts(s))
            assert units
            if count!=1:
                assert len(units)==s.count('<summary>मूलम्</summary>')
            vals=[compact(t) for ref,line,t in units]
            for key in ('Revival compound','Agni syllables','Agni ingredient strings'):
                combined = re.findall(PATTERNS[key], ''.join(vals))
                within = [m for v in vals for m in re.findall(PATTERNS[key],v)]
                assert combined == within, (key, f, 'check block boundary')
            def near(i):
                return range(max(0,i-2),min(len(units),i+3))
            def action(i):
                return any(re.search(ACTION,vals[j]) for j in near(i))
            row = [book,f,len(units)]
            for label, pattern in PATTERNS.items():
                hits=[]
                for i,(ref,line,t) in enumerate(units):
                    if not re.search(pattern,vals[i]):
                        continue
                    if label=='Head near action' and not action(i):
                        continue
                    hits.append(ref)
                    if show:
                        context=' '.join(units[j][2] for j in near(i)) if label=='Head near action' else t
                        print(book,label,ref,line,' '.join(context.split()),sep='\t',file=sys.stderr)
                row.append(' '.join(hits))
            yield row+[BASE+f]

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout',type=Path)
    parser.add_argument('--context',action='store_true')
    args=parser.parse_args()
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['Witness','Path','Blocks or lines',*PATTERNS,'Source'])
    out.writerows(scan(args.checkout,args.context))

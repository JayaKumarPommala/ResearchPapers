"""Reproduce the limited age-word check in the 1938-based e-Suśruta edition.
Use python susruta_yuga.py /path/to/susrutasamhita-full.xml to run offline.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys
import unicodedata
from urllib.request import urlopen
from xml.etree import ElementTree as ET

URL = 'https://sushrutaproject.github.io/eTexts/eSushruta/assets/tei/susrutasamhita-full.xml'
PIN = 'adef51962515178b7a55280ea3b2a657330da06a35c62c9117d0e16696de63db'

def content(element):
    text = element.text or ''
    for child in element:
        if child.tag.rsplit('}', 1)[-1] not in ('note', 'label', 'pb'):
            text += content(child)
        text += child.tail or ''
    return text

def main(data):
    if sha256(data).hexdigest() != PIN:
        raise ValueError('Different edition or revision. Review it before repeating the check.')
    root = ET.fromstring(data)
    sections = root.findall('.//{*}div[@type="sthana"]')
    counts = Counter()
    markers = ['dvāpar', 'tretā', 'kaliyug', 'kṛtayug', 'mahāyug', 'caturyug', 'manvantar']
    hits = {s: [] for s in markers + ['yugam iti', 'viśvāmitrasuta']}
    for part in sections:
        for chapter in part.findall('./{*}div[@type="adhyaya"]'):
            key = part.get('n') + '.' + chapter.get('n')
            counts[int(part.get('n'))] += 1
            blocks = chapter.findall('./{*}ab[@type="mula"]')
            assert blocks
            body = ' '.join(content(b) for b in blocks)
            body = re.sub(r'\s+', ' ', unicodedata.normalize('NFC', body).lower())
            for word in hits:
                if word in body:
                    hits[word].append(key)
    assert [counts[n] for n in range(1,7)] == [46,16,10,40,8,66]
    print('Chapters by section', dict(counts), 'total', sum(counts.values()))
    for word, ids in hits.items():
        print(word, len(ids), *ids)
    assert hits['yugam iti'] == ['1.6']
    assert hits['viśvāmitrasuta'] == ['4.2','6.66']
    assert not any(hits[m] for m in markers)
    print('Literal substring check only. It cannot establish a historical date.')

if __name__ == '__main__':
    if len(sys.argv) > 1:
        main(Path(sys.argv[1]).read_bytes())
    else:
        with urlopen(URL, timeout=60) as response:
            main(response.read())


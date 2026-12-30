"""Offline checks for the published head replacement and reattachment register."""
import csv
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
page = (root / 'index.html').read_text(encoding='utf-8')
records = json.loads(re.search(r'id="data">(.*?)</script>', page)[1])
by_num = {int(d['id'][6:]): d for d in records}
assert len(by_num) == len(records) == 25
assert len({d['work'] for d in records}) == 14
pur = [d for d in records if d['layer'] == 'Purāṇa']
assert len(pur) == 17 and len({d['work'] for d in pur}) == 8
assert sum(len(d['full']) for d in pur) == 41
with open(root / 'audit/verified.csv', encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 54 == sum(len(d['full']) for d in records)
assert len({v['Reference'] for v in rows}) == len(rows)
md = (root / 'README.md').read_text(encoding='utf-8')
for num, d in by_num.items():
    assert any(d['key'] in v['text'] for v in d['full'])
    assert all(x in by_num for x in d.get('related', []))
    for unit in d['full']:
        assert unit['url'].startswith('https://')
        assert re.search('[अ-ह]', unit['text'])
        assert not re.search('[a-zA-Z0-9āīūṛṣś]', unit['text'])
        assert unit['text'].replace('\n','\n> ') in md
        assert any(r['ID']==str(num) and r['Reference']==unit['ref'] and
                   r['Sanskrit']==unit['text'] and r['Source']==unit['url']
                   and r['Key wording in passage']==d['key'] for r in rows)
    for a in d['also']:
        if a['url'].startswith('commentaries/'):
            file, anchor = a['url'].split('#')
            assert f'id="{anchor}"' in (root / file).read_text(encoding='utf-8')
for pair in re.findall(r'href="#compare/(\d+)/(\d+)"', page):
    assert all(int(x) in by_num for x in pair)
glosses = list((root / 'commentaries').glob('*.html'))
assert len(glosses) == 4
assert sum(p.read_text(encoding='utf-8').count('<blockquote') for p in glosses) == 7
for p in glosses + [root / 'index.html']:
    text = p.read_text(encoding='utf-8')
    ids = re.findall(r' id="([^"]+)"', text)
    assert len(ids) == len(set(ids))
    for n in re.findall(r'#reader/entry-(\d+)', text):
        assert int(n) in by_num
    for local in re.findall(r'href="([^"#]+)', text):
        if not local.startswith('https:') and not (p.parent == root and local == '../index.html'):
            assert (p.parent / local).is_file(), local
print('25 selections, 54 primary units, 4 separate commentary pages and all internal references checked.')

# The medical reports have separate navigation and no primary passage IDs.
findings = re.search(r'<section id="findings" hidden>(.*?)</section>', page, re.S)[1]
comparisons = re.search(r'<section id="findings-texts" hidden>(.*?)</section>', page, re.S)[1]
cases = re.findall(r'<article class="finding" data-year="(\d+)" data-kind="(\w+)">(.*?)</article>', findings, re.S)
assert len(cases) == 6
assert {year for year, kind, _ in cases if kind == 'human'} == {'2017', '2023'}
assert {year for year, kind, _ in cases if kind == 'animals'} == {'1908', '1954', '1970', '2025'}
assert all('href="https://' in body for _, _, body in cases)
assert '["Findings", ["findings", "findings-texts"]]' in page
routes = {'animals', 'human'} | {year for year, _, _ in cases}
assert set(re.findall(r'href="#findings/([^"]+)"',page)) == routes
assert comparisons.count('class="f-parallel"') == 4
texts = re.findall(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',comparisons,re.S)
assert len(texts) == 2 and all('यज्ञस्य' in t and not re.search('[a-zA-Z0-9]', t) for t in texts)
print('Six sourced medical reports and four Sanskrit comparisons checked separately.')

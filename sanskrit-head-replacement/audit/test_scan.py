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
assert len(glosses) == 8
assert sum(p.read_text(encoding='utf-8').count('<blockquote') for p in glosses) == 23
for p in glosses + [root / 'index.html']:
    text = p.read_text(encoding='utf-8')
    ids = re.findall(r' id="([^"]+)"', text)
    assert len(ids) == len(set(ids))
    for n in re.findall(r'#reader/entry-(\d+)', text):
        assert int(n) in by_num
    for local in re.findall(r'href="([^"#]+)', text):
        if not local.startswith('https:') and not (p.parent == root and local == '../index.html'):
            assert (p.parent / local).is_file(), local
print('25 selections, 54 primary units, 8 separate commentary pages and all internal references checked.')

# The medical reports have separate navigation and no primary passage IDs.
findings = re.search(r'<section id="findings" hidden>(.*?)</section>', page, re.S)[1]
comparisons = re.search(r'<section id="findings-texts" hidden>(.*?)</section>', page, re.S)[1]
cases = re.findall(r'<article class="finding" data-year="(\d+)" data-kind="(\w+)">(.*?)</article>', findings, re.S)
assert len(cases) == 6
assert {year for year, kind, _ in cases if kind == 'human'} == {'2017', '2023'}
assert {year for year, kind, _ in cases if kind == 'animals'} == {'1908', '1954', '1970', '2025'}
assert all('href="https://' in body for _, _, body in cases)
assert '["Findings", ["findings", "findings-susruta", "findings-yuga", "findings-texts", "findings-revival", "findings-samhitas"]]' in page
routes = {'animals', 'human'} | {year for year, _, _ in cases}
assert set(re.findall(r'href="#findings/([^"]+)"',page)) == routes
assert comparisons.count('class="f-parallel"') == 4
texts = re.findall(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',comparisons,re.S)
assert len(texts) == 2 and all('यज्ञस्य' in t and not re.search('[a-zA-Z0-9]', t) for t in texts)
print('Six sourced medical reports and four Sanskrit comparisons checked separately.')

# Supplemental medical readings are isolated from the primary register.
revival = re.search(r'<section id="findings-revival" hidden>(.*?)</section>', page, re.S)[1]
passages = re.findall(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',revival,re.S)
assert len(passages) == 18
assert all(re.search('[अ-ह]',p) and not re.search(r'[a-zA-Z0-9]',p) for p in passages)
assert sum('मृतसञ्जीवनी' in p for p in passages)==4
assert any('छिन्नभिन्नच्युतास्थीनां सन्धानमचिराद्भवेत्' in p for p in passages)
assert revival.count('>Devanāgarī chapter</a>') == len(passages)
assert revival.count('>GRETIL source lines</a>') == len(passages)
assert 'href="#commentaries"' in revival
with (root/'audit/revival.csv').open(encoding='utf-8') as f:
    coverage = list(csv.DictReader(f))
assert [(r['Work'],int(r['Chapter'])) for r in coverage] == (
    [('Agni',i) for i in range(278,292)] + [('Garuda I',i) for i in range(142,205)])
assert sum(int(r['Distinct base numbers']) for r in coverage)==2639
for start,end,total in [(0,8,322),(8,14,230),(14,18,133),(18,40,779),(40,47,368),(47,77,807)]:
    assert sum(int(r['Distinct base numbers']) for r in coverage[start:end])==total
assert [(r['Work'],r['Chapter'],r['Compound']) for r in coverage if r['Compound']] == [
    ('Agni','278','1 2'),('Agni','284','1'),('Agni','285','24')]
assert [(r['Work'],r['Chapter'],r['Union stems']) for r in coverage if r['Union stems']] == [
    ('Agni','291','30'),('Garuda I','171','11')]
print('Revival findings checked across 77 chapters, four compound matches and 18 Sanskrit units.')

# The four medical witnesses remain outside the primary register.
medical = re.search(r'<section id="findings-samhitas" hidden>(.*?)</section>', page, re.S)[1]
parts = re.findall(r'<div id="sam-([^"]+)" hidden>', medical)
assert parts == ['overview','caraka','bhela','children','poison','head','audit']
assert re.findall('data-part="([^"]+)"',medical) == parts
assert json.loads(re.search(r'const samhitaParts=(.*?);',page)[1]) == parts
cards = re.findall(r'<article class="passage">(.*?)</article>', medical, re.S)
assert len(cards) == 28
for card in cards:
    text = re.search(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',card,re.S)[1]
    assert re.search('[अ-ह]',text) and not re.search('[a-zA-Z0-9āīūṛṣś]',text)
    assert 'class="translation"' in card and 'href="https://' in card
assert sum('मृतसञ्जीवनं परम्' in c or 'मृतसंजीवनं परम्' in c for c in cards)==4
assert any('हिलिमिलि' in c and 'महागन्धहस्ती' in c for c in cards)
assert any('शिरश्छिन्नं पुनस्ताभ्यां समाहितम्' in c for c in cards)
assert 'मृत इति मृत इव' not in medical and 'दक्षस्य हीत्यादि' not in medical
for name,n in [('cakrapani',6),('sivadasa',3)]:
    html = (root/'commentaries'/f'{name}.html').read_text(encoding='utf-8')
    md = (root/'commentaries'/f'{name}.md').read_text(encoding='utf-8')
    quotes = re.findall(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',html,re.S)
    assert len(quotes)==n
    assert all(s in md and not re.search('[a-zA-Z0-9]',s) for s in quotes)
    assert ('मृत इति मृत इव' in html) == (name=='cakrapani')
    for anchor in re.findall(f'commentaries/{name}.html#([^"]+)',medical):
        assert f'id="{anchor}"' in html
for p in [root/'index.html',*glosses]:
    for ref in re.findall('href="[^"]*#findings-samhitas/([^"]+)"',p.read_text(encoding='utf-8')):
        assert ref in parts
with (root/'audit/samhitas.csv').open(encoding='utf-8') as f:
    medical_rows = list(csv.DictReader(f))
assert len(medical_rows)==137
assert all(r['Source'].endswith('/'+r['Path']) for r in medical_rows)
for book, count, total in [('Caraka',120,10896), ('Bhela',8,2973),
                           ('Kasyapa (Vrddhajivakiya)',8,5002), ('Kasyapa (snakebite)',1,1902)]:
    rows = [r for r in medical_rows if r['Witness']==book]
    assert len(rows)==count and sum(int(r['Blocks or lines']) for r in rows)==total
assert [r['Revival compound'] for r in medical_rows if r['Revival compound']] == [
    '6.23.37 6.23.58 6.23.60', 'ch8.L2219 ch8.L2225 ch8.L2230 ch10.L2735']
assert all(not r['Agni syllables'] and not r['Agni ingredient strings'] for r in medical_rows)
assert [r['Syllable pair'] for r in medical_rows if r['Syllable pair']] == ['6.23.94','8.6.79.p32']
assert any('6.1.4.41' in r['Head near action'].split() for r in medical_rows)
print('Medical findings checked across 137 source files, 28 Sanskrit selections and two separate commentators.')

# Compare the three Suśruta passages without mixing their genres or their glosses.
susruta = re.search(r'<section id="findings-susruta" hidden>(.*?)</section>', page, re.S)[1]
parts = re.findall(r'<div id="su-([^"]+)" hidden>', susruta)
assert parts == ['overview','yajna','nose','neck','studies']
assert re.findall('data-part="([^"]+)"',susruta) == parts
assert json.loads(re.search(r'const susrutaParts=(.*?);',page)[1]) == parts
verses = re.findall(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',susruta,re.S)
assert len(verses) == 9 and verses[0] == texts[1]
assert all(re.search('[अ-ह]',v) and not re.search('[a-zA-Z0-9āīūṛṣś]',v) for v in verses)
assert [v.split()[-2] for v in verses[1:]] == ['२७','२८','२९','३०','३१','३१','३२','३३']
assert 'ताभ्यां यज्ञस्य शिरः संहितम्' in verses[0] and 'गण्डपार्श्वादुत्कृत्य' in verses[2]
assert verses[6].startswith('कर्णं') and verses[7].startswith('कृकाटिकान्ते')
assert 'निःशेषतश्छिन्नम्' not in susruta
assert 'journaljpri.com/index.php/JPRI/article/view/2945' in susruta
assert all(f'href="#findings/{y}"' in susruta for y in (1970,2017,2023,2025))
gloss = (root/'commentaries/dalhana.html').read_text(encoding='utf-8')
excerpts = re.findall(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',gloss,re.S)
assert len(excerpts)==6 and 'पारम्पर्योपदेश' in excerpts[0] and 'निःशेषतश्छिन्नम्' in excerpts[2]
assert all('> '+q.replace(chr(10),chr(10)+'> ') in (root/'commentaries/dalhana.md').read_text(encoding='utf-8') for q in excerpts)
for anchor in re.findall('commentaries/dalhana.html#([^"]+)',page):
    assert f'id="{anchor}"' in gloss
for p in [root/'index.html',*glosses]:
    html = p.read_text(encoding='utf-8')
    for ref in re.findall('href="[^"]*#findings-susruta/([^"]+)"',html):
        assert ref in parts
    if p in glosses:
        nav=html.split('</nav>')[0]
        names=re.findall(r'<a href="([a-z]+.html)"(?: aria-current="true")?>([^<]+)</a>',nav)
        assert len(names)==len(set(n for _,n in names))==8
        assert dict(names)['gangasahaya.html']=='Gaṅgāsahāya Śarman'
        assert dict(names)['cakrapani.html']=='Cakrapāṇidatta · Āyurvedadīpikā'
        assert dict(names)['bhanumati.html']=='Bhānumatī'
        assert dict(names)['dalhana.html']=='Ḍalhaṇa'
        assert f'href="{p.name}" aria-current="true"' in nav
print('Suśruta comparison, nine Sanskrit units, six separate glosses and commentary menus checked.')

# Yuga findings are supplementary and carry their own numbered source register.
chron = re.search(r'<section id="findings-yuga" hidden>(.*?)</section>', page, re.S)[1]
parts = re.findall(r'<div id="yu-([^"]+)" hidden>', chron)
assert parts == ['overview', 'family', 'kasi', 'sages', 'cycles', 'sources']
assert re.findall('data-part="([^"]+)"',chron) == parts
assert json.loads(re.search(r'const yugaParts=(.*?);',page)[1]) == parts
with (root/'audit/yuga.csv').open(encoding='utf-8-sig',newline='') as stream:
    units=list(csv.DictReader(stream))
assert len(units)==len(set(r['Reference'] for r in units))==78
assert [r['Sanskrit'] for r in units]==re.findall(r'<blockquote lang="sa-Deva">(.*?)</blockquote>',chron,re.S)
assert [r['English'] for r in units]==re.findall(r'<p class="translation">(.*?)</p>',chron,re.S)
for r in units:
    assert r['Source'].startswith('https://') and r['Source'] in chron
    assert r['Reference'] in chron and r['English']
    assert not re.search(r'[^\u0900-\u097f \n,()–\-]',r['Sanskrit'])
    assert r['Sanskrit'].endswith('॥ '+r['Reference'].split()[-1].split('.')[-1].translate(str.maketrans('0123456789','०१२३४५६७८९'))+' ॥')
assert 'द्वापरे सुश्रुतो मतः' in units[0]['Sanskrit']
assert 'एकोनविंश्यां त्रेतायां' in chron and 'अत्रिरेकोनविंशे' in chron
assert 'द्वितीये द्वापरे' in chron and 'विश्वामित्रसुतं शिष्यमृषिं' in chron
assert 'आयुर्व्वेदपारदर्शी' not in chron and 'परमकारुणिको' not in chron
for p in [root/'index.html',*glosses,*(root/'references').glob('*.html')]:
    text=p.read_text(encoding='utf-8')
    for part in re.findall(r'href="[^"]*#findings-yuga/([^"]+)',text):
        assert part in parts
    for file,anchor in re.findall(r'href="((?:references|commentaries)/[^"#]+\.html)#([^"]+)"',text):
        assert 'id="'+anchor+'"' in (root/file).read_text(encoding='utf-8')
assert (root/'references/sen.html').exists() and (root/'references/sabdakalpadruma.html').exists()
assert 'परमकारुणिको' in (root/'commentaries/bhanumati.html').read_text(encoding='utf-8')
print('78 chronology units, six topic routes, separate commentary and reference pages checked.')

# Verify that the Markdown companion and HTML present the same evidence.
from collections import Counter
md = (root / 'README.md').read_text(encoding='utf-8')
companion = (root / 'SUSRUTA.md').read_text(encoding='utf-8')
assert 'SUSRUTA.md' in md and 'SUSRUTA.md' in chron
assert Counter(row['Topic'] for row in units) == {
    'Conclusion': 2, 'Family & teacher': 17, 'Kings of Kāśī': 29,
    'Bharadvāja': 12, 'Numbered cycles': 18
}
assert [int(n) for n in re.findall('data-label="Units">([0-9]+)<',chron)] == [2,17,29,12,18]
for row in units:
    assert all(row[key] in companion for key in ['Reference','English','Source'])
    assert row['Sanskrit'].replace(chr(10),'  '+chr(10)+'> ') in companion
for v in verses:
    assert v.replace(chr(10),'  '+chr(10)+'> ') in companion
for phrase in ('Dhanvantari (Divodāsa) → Suśruta', 'Sūtrasthāna 6.9', 'Nidānasthāna 7.3', 'Kalpasthāna 1.3'):
    assert all(phrase in text for text in (companion,md,chron))
print('Markdown matches all 78 chronology and 9 surgical units.')

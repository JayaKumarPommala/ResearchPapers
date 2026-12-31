"""Recheck the indexed scope and the full Sanskrit edition and all excerpts from local source files."""
import argparse
import bz2
from collections import Counter
from hashlib import file_digest
from pathlib import Path
import re
from zipfile import ZipFile

from indic_transliteration.sanscript import transliterate, IAST, DEVANAGARI
from lxml import etree

from corpus import PURANAS, EXTRA, EPICS, ROWS

# These are search aids. A match is not a finding. Further words can be checked in context.
stems='ब्रह्म पद्म विष्णु शिव श्रीमद्भागवत नारद मार्कण्डेय अग्नि भविष्य ब्रह्मवैवर्त लिङ्ग वराह स्कन्द वामन कूर्म मत्स्य गरुड ब्रह्माण्ड वायु देवीभागवत'.split()
keys='br pa vi sh bh na ma ag fv bv li va sk vm ku mt ga ba vy db'.split()
def article(s):
    s=s.replace('_',' ').split('/')[0].strip().split('-')[0].strip()
    if s.startswith('श्रीविष्णुपुराणम्'):return 'vi'
    return dict(zip([n+'पुराणम्' for n in stems],keys)).get(s)
def norm(v):
    return re.sub(r'[\s०-९\d.,।॥()\[\]‌‍ःऽ]','',v).replace('ण्ड','ंड').replace('ङ्ग','ंग').replace('ञ्च','ंच').replace('त्त्','त्')

M=r'ब्रह्मांड(?:ान[ािी्य]|ै|ेषु|कोट|शत|सहस्र|लक्ष|समूह|माल|गण|राश|पंक्त|बृंद|वृंद|ातीत|ांतर|ान्तर)|(?:कोटि|शत|अनंत|नान|अन्य|प्रति|प्रत्येक|अनेक|द्वितीय|सहस्र|नानात्व|सर्व)ब्रह्मांड|ांडकोट|ांडानि|अंडानि|अंडानां|अंडेषु|अंडराश|विश्वकोट|प्रतिविश्व|लोकानन्यान्|ब्रह्माणोबह|ब्रह्मणांकोट|विश्वानांकोट'
G=r'स्त्रीत्व|पुंस्त्व|पुंस्त्|स्त्रीभूत|स्त्रीभाव|स्त्रीरूप|स्त्रीवेष|नारीत्व|नारीरूप|पुरुषत्व|पुरुषरूप|पुंभाव|पुमानभू|पुमानभव|स्त्रीबभूव|स्त्रीभव|नारीबभूव|नारीभव|स्त्रीतां|योषिद्रूप|योषित्त्व|नपुंसकत्|क्लीबत्व|मोहिनीरूप|मोहिनीमूर्त|अर्द्ध?नारी|अर्द्ध?स्त्री|शिखंडी|सुद्युम्न|पुंलिंग|पुंल्लिंग|स्त्रीलिंग|स्तनाव|लिंगपरिव'
C=r'कल्पेकल्प|कल्पांतर|कल्पान्तर|पूर्वकल्प|पूर्वेकल्प|गतकल्प|कल्पेषु|कल्पंप्रति|प्रतिकल्प|सर्गेसर्ग|सर्गांतर|सर्गान्तर|पुनः?सृज|भूयः?सृज|विसृजामिपुन|सृजतेपुन|सृजतिपुन|सृष्टिपुन|प्रति[सश]र्ग|पूर्वसर्ग|सर्गास्तु|नवसर्ग|अष्टौसर्ग|सर्गोनव|सर्गाणां|भूतसर्ग|ससर्जपुन|प्रतिमन्वन्तर|कल्पानां|कल्पाः?प्रोक्त|ब्रह्मणोदिने|कल्पादौ|कल्पक्षये|पुनस्सृज'

rx=[r'brahmāṇḍ|aṇḍakoṭ|lokān *any|anyāṃl *lok|anyān *lok|aparāṃ|saptarṣīn *apar|trīṃl *lokān|indram *any|anyam *indr|koṭi.{0,9}aṇḍ',r'strī(tv|bh|rūp|liṅg|veṣ|kṛt)|striyaṃ *kṛ|puṃstv|puṃbhāv|puruṣatv|puruṣabhūt|liṅgā.*puruṣ|napuṃsak|klībatv|nārītv|mohinī|ardhanār|strī *bhav|kimpuruṣī|kiṃpuruṣī',r'pratisarg|sarge *sarge|pūrvasarg|sargāntar|kalpe *kalpe|kalpādau|kalpānt|pūrvakalp|kalpakṣay|sṛj.*puna|puna.*sṛj|salilam *evā|saptamaṃ *janma|yuge *yuge|asṛjac *ca *jagat']


from full_text import readings, compact as letters
from collections import defaultdict
from corpus import WORKS, ROOT

def stored_units():
    lookup = defaultdict(list)
    for work in WORKS:
        for key, name, tags, extra, runs in readings(work):
            for run in runs:
                source = work if work in EPICS else run['url'].split('oldid=')[1]
                for line in run['verses']:
                    number = line.rsplit(' ॥ ', 1)[1][:-2]
                    n = ''.join(str(int(c)) if c.isdecimal() else c for c in number)
                    ref = run['ref'].rpartition('.')[0]
                    ref = (ref+'.' if ref else '')+n
                    lookup[source].append((key, ref, line.rsplit(' ॥ ', 1)[0]))
    return lookup

full = stored_units()

def source_letters(text):
    # Exclude only the metrical labels found inside these passages. Preserve
    # parenthetical readings, including the end of Varāha 10.27.
    return letters(re.sub(r'\(\s*(?:अनुष्टुप्|मिश्र|शार्दूलविक्रीडित)\s*\)', '', text))


def load_spans():
    """Read a fixed, independently stored alignment. Never infer it from the text under test."""
    rows = (ROOT / 'source-spans.tsv').read_text(encoding='utf-8').splitlines()
    spans = {}
    ends = {}
    for row in rows[1:]:
        rev, key, ref, start, end = row.split('\t')
        start, end = int(start), int(end)
        assert (rev,key,ref) not in spans and end > start >= ends.get((rev,key), 0), row
        ends[rev,key] = end
        spans[rev,key,ref] = (start, end)
    keys = [(rev,key,ref) for rev, records in full.items() if rev not in EPICS
            for key,ref,_ in records]
    assert len(keys) == len(spans) and set(keys) == set(spans)
    return spans


def check_purana(source, text, spans):
    if source not in full:
        return 0
    flat = source_letters(text)
    for key, ref, q in full[source]:
        start, end = spans[source, key, ref]
        assert end <= len(flat) and flat[start:end] == letters(q), (source, key, ref, start, end)
    return len(full[source])


def check_epics(lines):
    checked = 0
    for work, data in lines.items():
        grouped = defaultdict(list)
        for lineid, txt in data.items():
            grouped[re.sub(r'[a-z]+$', '', lineid)].append(txt)
        for key, ref, q in full[work]:
            orig = ''.join(grouped[ref]).replace('ü','u')
            actual = transliterate(q, DEVANAGARI, IAST)
            trim = lambda s: re.sub(r"[\s;|।॥'\-–.,!?]",'',s)
            assert trim(orig)==trim(actual), (ref, orig, actual)
            checked += 1
    assert checked == 1349
    return checked


def snapshot(path, sha):
    with path.open('rb') as f:
        actual = file_digest(f, 'sha256').hexdigest()
    if actual != sha:
        raise ValueError(f'{path} is a different snapshot ({actual})')


def compact(text):
    return re.sub(r'[\s‌‍]', '', text)


def puranas(path):
    snapshot(path, 'c73e87be59e49072ff81bc9280e5fae4c3ebebb0fd1a3e3ac94c677503fdb23b')
    spans = load_spans()
    indexed = Counter()
    verified_units = 0
    checked = set()
    by_rev = {}
    for row in ROWS:
        if row['work'] not in EPICS:
            by_rev.setdefault(row['key'], []).append(row)
    with bz2.open(path) as stream:
        source = etree.iterparse(stream, events=('end',), tag='{*}page',
                                 resolve_entities=False, no_network=True, huge_tree=True)
        for _, page in source:
            name = page.findtext('{*}title')
            work = article(name)
            if (work and '/' in name and page.findtext('{*}ns') == '0'
                    and page.find('{*}redirect') is None):
                rev = page.find('{*}revision')
                text = rev.findtext('{*}text') or ''
                text = re.sub(r'<!--.*?-->|<ref\b.*?</ref>|<[^>]*>|\{\{[^{}]*\}\}', ' ', text, flags=re.S)
                flat = norm(text)
                if len(re.findall('[ऀ-ॿ]', flat)) >= 350:
                    indexed[work] += 1
                    verified_units += check_purana(rev.findtext('{*}id'), text, spans)
                    for t, pattern in zip('MGC', (M,G,C)):
                        if re.search(pattern, flat):
                            indexed[work+t] += 1
                    for row in by_rev.get(rev.findtext('{*}id'), []):
                        assert work == row['work'] and name.replace(' ', '_') == row['source'], row
                        assert compact(row['sanskrit']) in compact(text), row
                        checked.add(row['id'])
            page.clear()
            while page.getprevious() is not None:
                del page.getparent()[0]
    assert verified_units == sum(len(v) for k,v in full.items() if k not in EPICS) == 5221
    print(verified_units, 'full Purāṇic units checked against their revisions')
    for code, (name, count) in {**PURANAS, **EXTRA}.items():
        assert indexed[code] == count, name
        print(name, count, 'pages. Candidate pages M/G/C', *(indexed[code+t] for t in 'MGC'))
    return checked


def identifier(t):
    return '.'.join(str(int(n)) for n in re.findall(r'\d+',t))


def epics(maha, rama):
    snapshot(maha, '1662631fcd82b58786b9152d5e65aee732283ba2b1bc3b0d8982f1eb67725527')
    snapshot(rama, 'a569551e8a972935d540bc53e57effa919868367234ab3b5334d07a1e7f84901')
    lines = {'mb':{}, 'rm':{}}
    with ZipFile(maha) as archive:
        body = archive.read('MBH1-18U.HTM').decode('utf-8')
    for ref, pad, s in re.findall(r'^(\d+,\d+\.\d+)([a-z]?)(?:\t|<>)([^<\n]+)',body,re.M):
        lines['mb'][identifier(ref)+pad] = s
    parser = etree.XMLParser(collect_ids=False, resolve_entities=False, no_network=True)
    for item in etree.parse(str(rama), parser).iter('{*}l'):
        ref = item.get('{http://www.w3.org/XML/1998/namespace}id', '')
        if ref.startswith('R_'):
            key = identifier(ref)+re.search(r'[a-z]+$', ref)[0]
            lines['rm'][key] = lines['rm'].get(key, '')+''.join(item.itertext())
    print(check_epics(lines), 'full epic units checked against all their numbered lines')
    for code, data in lines.items():
        assert len({k.split('.')[0] for k in data}) == EPICS[code][1]
        chapters = {k.rsplit('.',1)[0] for k in data}
        assert len(chapters) == {'mb':1995, 'rm':606}[code]
        counts = [sum(bool(re.search(p,s)) for s in data.values()) for p in rx]
        print(EPICS[code][0], len(chapters), 'chapter keys. Candidate lines M/G/C', *counts)
    checked = set()
    for row in ROWS:
        if row['work'] in EPICS:
            text = lines[row['work']][row['key']]
            assert text == row['source'], row
            assert compact(transliterate(row['sanskrit'], DEVANAGARI, IAST)) in compact(text), row
            checked.add(row['id'])
    return checked


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('wiki', type=Path, help='sawikisource-20261201-pages-articles.xml.bz2')
    parser.add_argument('maha', type=Path, help='mbh1-18u.zip')
    parser.add_argument('rama', type=Path, help='sa_rAmAyaNa.xml')
    args = parser.parse_args()
    verified = epics(args.maha, args.rama) | puranas(args.wiki)
    assert verified == {row['id'] for row in ROWS}
    print(len(verified), 'quoted passages verified')

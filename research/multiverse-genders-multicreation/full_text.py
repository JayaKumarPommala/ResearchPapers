"""Build the offline reader from the per-work Markdown edition."""
from html import escape
from collections import Counter
import re
from corpus import ROOT, WORKS, THEMES, BY_ID, label

DEVA = '०१२३४५६७८९'
NUMBERS = str.maketrans('0123456789', DEVA)
def compact(s):
    return re.sub(r'[^ऀ-ॣॱ-ॿ]', '', s)

def readings(work):
    """Parse structured Markdown. Fail the build on missing or misnumbered lines."""
    s = (ROOT/'sanskrit'/(work+'.md')).read_text(encoding='utf-8')
    blocks = re.split(r'<a id="read-([a-z0-9-]+)"></a>\n\n## ', s)
    for key, block in zip(blocks[1::2], blocks[2::2]):
        assert key.startswith(work+'-')
        parts = block.split('\n\n## Additional concordance')[0].strip().split('\n\n')
        name, meta = parts[:2]
        topics = [k for k,v in THEMES.items() if v in meta.split('**')[1].split(' · ')]
        assert topics
        extra = '-ws' in key and key != 'sk-ws68615'  # complete Brahmottara 9, retaining its original link
        runs = []
        for part in parts[2:]:
            if part.startswith('### '):
                runs.append(dict(ref=part[4:], note='', verses=[]))
            elif part.startswith('['):
                runs[-1]['url'] = part.split('](')[1][:-1]
            elif part.startswith('*'):
                runs[-1]['note'] = part.strip('*')
            else:
                assert re.fullmatch(r'[^<>]+ ॥ [०-९]+[कख]? ॥',part), (key,part[:50])
                runs[-1]['verses'].append(part)
        assert runs
        for run in runs:
            start, _, end = run['ref'].split('.')[-1].partition('–')
            actual = [q.rsplit(' ॥ ', 1)[1][:-2] for q in run['verses']]
            expected = [str(n).translate(NUMBERS) for n in range(int(start), int(end or start)+1)]
            if key == 'ku-ws46779':
                i = expected.index('३३')
                expected[i:i+1] = ['३३क', '३३ख']
            assert actual == expected, (key,run['ref'],actual)
        if key in BY_ID:
            assert any(compact(BY_ID[key]['sanskrit']) in compact(q)
                       for run in runs for q in run['verses']), key
        yield key, name, topics, extra, runs

def edition(document_link):
    stats = Counter()
    ids = set()
    content = []
    opts = []
    sources = set()
    for w in WORKS:
        sections = list(readings(w))
        work = label(w)
        count = sum(len(r['verses']) for *_,runs in sections for r in runs)
        opts.append(f'<option value="{w}">{work} ({count:,})</option>')
        content.append(f'<section class="volume" data-code="{w}"><div class="volume-heading">'
                       f'<h2>{work}</h2>{document_link("sanskrit/"+w+".md","Markdown")}</div>')
        for key, name, topics, extra, runs in sections:
            assert key not in ids
            ids.add(key)
            kind = 'match' if extra else 'study'
            total = sum(len(r['verses']) for r in runs)
            stats[kind] += total
            stats[kind+'-groups'] += 1
            addresses = ' · '.join(r['ref'] for r in runs)
            topic = ' · '.join(THEMES[t] for t in topics)
            sections_html = []
            for run in runs:
                ref = run['ref']
                url = run['url']
                note = f'<p class="copy-note">{escape(run["note"])}</p>' if run['note'] else ''
                sections_html.append(f'<div class="verse-run"><div class="source-bar">'
                                     f'<strong>{escape(ref)}</strong><a href="{escape(url)}">Sanskrit source ↗︎</a></div>{note}')
                for q in run['verses']:
                    n = q.rsplit(' ॥ ', 1)[1][:-2]
                    src = (w,url.split('#')[0] if w!='rm' else ref.rsplit('.',1)[0],n)
                    assert src not in sources, src
                    sources.add(src)
                    words, number = q.rsplit(' ॥ ',1)
                    lines = re.sub(r'(?<=[।॥]) *(?=[^०-९ ।॥])',chr(10),words)
                    sections_html.append(f'<p lang="sa">{escape(lines)} <span class="endno">॥ {number}</span></p>')
                sections_html.append('</div>')
            tag = 'Concordance · ' if extra else ''
            back = f'<a href="#text-{key}">Interpretation</a>' if key in BY_ID else ''
            content.append(f'<details class="reading-set" data-themes="{"".join(topics)}" data-part="{kind}" '
                           f'data-size="{total}" id="read-{key}"><summary>'
                           f'<span class="run-tag">{work} · {tag}{topic}</span>'
                           f'<span class="run-name">{escape(name)}</span>'
                           f'<span class="run-ref">{escape(addresses)} · {total} units</span>'
                           f'</summary><div class="refs"><a href="#read-{key}">Link to this reading</a>{back}'
                           f'<a href="#fulltext">Back to filters ↑</a></div>'+''.join(sections_html)+
                           f'<div class="refs"><a href="#fulltext">Back to filters ↑</a></div></details>')
        content.append('</section>')
    assert set(BY_ID).issubset(ids)
    total = stats['study']+stats['match']
    options = ''.join(f'<option value="{k}">{name}</option>' for k,name in THEMES.items())
    body = f"""<div class="edition-note">Read a complete passage, including the verses around it.
    The <strong>concordance</strong> collects further matches for Sanskrit terms. Some describe imagery or social roles.
    A match alone cannot establish a separate cosmos or a change of sex.</div>
    <div class="edition-controls">
    <label>Collection<select id="set-select"><option value="">All readings</option>
    <option value="study">Main readings</option><option value="match">Concordance</option></select></label>
    <label>Text<select id="book-select"><option value="">All 22 texts</option>{''.join(opts)}</select></label>
    <label>Theme<select id="theme-select"><option value="">All themes</option>{options}</select></label>
    <label class="lookup">Search in Sanskrit or by title and reference<input id="verse-search" type="search"
    placeholder="सप्तमं जन्म, Arjuni, 12.335.39…"></label>
    <button type="button" id="reset-verse">Clear</button>
    <div class="edition-actions"><output aria-live="polite" id="verse-count"></output>
    <button id="expand-verse" type="button">Open results</button>
    <button id="fold-verse" type="button">Close all</button>
    <button id="print-verse" type="button">Print results</button></div></div>
    <details class="method"><summary>How to read the numbers and source notes</summary>
    <p>Each unit follows its source. Some are short single lines or complete prose paragraphs.
    A source link opens the corresponding chapter or saved revision. Edition notes record numbering irregularities.
    “Print results” opens all filtered readings for printing, then restores the folded sections.
    The toolbar prints only open readings when some are open. A folded selection prints in full.
    For a specific verse try 74.145, 5.74.145 or ५.७४.१४५ with the Padma filter.</p>
    <p>The eighteen Purāṇas follow the list in Bhāgavata 12.13. Vāyu and Devī Bhāgavata are further comparisons.
    This is a thematic selection from digital witnesses. Different recensions can preserve other readings.</p>
    <div class="refs">{document_link("edition-notes.md","Editorial method")}{document_link("sanskrit/README.md","All Markdown texts")}
    <a href="#audit">Audit and additions</a><a href="#commentaries">Commentaries</a></div></details>
    <div class="edition-jumps"><span>Start with</span><a href="#read-mb-7">Brahmā’s births</a>
    <a href="#read-pa-3">Arjunī</a><a href="#read-bh-yasoda">Yaśodā</a><a href="#read-rm-1">Triśaṅku</a></div>"""
    lead = (f'{stats["study"]:,} numbered units in {stats["study-groups"]} main readings, plus '
            f'{stats["match"]:,} in the concordance. The original Sanskrit appears in Devanāgarī.')
    print('Full reader',dict(stats),'total',total)
    return lead, body+''.join(content)

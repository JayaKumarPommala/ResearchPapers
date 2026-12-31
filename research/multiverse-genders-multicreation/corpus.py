"""Publish the selected Sanskrit passages to Markdown and the single-file reader."""
import csv
from collections import Counter
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
LIVE = 'https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/'
THEMES = {'M': 'Multiverse', 'G': 'Gender and form', 'C': 'Multiple creations'}
# The units here are article pages in the search index, never chapter counts.
PURANAS = {
    'br': ('Brahma', 246), 'pa': ('Padma', 710), 'vi': ('Viṣṇu', 125),
    'sh': ('Śiva', 481), 'bh': ('Bhāgavata', 354), 'na': ('Nārada', 207),
    'ma': ('Mārkaṇḍeya', 43), 'ag': ('Agni', 381), 'fv': ('Bhaviṣya', 600),
    'bv': ('Brahmavaivarta', 284), 'li': ('Liṅga', 164), 'va': ('Varāha', 220),
    'sk': ('Skanda', 1726), 'vm': ('Vāmana', 101), 'ku': ('Kūrma', 99),
    'mt': ('Matsya', 291), 'ga': ('Garuḍa', 320), 'ba': ('Brahmāṇḍa', 159),
}
EXTRA = {'vy': ('Vāyu', 113), 'db': ('Devī Bhāgavata', 329)}
EPICS = {'mb': ('Mahābhārata', 18), 'rm': ('Vālmīki Rāmāyaṇa', 7)}
WORKS = {**PURANAS, **EPICS, **EXTRA}
with (ROOT/'evidence.tsv').open(encoding='utf-8') as stream:
    ROWS = list(csv.DictReader(stream, delimiter='\t'))
assert {r['work'] for r in ROWS} == set(WORKS)
assert len({r['id'] for r in ROWS}) == len(ROWS)
assert all(r['theme'] in THEMES and re.search('[अ-ह]', r['sanskrit']) for r in ROWS)
assert sum(v[1] for v in PURANAS.values()) == 6511

def label(code):
    name, count = WORKS[code]
    return name if code in EPICS else name + ' Purāṇa'

def group(code):
    return 'Two epics' if code in EPICS else 'Additional comparison' if code in EXTRA else 'Eighteen Purāṇas'

def links(row):
    code, key = row['work'], row['key']
    if code == 'rm':
        a, b, c = map(int, re.findall(r'\d+', key))
        return [('GRETIL · '+key, 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_rAmAyaNa.htm#R_%d.%03d.%03d' % (a,b,c))]
    if code == 'mb':
        chapter = key.rsplit('.', 1)[0]
        base = 'https://ambuda.org/texts/mahabharatam/'
        result = [('Ambuda · '+chapter, base+chapter)]
        if chapter == '1.16':
            result.append(('Return · 1.17', base+'1.17'))
        return result
    base = 'https://sa.wikisource.org/'
    return [('Sanskrit chapter',base+'wiki/'+row['source']),
            ('Revision '+key,base+'w/index.php?oldid='+key)]

# Links for comparing accounts, including passages with similar language.
PARALLELS = [
    ('sh-2','vi-1'), ('sh-1','bh-2'), ('ku-1','li-1'), ('fv-1','fv-2','fv-3'),
    ('ba-2','fv-3','na-4'), ('pa-1','ba-1'), ('bv-1','db-1'), ('na-1','bv-3'),
    ('pa-3','na-2','va-1'), ('vi-2','ma-1','li-2'), ('br-1','ma-1','rm-6'),
    ('rm-3','bh-3'), ('rm-4','rm-5'), ('rm-1','mb-1','mb-2'), ('mb-3','ag-1'),
    ('vi-3','bv-2','ga-1'), ('mt-2','pa-4'), ('mb-7','ag-2','mt-1'),
    ('mb-8','vi-4','ma-2'), ('vm-2','va-2','bh-1')
]
BY_ID = {r['id']:r for r in ROWS}
assert all(k in BY_ID for group_ids in PARALLELS for k in group_ids)

def passage(row):
    loc = escape(row['location'])
    topic = THEMES[row['theme']]+' · '+row['kind']
    refs = links(row)
    anchor = 'text-'+row['id']
    urls = ' · '.join(f'[{name}](<{href}>)' for name,href in refs)
    head = row['title']
    q, reading = row['sanskrit'], row['reading']
    md = f"### {head}\n\n**{loc}** · {topic}\n\n> {q}\n\n{reading}\n\n{urls} · [Open entry]({LIVE}#{anchor})\n"
    md += f"\n[Complete Sanskrit with context](sanskrit/{row['work']}.md#read-{row['id']}) · [Read on the website]({LIVE}#read-{row['id']})\n"
    together = []
    for ids in PARALLELS:
        if row['id'] in ids:
            together.extend(k for k in ids if k != row['id'])
    compare = ''
    if together:
        peer_links, md_links = [], []
        for k in dict.fromkeys(together):
            other = BY_ID[k]
            ref = re.split(r', (?=\d+(?:–|,|$))',other['location'])[0]
            name = WORKS[other['work']][0]+' '+ref
            peer_links.append(f'<a href="#text-{k}">{escape(name)}</a>')
            md_links.append(f'[{name}]({LIVE}#text-{k})')
        compare = '<div class="compare">Compare with ' + ' · '.join(peer_links) + '</div>'
        md += chr(10)+'Compare with '+' · '.join(md_links)+chr(10)
    urls = ''.join(f'<a href="{escape(href)}">{name} ↗︎</a>' for name,href in refs)
    html = f"""<article class="verse record" id="{anchor}" data-theme="{row['theme']}">
<div class="eyebrow">{escape(topic)}</div>
<h3><a href="#{anchor}">{escape(head)}</a></h3>
<div class="locator">{label(row['work'])} · {loc}</div>
<blockquote lang="sa">{escape(q)}</blockquote>
<a class="full-link" href="#read-{row['id']}">Full Sanskrit with context →</a>
<p>{escape(reading)}</p>{compare}
<div class="refs">{urls}<a href="#corpus">Back to filters ↑</a></div></article>"""
    return md,html

def publish(render):
    method = (ROOT/'survey-method.md').read_text(encoding='utf-8').strip()
    total = Counter(r['theme'] for r in ROWS)
    summary = ' · '.join(f'{total[t]} {name.lower()}' for t,name in THEMES.items())
    intro = (f'{len(ROWS)} selected passages across the eighteen Purāṇas, both Sanskrit epics and two further comparisons. '
             'The labels distinguish an event in the story from an image, a possibility or a statement about time.')
    md = ['# Sanskrit evidence by text', intro, summary,
          f'[Complete Devanāgarī readings](sanskrit/README.md) · [Search these passages]({LIVE}#corpus) · [Main study](study.md) · [Commentaries](commentaries.md)',
          '## How the texts were checked', method, '## Index',
          '| Text | Material searched | Multiverse | Gender and form | Multiple creations |',
          '| --- | --- | --- | --- | --- |']
    options = ''.join(f'<option value="{k}">{v} ({total[k]})</option>' for k,v in THEMES.items())
    works = ''
    content, chapters = [], []
    for subset in (PURANAS,EPICS,EXTRA):
        works += f'<optgroup label="{group(next(iter(subset)))}">'
        for code,(name,n) in subset.items():
            rows = [r for r in ROWS if r['work']==code]
            counts = Counter(r['theme'] for r in rows)
            desc = f'{n:,} '+('books' if code in EPICS else 'indexed pages')
            title = label(code)
            works += f'<option value="{code}">{title} ({len(rows)})</option>'
            md.append(f'| [{title}](#work-{code}) | {desc} | ' + ' | '.join(str(counts[t]) for t in THEMES)+' |')
            content.append(f'<section class="work" data-work="{code}" id="work-{code}"><h2>{title}</h2>'
                           f'<small>{group(code)} · {desc}</small>')
            chapters.append(f'<a id="work-{code}"></a>\n\n## {title}\n\n{group(code)} · {desc}\n')
            for row in rows:
                entry, block = passage(row)
                chapters.append(entry)
                content.append(block)
            content.append('</section>')
        works += '</optgroup>'
    doc = '\n\n'.join(md[:8])+'\n'+'\n'.join(md[8:])+'\n\n'+'\n'.join(chapters)
    (ROOT/'passages.md').write_text(doc, encoding='utf-8')
    controls = f"""<div class="survey-box">
<label>Theme<select id="topic-select"><option value="">All themes</option>{options}</select></label>
<label>Text<select id="work-select"><option value="">All 22 texts</option>{works}</select></label>
<label>Find a passage<input type="search" id="passage-query" placeholder="Arjuni, कल्पे, 12.335…"></label>
<button id="clear-passages" type="button">Clear</button>
<output id="matches" aria-live="polite"></output></div>"""
    return intro, (controls+'<details class="method"><summary>Coverage, editions and limits</summary>'+
                   render(method)+'</details>'+''.join(content))

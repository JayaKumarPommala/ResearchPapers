"""Build the standalone research atlas from the study, CSS and JavaScript."""
from pathlib import Path
from html import escape
import re
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
SLUG = "multiverse-genders-multicreation"
LIVE = f"https://jayakumarpommala.github.io/ResearchPapers/{SLUG}/"
SOURCE = f"https://github.com/JayaKumarPommala/ResearchPapers/tree/{SLUG}/research/{SLUG}"
read = lambda name: (ROOT / name).read_text(encoding="utf-8")
render = MarkdownIt("commonmark").enable("table").render
study = read("study.md")
_, intro, first, second, war, other, bibliography = re.split(r"(?m)^## [^\n]+\n", study)
_, devi, epic, puranas = re.split(r"(?m)^### [^\n]+\n", other)
notes = second.split("### ")[1].strip().split("\n\n")[1:]
urls = dict(re.findall(r"\[([^\]]+)\]\(<([^>]+)>\)", study))
def link(label, key):
    href = next(url for name, url in urls.items() if name.startswith(key))
    return f'<a href="{escape(href)}">{label} ↗︎</a>'

yv2 = link("Yoga Vāsiṣṭha 2.3", "Mumukṣu")
yv6 = link("Yoga Vāsiṣṭha 6.1.22", "Nirvāṇa")
mu2 = link("Mokṣopāya 2.3", "2.3")
mu6 = link("Mokṣopāya 6.23", "6.23")
ly = link("Laghu-Yogavāsiṣṭha 6.1", "Laghu-")
def refs(*sources):
    return '<div class="refs">' + "".join(sources) + "</div>"

def ornament():
    """Original line drawing of a lotus surrounded by concentric skies."""
    out=['<svg class="ornament" aria-hidden="true" viewBox="-160 -160 320 320" fill="none" stroke="currentColor">']
    for r, width, dashes in [(148,.7,'2 6'),(138,.6,''),(132,1,''),(112,.55,''),(88,.7,'1 4'),(79,.85,''),(28,.7,''),(22,1,'')]:
        out.append(f'<circle r="{r}" stroke-width="{width}" stroke-dasharray="{dashes}"/>')
    for i in range(24):
        out.append(f'<path transform="rotate({15*i})" stroke-width=".72" d="M-14 -111Q-5 -116 0 -130Q5 -116 14 -111M0 -122v12"/>')
    for i in range(12):
        out.append(f'<g transform="rotate({30*i})"><path d="M0 -28Q-37 -54 0 -103Q37 -54 0 -28ZM0 -31Q-24 -56 0 -92Q24 -56 0 -31Z" stroke-width="1.15"/><path d="M0 -33V-87" stroke-width=".6"/><circle cy="-101" r="2.5" fill="currentColor"/></g>')
    for i in range(8):
        out.append(f'<g transform="rotate({45*i})"><path d="M0 -129L3 -139L12 -141L3 -143L0 -154L-3 -143L-12 -141L-3 -139Z" fill="currentColor"/><path d="M-2 -8L0 -20L2 -8" fill="currentColor"/></g>')
    return "".join(out)+'<circle r="7" fill="currentColor"/></svg>'

def verse(label, sanskrit, meaning, *sources):
    return f'<article class="verse"><div class="eyebrow">{label}</div><blockquote lang="sa">{sanskrit}</blockquote><p>{meaning}</p>{refs(*sources)}</article>'

def wrap_table(markup, kind, categories=None):
    header = re.findall(r"<th>(.*?)</th>", markup)
    assert len(header)==3
    labels = iter(header * markup.count("<tr"))
    markup = re.sub("<td>",lambda m:f'<td data-label="{next(labels)}">',markup)
    if categories:
        group = iter(categories)
        head,body = markup.split("<tbody>")
        markup=head+'<tbody>'+re.sub("<tr>",lambda m:f'<tr data-kind="{next(group)}">',body)
    return markup.replace('<table>',f'<div class="table {kind}"><table>').replace('</table>','</table></div>')

def filters(hint, dropdown=False):
    types = sorted(set(r[1] for r in counts)) if dropdown else []
    selector = '<select aria-label="Select a category"><option value="">All categories</option>'+''.join(f'<option>{c}</option>' for c in types)+'</select>' if dropdown else ''
    return f'<div class="filters"><input type="search" placeholder="{hint}" aria-label="Search this table">{selector}<button>Reset</button><output aria-live="polite"></output></div>'

def chapter(data, sources):
    description, table = data.strip().split("\n\n",2)[1:]
    table, _, comments = table.partition("\n### ")
    stem = "2-3" if sources[0] == yv2 else "6-1-22"
    def identify(m):
        loc=m.group(1)
        return f'<tr id="yv-{stem}-{loc.split("–")[0].split(",")[0]}">\n<td>{loc}</td>'
    content = re.sub(r"<tr>\n<td>([^<]*)</td>",identify,render(table))
    tail = render("## "+comments) if comments else '<a href="#editions">Read the shorter version and commentary →</a>'
    return (refs(*sources) + render(description) + filters("Search verses or names") +
            wrap_table(content,"chapters") + tail)

counts = [
    ("32nd", "People", "Vyāsa as remembered by Vasiṣṭha", "2.3.21"),
    ("10th", "People", "Appearance attributed to this Vyāsa", "2.3.26"),
    ("8", "People", "Further appearances foreseen for Vyāsa", "2.3.29"),
    ("8", "People", "Births of Vasiṣṭha recalled by Bhuśuṇḍa", "6.1.22.8"),
    ("3", "Worlds", "Creations resembling the present one", "6.1.22.10"),
    ("10", "Worlds", "Creations with matching characteristics", "6.1.22.11"),
    ("5", "Events", "Recoveries of Earth by Kūrma in this reading", "6.1.22.12"),
    ("12th", "Events", "Churning of the ocean of nectar", "6.1.22.13"),
    ("3", "Events", "Times Hiraṇyākṣa took Earth down", "6.1.22.14"),
    ("6th", "Events", "Destruction of the Kṣatriyas by Reṇukā’s son", "6.1.22.15"),
    ("100", "Worlds", "Kali ages remembered", "6.1.22.16"),
    ("100", "People", "Buddha states of Hari", "6.1.22.16"),
    ("30", "Events", "Disturbances of Tripura", "6.1.22.17"),
    ("2", "Events", "Destructions of Dakṣa’s sacrifice", "6.1.22.17"),
    ("10", "Events", "Blows against Śakra in YV, Śukra in MU", "6.1.22.17"),
    ("8", "Events", "Battles of Hari and Śarva concerning Bāṇa", "6.1.22.18"),
    ("12th", "Texts", "Composition of the Rāmāyaṇa of knowledge", "6.1.22.22–25"),
    ("7th", "Texts", "Composition of the Bhārata after its loss", "6.1.22.26–27"),
    ("11th", "People", "Predicted birth of Viṣṇu as Rāma", "6.1.22.30"),
    ("3", "Events", "Slayings of Hiraṇyakaśipu by Narasiṃha", "6.1.22.31"),
    ("16th", "People", "Predicted birth in Vasudeva’s house", "6.1.22.32"),
    ("Hundreds", "People", "Instances of men attaining womanhood", "6.1.22.49"),
    ("10", "Worlds", "Creations with airy beings and no earthly form", "6.1.22.52"),
]
def register():
    rows=["| Count | What the speaker counts | YV passage |","|---|---|---|"]
    for n,category,subject,loc in counts:
        ch, num = loc.rsplit(".", 1)
        start = int(num.split("–")[0])
        chapter_md = first if ch == "2.3" else second
        starts = re.findall(r"(?m)^\| (\d+[ab]?)", chapter_md)
        key = next(v for v in reversed(starts) if int(v.rstrip("ab")) <= start)
        if start == 49: key = "48b"  # the line on womanhood ends this row
        target = "yv-"+ch.replace(".","-")+"-"+key
        rows.append(f"| {n} | {subject} | [{loc}](#{target}) |")
    return filters("Search Vyāsa, Earth, 6.1.22…",True) + wrap_table(render("\n".join(rows)), "counts", [r[1] for r in counts])

sections=[]
def page(group, slug, label, keywords, eyebrow, title, summary, body):
    heading = f'<div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p class="lead">{summary}</p>' if title else ''
    sections.append((group,slug,label,keywords,heading+body))

start = "Start here"
themes = "Worlds and identities"
textual = "Text comparison"
overview = f"""
<div class="hero">
 {ornament()}
 <div class="intro">
 <div class="eyebrow">Yoga Vāsiṣṭha · Sanskrit texts</div>
 <h1>Worlds within worlds</h1>
 <p>What changes when a world returns? Rāma asks how many worlds exist now. Bhuśuṇḍa remembers familiar people in different bodies and epic stories told again.</p>
 <p class="meta">89 verses &nbsp; · &nbsp; Two chapters &nbsp; · &nbsp; Three Sanskrit texts</p>
 </div>
</div>
<div class="callout"><div><div class="eyebrow">Gender and creation</div>
<p>Three gods encounter their counterparts. Then the Goddess gives all three female forms and shows them a world containing themselves.</p></div><a href="#devi">Read the Devī Bhāgavata →</a></div>
<div class="cards">
<a class="card" href="#chapter-2-3"><span class="metric">36</span><small>Verses on worlds and Vyāsa</small></a>
<a class="card" href="#chapter-6-1-22"><span class="metric">53</span><small>Verses in Bhuśuṇḍa’s account</small></a>
<a class="card" href="#war"><span class="metric">7th</span><small>Composition of the Bhārata</small></a>
<a class="card" href="#editions"><span class="metric">12th</span><small>Rāmāyaṇa of knowledge</small></a>
</div>
<div class="grid">
<article class="panel"><h2>How many worlds exist now?</h2><p>Rāma distinguishes worlds that exist together from creations that follow one another. Vasiṣṭha answers with the image of layers in a plantain stem.</p><a href="#worlds">Explore the worlds →</a></article>
<article class="panel"><h2>Who changes form?</h2><p>Compare Bhuśuṇḍa’s memory of men attaining womanhood with Śikhaṇḍin’s exchange and Arjuna’s life in Virāṭa’s court.</p><a href="#gender">Compare the accounts →</a></article>
</div>
<div class="panel"><h2>Did the war recur seven times?</h2>
<p>The Sanskrit counts the composition of the Bhārata. A separate passage about Arjuna counts the armies. Read the two side by side.</p><a href="#war">Examine the war passages →</a></div>
"""
page(start,'overview','Overview','introduction multiverse','', '', '', overview)
page(start,'counts','What recurs?','counts numbers episodes kalpas incarnation creation Vyāsa Bāṇa Rāma Kṛṣṇa',
     'Evidence register','What does each number count?',
     'The same number can refer to a person, a creation, a text or a battle. Select a category or follow a verse reference to its chapter guide.',
     register()+'<p class="note">Each count follows the Yoga Vāsiṣṭha reading. The groups can overlap, and the two speakers describe different spans of time.</p>')
plurality = verse('YV 2.3.5 · MU 2.3.5','वर्तमानाश्च याः सन्ति त्रैलोक्यगणकोटयः ।',
    'Vasiṣṭha speaks of countless groups of three-world systems that exist in the present.',yv2,mu2)
change = verse('YV 6.1.22.49a · MU 6.23.48b','स्त्रीत्वं च शतशो यातान्पुंसश्चैव स्मराम्यहम् ।',
    '“I remember men attaining womanhood hundreds of times.” The speaker is Bhuśuṇḍa.',yv6,mu6)
telling = verse('YV 6.1.22.27 · MU 6.23.27','एतत्तु सप्तमं वारं क्रियते विस्मृतिं गतम् ।',
    '“This, having been forgotten, is being composed for the seventh time.” The preceding verse identifies the work as the Bhārata.',yv6,mu6)
army = verse('YV 6.1.52.31 · MU 6.56.33','अष्टादशात्राक्षौहिण्यो घटिष्यन्त्यत्र भीषणाः ।',
    'Eighteen formidable army divisions will assemble here.',link('Yoga Vāsiṣṭha 6.1.52', 'YV 6.1.52'),link('Mokṣopāya 6.56','GRETIL'))
page(start,'sanskrit','Sanskrit passages','Devanagari stritva स्त्रीत्वं वर्तमानाश्च पुंसः 2.3.5 6.1.22.49 Arjuna',
     'Passage reader','Four Sanskrit passages','Each excerpt is a half-verse from the Yoga Vāsiṣṭha. The links open the source text and the corresponding chapter in the Mokṣopāya. The English readings are interpretive.',
     plurality+change+telling+army)
page(themes,'worlds','Multiple worlds','multiverse kalpa brahmanda consciousness nested creation Yaśodā Krishna Markandeya Kākabhuśuṇḍi',
     'Creation and consciousness','How many worlds exist now?',
     'Rāma accepts that creations have come and gone. His question in verse 7 is more specific. How can there be many worlds at this very moment?',
     plurality+"""<h2>Worlds inside people</h2>
<p>Vasiṣṭha describes a being who dies and experiences a new world inwardly, in the very place where death occurred. Within that world are other people who experience further worlds of their own. The image is of a plantain stem, one layer enclosing another.</p>
<p>The passage explains plurality through experience and consciousness. A modern reader might call this a multiverse, though the text offers no physical model for one.</p>"""+
     render(notes[2])+'<h2>Seeing oneself inside a world</h2>'+render(epic.split("\n- [Virāṭa")[0])+render(puranas))
page(themes,'gender','Gender and embodiment','transgender gender fluidity transition Śikhaṇḍin Shikhandi Arjuna Brihannala Bṛhannaḍā Sthūṇa स्त्रीत्वं',
     'Body and identity','What does it mean to change form?',
     'Bhuśuṇḍa remembers a son becoming a father, a friend becoming an enemy and men attaining womanhood. The verse leaves the circumstances of these changes open.',
     change+'<p class="note">The Sanskrit describes repeated instances. It leaves open how many people were involved, whether a change occurred in one life or across lives, and how each person understood it.</p><h2>Two accounts from the Mahābhārata</h2>'+
     render('- [Virāṭa'+epic.split('\n- [Virāṭa')[1])+
     '<p>The distinction matters when relating these accounts to transgender experience today. The exchange changes two bodies. The court scene records how Arjuna describes a social role.</p>'+refs('<a href="#editions">Compare the shorter text →</a>','<a href="#devi">The three gods and the Goddess →</a>'))
page(themes,'devi','The mirror of Devī','multiverse genders gender transformation Brahmā Viṣṇu Śiva Devī Bhāgavata Narada goddess',
     'Devī Bhāgavata · Book 3','The three gods see themselves',
     'In the story Brahmā tells Nārada, a question about other worlds becomes a question about who the observer is.',
     '<div class="panel">'+render(devi)+'</div><h2>Three moments in the narrative</h2>'+
     ''.join(f'<article class="verse"><div class="eyebrow">{loc}</div><h3>{title}</h3><p>{desc}</p>{link("Read the Sanskrit",loc)}</article>' for loc,title,desc in [
        ('3.3.15–29','Another Brahmā','Brahmā, Śiva and Viṣṇu are still travelling together when they see a second four-faced creator. At Kailāsa and Vaikuṇṭha they see counterparts of Śiva and Viṣṇu too.'),
        ('3.4.6–9','A world in a reflection','After the Goddess changes their forms, the gods see themselves inside a cosmos reflected in her toenail. Like Yaśodā seeing herself in Kṛṣṇa’s mouth, each observer is also part of the scene.'),
        ('3.6.4–7','When creation dissolves','The Goddess places distinctions of gender within creation. The passage shifts from an account of changing forms to the conditions under which such distinctions arise.')]))
page(themes,'war','The Kurukṣetra war','Mahabharata Arjuna Bhārata Vyāsa army days 18 divisions battles 11 7',
     'Mahābhārata · Arjuna','Did the war recur seven times?',
     'The passage counts seven compositions of the Bhārata. It leaves the number of Kurukṣetra wars open.',
     telling+render(war.split('| Question')[0])+army+wrap_table(render('| Question'+war.split('| Question')[1]),'war'))
page(textual,'chapter-2-3','2.3 · Rāma and Vyāsa','Vasiṣṭha worlds 36 verses Śuka liberation brahma chapter Sanskrit',
     'Verse guide · 36 verses','Vasiṣṭha answers Rāma',
     'Compare Yoga Vāsiṣṭha (YV) 2.3 with Mokṣopāya (MU) 2.3. The numbers diverge after verse 10.',
     chapter(first,[yv2,mu2]))
page(textual,'chapter-6-1-22','6.1.22 · Bhuśuṇḍa','creations meru astronomy 53 verses Bhusunda 6.23 manvantara Sanskrit',
     'Verse guide · 53 verses','Bhuśuṇḍa remembers other creations',
     'Yoga Vāsiṣṭha (YV) 6.1.22 corresponds to Mokṣopāya (MU) 6.23. LY identifies the shorter Laghu-Yogavāsiṣṭha.',
     chapter(second.split('### ')[0],[yv6,mu6,ly]))
page(textual,'editions','Readings and commentary','Ramayana Valmiki Laghu Mokṣopāya editions variants 12th 6.1.164',
     'Text and commentary','The shorter account',
     'The Laghu-Yogavāsiṣṭha preserves some of the numerical claims and leaves others out. Its commentary also explains which Rāmāyaṇa the speaker has in mind.',
     refs(ly,yv6,mu6)+''.join('<article class="verse">'+render(n)+'</article>' for n in notes)+
     '<h2>Why the numbering shifts</h2><p>Both long versions discuss the same episodes. Where one version condenses a description or adds an image, later verses can differ in number. For instance, the line on womanhood begins verse 49 in one text and ends verse 48 in the other.</p>')
page(textual,'sources','Sources and method','bibliography GRETIL Sanskrit evidence original texts editions methodology download markdown',
     'Research notes','Sources and method',
     'The guide compares 89 verses in two chapters by grouping related lines together. It uses digital editions and transcriptions. This comparison cannot establish a date for any event.',
     '<div class="panel">'+render(bibliography)+'</div><h2>Other passages cited</h2><ul>'+
     ''.join(f'<li><a href="{escape(href)}">{escape(name)}</a></li>' for name,href in urls.items() if href not in bibliography)+
     f'</ul><div class="refs"><a href="{SOURCE.replace("/tree/","/blob/")}/study.md">Read the full Markdown study ↗︎</a><a href="{SOURCE}">Browse the source files ↗︎</a></div>')

nav=[]
pages=[]
active=None
def navlink(i,prev=False):
    slug,label=sections[i][1:3]
    return f'<a href="#{slug}">{"← " if prev else ""}{label}{"" if prev else " →"}</a>'
for i,(group,slug,label,keywords,content) in enumerate(sections):
    if group!=active:
        if active: nav.append('</div></div>')
        nav.append(f'<div class="group"><button aria-expanded="true" aria-controls="group-{i}">{group}</button><div class="links" id="group-{i}">')
        active=group
    nav.append(f'<a href="#{slug}" data-keywords="{keywords}">{label}</a>')
    prev=navlink(i-1,True) if i else '<span></span>'
    following=navlink((i+1)%len(sections))
    pages.append(f'<section class="page" id="{slug}">{content}<div class="pager">{prev}{following}</div></section>')
nav.append('</div></div>')
doc=read("atlas.html.in")
for key,value in (("STYLE",read("atlas.css")),("SCRIPT",read("atlas.js")),("LIVE",LIVE),
                  ("PAGES","\n".join(pages)),("NAV","\n".join(nav)),("SOURCE",SOURCE)):
    doc=doc.replace("@@"+key+"@@",value)
assert "@@" not in doc
assert doc.count('<section class="page"')==len(sections)
(ROOT/'index.html').write_text(doc,encoding="utf-8")

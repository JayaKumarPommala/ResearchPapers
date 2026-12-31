"""Build the standalone research atlas from the study, CSS and JavaScript."""
from pathlib import Path
from html import escape
import re
from markdown_it import MarkdownIt
from corpus import publish
from full_text import edition

ROOT = Path(__file__).resolve().parent
SLUG = "multiverse-genders-multicreation"
LIVE = f"https://jayakumarpommala.github.io/ResearchPapers/{SLUG}/"
SOURCE = f"https://github.com/JayaKumarPommala/ResearchPapers/tree/{SLUG}/research/{SLUG}"
read = lambda name: (ROOT / name).read_text(encoding="utf-8")
render = MarkdownIt("commonmark").enable("table").render
main_study = read("study.md")
study = read("verse-guide.md")
_, intro, first, second, war, other, bibliography = re.split(r"(?m)^## [^\n]+\n", study)
_, devi, epic, puranas = re.split(r"(?m)^### [^\n]+\n", other)
notes = second.split("### ")[1].strip().split("\n\n")[1:]
urls = dict(re.findall(r"\[([^\]]+)\]\(<([^>]+)>\)", study))
urls = {**dict(re.findall(r"\[([^\]]+)\]\(<([^>]+)>\)", main_study)),
        **{k:v for k,v in urls.items() if 'sriramwallpapers' not in v}}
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

overview = """
<div class="hero">
 <div class="intro">
  <div class="eyebrow">Hindu texts and traditions</div>
  <h1>Multiverse, gender<br>&amp; multiple creations</h1>
  <p>What changes from one world to the next? Explore the lives, bodies and stories that reappear across the epics, Purāṇas and Vedic texts.</p>
 </div>
 """ + ornament() + """
</div>
<div class="paths">
 <a href="#worlds">
  <span class="symbol"><svg viewBox="0 0 84 54" aria-hidden="true"><circle cx="26" cy="29" r="19"/><circle cx="26" cy="29" r="14"/><circle cx="55" cy="20" r="16"/><circle cx="59" cy="38" r="11"/><ellipse cx="40" cy="28" rx="39" ry="11" transform="rotate(-21 40 28)"/><circle cx="26" cy="29" r="3" fill="currentColor"/><circle cx="55" cy="20" r="3" fill="currentColor"/></svg></span>
  <h2>Multiverse</h2>
  <p>Yaśodā sees herself inside her child’s mouth. Brahmā encounters another creator.</p>
  <span class="go">Explore many worlds →</span>
 </a>
 <a href="#gender">
  <span class="symbol"><svg viewBox="0 0 84 54" aria-hidden="true"><path id="face" d="M13 48 Q26 40 17 28 C5 4 37 -5 38 16 L37 19 L41 26 L36 27 L36 32 Q35 36 28 35 Q27 44 35 48 M28 19 Q32 16 35 19 M35 8 Q29 17 15 19 M12 50 H36"/><use href="#face" transform="translate(84 0) scale(-1 1)"/><path d="M42 37 L45 42 L42 47 L39 42 Z"/></svg></span>
  <h2>Gender</h2>
  <p>Bhaṅgāśvana makes a choice. Ilā lives in alternating forms. Arjuna takes a new role.</p>
  <span class="go">Read their stories →</span>
 </a>
 <a href="#creations">
  <span class="symbol"><svg viewBox="0 0 84 54" aria-hidden="true"><path d="M14 26 A28 23 0 0 1 69 20 L61 16 M69 20 L71 11 M70 28 A28 23 0 0 1 15 34 L23 38 M15 34 L13 43 M27 32 H57 M31 36 H53 M37 40 H47 M32 29 A10 10 0 0 1 52 29 Z M42 16 V10 M33 19 L29 14 M51 19 L55 14 M29 25 L23 24 M55 25 L61 24"/></svg></span>
  <h2>Multiple creations</h2>
  <p>When the cosmos returns after dissolution, do the Sun, Moon and living beings return as before?</p>
  <span class="go">Follow the cycles →</span>
 </a>
</div>
<div class="survey-link"><div><strong>18 Purāṇas and two Sanskrit epics</strong><small>4,338 numbered units in the main readings · 2,232 in the concordance</small></div><a href="#fulltext">Read full Sanskrit →</a><a href="#audit">32 additions and corrections →</a></div>
<div class="callout"><div><div class="eyebrow">Where the three themes meet</div>
<p>The Goddess gives Brahmā, Viṣṇu and Śiva female forms. In the mirror of her toenail they recognize an entire world, including themselves.</p></div><a href="#devi">The mirror of Devī →</a></div>
<div class="grid">
<article class="panel"><h2>How long is a visit to Brahmā?</h2><p>While Kakudmī waits for a musical performance to end, twenty-seven cycles of four ages pass back home.</p><a href="#journeys">Compare time across realms →</a></article>
<article class="panel"><h2>From Irāvān to Aravān</h2><p>Arjuna’s son appears as a warrior in the Sanskrit epic. At Koovagam, transgender women remember him in a wedding and a day of mourning.</p><a href="#aravan">Explore the Tamil tradition →</a></article>
</div>
"""
page('Start here','overview','Overview','home study', '', '', '', overview)

def document_link(name, label):
    base=SOURCE.replace("/tree/","/blob/")
    return f'<a href="{base}/{name}">{label} ↗︎</a>'

full_lead, full_body = edition(document_link)
page('Start here','fulltext','Full Sanskrit','Devanagari verse reader मूलपाठ full Sanskrit',
     'Source readings','Full Sanskrit with context',full_lead,full_body)
survey_intro, survey_html = publish(render)
survey_html = '<div class="refs"><a href="#fulltext">Browse all full Sanskrit readings →</a><a href="#audit">See the 32 additions →</a></div>'+survey_html
page('Start here','corpus','Sanskrit register','18 Puranas corpus register Arjuni Triśaṅku Somaśarman evidence 60','Primary texts',
     'Sanskrit passages by text',survey_intro,survey_html)
audit = render(read('audit.md').split('\n\n', 1)[1])
audit = re.sub(r'href="sanskrit/\w+[.]md#read-', 'href="#read-', audit)
audit = audit.replace('href="commentaries.md"', 'href="#commentaries"')
audit = re.sub(r'href="([\w-]+\.(?:csv|tsv|md))"', r'href="'+SOURCE.replace('/tree/','/blob/')+r'/\1"', audit)
page('Start here','audit','Audit and additions','audit source coverage corrections Sāmavatī Sumedhas','Edition review',
     'What changed in the Sanskrit reader?',
     'The audit identified 32 passages to add or extend. Follow each reference to the Sanskrit, including the surrounding lines.',
     '<div class="refs">'+document_link('audit.md','Audit in Markdown')+'<a href="#fulltext">Search the reader →</a></div>'+audit)
page('Start here','commentaries','Commentaries','gloss Sayana Sankara Shankara Bhasya', 'Interpretation',
     'Commentaries',read('commentaries.md').split('\n\n')[1],
     render(read('commentaries.md').split('\n\n',2)[2]).replace('<blockquote>', '<blockquote lang="sa">')+
     '<div class="refs"><a href="#corpus">Return to the primary passages →</a></div>')

# The main study contains the topic pages. Keep the older verse guide addressable
# separately, including its exact verse-range anchors.
topics={}
for chapter_md in re.split(r'(?m)^## ',main_study)[1:]:
    name, summary, detail=chapter_md.strip().split('\n\n',2)
    topics[name]=(summary,detail)

def topic(group,slug,label,name,keywords,extra=''):
    summary,detail=topics.pop(name)
    body=render(detail).replace('<h3>','<h2>').replace('</h3>','</h2>')
    body=body.replace('href="verse-guide.md"','href="#chapter-2-3"').replace('href="audit.md"','href="#audit"')
    body=body.replace('href="sanskrit/README.md"','href="#fulltext"').replace('href="edition-notes.md"', 'href="'+SOURCE.replace("/tree/","/blob/")+'/edition-notes.md"')
    body=body.replace('href="'+LIVE+'#','href="#').replace('href="passages.md#','href="#')
    body=body.replace('href="passages.md"', 'href="#corpus"').replace('href="commentaries.md"', 'href="#commentaries"')
    body=re.sub(r'href="sanskrit/\w+[.]md#read-','href="#read-',body)
    if slug in ('gender', 'worlds', 'creations'):
        body+='<div class="refs"><a href="#corpus">Search the Sanskrit register →</a><a href="#commentaries">Read commentary notes →</a></div>'
    page(group,slug,label,keywords,group,name,summary,body+extra)

topic('Multiverse','worlds','Many universes','Many universes',
      'multiverse multiple universes brahmanda brahmaṇḍa brahma visnu vishnu narada dwaraka lokas eggs Mahāviṣṇu')
topic('Multiverse','nested','Worlds within worlds','Worlds within worlds',
      'multiverse Yashoda Yaśodā Krishna Kṛṣṇa Markandeya Kākabhuśuṇḍi Garuda Rāma Ramcharitmanas Ayodhya Vraja')
topic('Multiverse','journeys','Time across realms','Time and journeys between realms',
      'Kakudmi Revatī time relativity Lokāloka Krishna Arjuna Brahmā Mahavishnu Sudarshana')
topic('Gender','gender','Embodiment and choice','Gender, embodiment and choice',
      'gender transgender Shikhandi Shikhandin Śikhaṇḍin Sthūṇa Bhangasvana Bhangashwana Ila Sudyumna Nārada Arjuna Yuvanashva Brihannala pregnancy')
topic('Gender','divine','Divine forms','Divine forms and the self',
      'gender Mohini Ardhanarishvara Śiva Shiva Vishnu Visnu Upanishad')
topic('Gender','aravan','Aravān at Koovagam','Aravān and the Koovagam festival',
      'gender transgender tamil wedding Iravan Aravan Koovagam community festival Arjuna')
topic('Multiple creations','creations','Creation and renewal','Multiple creations',
      'multi creation multicreation sarga visarga dissolution pralaya kalpa Bhagavad Gita Rigveda Ṛgveda Brahmā yuga solar',
      '<div class="note">For the distinction between realms within one creation and many separate cosmic eggs, see <a href="#worlds">Many universes</a>.</div>')
topic('Multiple creations','recurrence','What returns?','What returns with a new creation?',
      'recurring stories Ramayana Mahabharata Vyāsa Kākabhuśuṇḍi Vālmīki epic cycle',
      '<div class="refs"><a href="#counts">Compare all 23 counts in the verse guide →</a></div>')

plurality = verse('YV 2.3.5 · MU 2.3.5','वर्तमानाश्च याः सन्ति त्रैलोक्यगणकोटयः ।',
    'Vasiṣṭha speaks of countless groups of three-world systems that exist in the present.',yv2,mu2)
change = verse('YV 6.1.22.49a · MU 6.23.48b','स्त्रीत्वं च शतशो यातान्पुंसश्चैव स्मराम्यहम् ।',
    '“I remember men attaining womanhood hundreds of times.” The speaker is Bhuśuṇḍa.',yv6,mu6)
telling = verse('YV 6.1.22.27 · MU 6.23.27','एतत्तु सप्तमं वारं क्रियते विस्मृतिं गतम् ।',
    '“This, having been forgotten, is being composed for the seventh time.” The preceding verse identifies the work as the Bhārata.',yv6,mu6)
army = verse('YV 6.1.52.31 · MU 6.56.33','अष्टादशात्राक्षौहिण्यो घटिष्यन्त्यत्र भीषणाः ।',
    'Eighteen formidable army divisions will assemble here.',link('Yoga Vāsiṣṭha 6.1.52', 'YV 6.1.52'),link('Mokṣopāya 6.56','GRETIL'))
page('Multiple creations','war','The Kurukṣetra war','Mahabharata Arjuna Bhārata Vyāsa army days 18 divisions battles 11 7',
     'Epic narratives','Did the war recur seven times?',
     'The Mahābhārata counts armies and days. A later account describes the seventh composition of the Bhārata. These passages leave the number of Kurukṣetra wars open.',
     '<div class="grid"><article class="panel"><h2>Seven and eleven</h2><p>Seven divisions join the Pāṇḍavas and eleven join Duryodhana.</p>'+link('Mahābhārata 5.19.13, 27','Mahābhārata 5.19')+'</article><article class="panel"><h2>Eighteen days</h2><p>A single verse gives the number of divisions and the duration of the battle.</p>'+link('Mahābhārata 15.16.3','Mahābhārata 15')+'</article></div>'+
     '<div class="refs"><a href="#read-mb-war">Read the full Sanskrit on the armies and days →</a></div><h2>Comparing the retelling</h2><p>In the Yoga Vāsiṣṭha (YV) and the corresponding Mokṣopāya (MU) passage, Bhuśuṇḍa remembers a lost composition.</p>'+
     telling+render(war.split('| Question')[0])+army+wrap_table(render('| Question'+war.split('| Question')[1]),'war'))

reading='Across traditions'
topic(reading,'devi','The mirror of Devī','The mirror of Devī',
      'gender multiverse creation Devi Bhagavata trimurti Brahmā Śiva śakti Vishnu transformation')
reader=[
    ('Devī Bhāgavata 9.3.17','प्रत्येकं प्रतिब्रह्माण्डं ब्रह्मविष्णुशिवादयः ॥',
     'In each cosmic egg there are Brahmā, Viṣṇu, Śiva and the other deities.','Devī Bhāgavata 9.3'),
    ('Bhāgavata Purāṇa 3.11.41 · 3.11.40 in the full reader','लक्ष्यतेऽन्तर्गताश्चान्ये कोटिशो ह्यण्डराशय: ॥',
     'Within it one can discern further clusters of cosmic eggs in their millions.','Bhāgavata Purāṇa 3.11'),
    ('Mahābhārata 13.12.45','स्त्रीत्वमेव वृणे शक्र प्रसन्ने त्वयि वासव ॥',
     'Bhaṅgāśvana answers Indra, “Since you are pleased with me, I choose womanhood.”','Mahābhārata 13.12'),
    ('Śvetāśvatara Upaniṣad 4.3','त्वं स्त्री पुमानसि त्वं कुमार उत वा कुमारी ।',
     'The divine is addressed as woman and man, boy and girl.','Śvetāśvatara Upaniṣad 4.3'),
    ('Śiva Purāṇa · Śatarudra Saṃhitā 3.8','अर्द्धनारीनरो भूत्वा ततो ब्रह्मान्तिकं हरः ।',
     'Śiva comes before Brahmā in a form that is half woman and half man.','Śiva Purāṇa,'),
    ('Ṛgveda 10.190.3','सूर्याचन्द्रमसौ धाता यथापूर्वमकल्पयत् ।',
     'The arranger set out the Sun and Moon as before.','Ṛgveda 10.190.3'),
    ('Bhagavad Gītā 9.7','कल्पक्षये पुनस्तानि कल्पादौ विसृजाम्यहम् ॥',
     'Read with the first half of the verse, beings return to Kṛṣṇa’s nature at a kalpa’s end and he brings them forth again at its beginning.','Bhagavad Gītā 9.7'),
    ('Bhāgavata Purāṇa 12.4.2','चतुर्युगसहस्रं तु ब्रह्मणो दिनमुच्यते ।',
     'A thousand cycles of four ages are called a day of Brahmā.','Bhāgavata Purāṇa 12.4.'),
]
def excerpts(items):
    return ''.join(verse(label,sa,summary,link('Source text',key)) for label,sa,summary,key in items)

page(reading,'sanskrit','Sanskrit passages','original Devanagari Sanskrit स्त्रीत्वं सर्ग कल्प Ṛgveda Upaniṣad Mahabharata BG',
     'Passage reader','Sanskrit passages by theme',
     'Read the excerpts in Devanāgarī alongside short English readings. Each link opens the verse or its surrounding chapter.',
     '<div class="refs"><a href="#fulltext">Read the complete Sanskrit passages and surrounding verses →</a></div><h2>Many universes</h2>'+excerpts(reader[:2])+
     '<h2>Gender and form</h2>'+excerpts(reader[2:5])+
     '<h2>Creation and return</h2>'+excerpts(reader[5:])+
     '<h2>Further readings from the Yoga Vāsiṣṭha</h2><p>YV identifies the Yoga Vāsiṣṭha and MU the parallel passage in the Mokṣopāya.</p>'+plurality+change+telling+army)

def source_list():
    grouped={}
    for name,href in urls.items():
        if 'योगवासिष्ठ' in href or 'moksop' in href or 'doc841763' in href or 'doc855728' in href:
            continue
        if 'mahabharatam' in href or 'महाभारतम्' in href or '/bg/' in href:
            category='Mahābhārata and Bhagavad Gītā'
        elif 'ऋग्वेद' in href or 'उपनिष' in href:
            category='Vedic hymns and Upaniṣads'
        elif '/sb/' in href:
            category='Bhāgavata Purāṇa'
        elif 'पुराणम्' in href:
            category='Devī Bhāgavata and Śiva Purāṇa'
        else:
            category='Devotional works and living traditions'
        grouped.setdefault(category,{})
        if href in grouped[category]:continue
        if name == '6.19.1': name = 'Mahābhārata 6.19.1'
        grouped[category][href]=name
    groups=[]
    for category,items in grouped.items():
        anchors=''.join(f'<li><a href="{escape(href)}">{escape(label)}</a></li>' for href,label in items.items())
        groups.append(f'<section class="panel"><h3>{category}</h3><ul>{anchors}</ul></section>')
    return '<div class="grid">' + ''.join(groups)+'</div>'



topic(reading,'sources','Sources and method','Sources and method',
      'bibliography evidence text links methods download markdown',
      '<div class="refs">'+document_link('sanskrit/README.md','Full Sanskrit by text')+document_link('study.md','Main study')+document_link('passages.md','Sanskrit register')+document_link('commentaries.md','Commentaries')+document_link('verse-guide.md','Supplementary verse guide')+
      f'<a href="{SOURCE}">Source branch ↗︎</a></div><h2>Browse the sources</h2>'+source_list()+
      '<h2>Verse guide editions</h2>'+render(bibliography))
assert not topics

textual = 'Appendix · Verse guides'
page(textual,'counts','What recurs?','Yoga Vasistha counts numbers episodes kalpas incarnation creation Vyāsa Bāṇa Rāma Kṛṣṇa',
     'Yoga Vāsiṣṭha · Numerical register','What does each number count?',
     'The same number can refer to a person, a creation, a text or a battle. Select a category or follow a verse reference to the corresponding passage.',
     register()+'<p class="note">The rows follow the Yoga Vāsiṣṭha reading. The groups can overlap, and the two speakers describe different spans of time.</p>')

page(textual,'chapter-2-3','2.3 · Rāma and Vyāsa','Yoga Vasiṣṭha worlds 36 verses Śuka liberation brahma chapter Sanskrit',
     'Verse guide · 36 verses','Vasiṣṭha answers Rāma',
     'Compare Yoga Vāsiṣṭha (YV) 2.3 with Mokṣopāya (MU) 2.3. The numbers diverge after verse 10.',
     chapter(first,[yv2,mu2]))
page(textual,'chapter-6-1-22','6.1.22 · Bhuśuṇḍa','Yoga Vasistha creations meru astronomy 53 verses Bhusunda 6.23 manvantara Sanskrit',
     'Verse guide · 53 verses','Bhuśuṇḍa remembers other creations',
     'Yoga Vāsiṣṭha (YV) 6.1.22 corresponds to Mokṣopāya (MU) 6.23. LY identifies the shorter Laghu-Yogavāsiṣṭha.',
     chapter(second.split('### ')[0],[yv6,mu6,ly]))
page(textual,'editions','Readings and commentary','Yoga Vasistha Ramayana Valmiki Laghu Mokṣopāya editions variants 12th 6.1.164',
     'Text and commentary','The shorter account',
     'The Laghu-Yogavāsiṣṭha preserves some of the numerical claims and leaves others out. Its commentary also explains which Rāmāyaṇa the speaker has in mind.',
     refs(ly,yv6,mu6)+''.join('<article class="verse">'+render(n).replace('href="commentaries.md"', 'href="#commentaries"')+'</article>' for n in notes)+
     '<h2>Why the numbering shifts</h2><p>Both long versions discuss the same episodes. Where one version condenses a description or adds an image, later verses can differ in number. For instance, the line on womanhood begins verse 49 in one text and ends verse 48 in the other.</p>')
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

"""Generate a portable single-document research atlas without editing the frozen entry page."""
from pathlib import Path
from presentation import format_reader
import re,json
docs=Path('docs')
s=(docs/'index.html').read_text()
modules={
'text':('texts','Textual coverage',{'coverage':'Frozen coverage','clues':'Additional clues','reader':'Full verse reader','sequence':'Comparison table'}),
'pair':('coincidence','Congo and Limpopo',{'rocks':'Mineral settings','ages':'1,974 Ma age pairs','other':'Other cratons','maps':'Regional tests','data':'Source tables'}),
'gola':('gola8','Āryabhaṭīya 4.8',{'witness':'Four commentaries','rate':'One yojana','evidence':'Global rate tests','sources':'Evidence and sources'}),
'soil':('packing','Sediment and porosity',{'reading':'Nīlakaṇṭha','stock':'Sediment inventory','rates':'17 compaction curves','data':'Sediment data'}),
'deep':('mantle','Crust and mantle',{'overview':'Volume budget','verse':'Golapāda 4.6–10','commentary':'Commentary readings','restoration':'Varāha and mountains','scale':'Fixed geometry','crust':'Crustal redistribution','phase':'Phase transitions','reaction':'Hydration and dehydration','flux':'Deep water cycle','ledger':'Comparison table','sources':'Data and sources'})}
templates={}
panels=''
def entry(group,key,title,subs=''):
    child=f'<button class="child" aria-label="Subtopics for {title}" aria-expanded="false" aria-controls="sub{key}"></button>' if subs else ''
    below=f'<div class="subs" id="sub{key}" hidden>{subs}</div>' if subs else ''
    return f'<div class="entry" data-key="{key}"><div class="navrow"><a data-group="{group}" data-section="{key}" href="#{key}">{title}</a>{child}</div>{below}</div>'
def mod(key,g):
    global panels
    folder,title,items=modules[key]
    html=(docs/folder/'index.html').read_text()
    html=html.replace('location.hash','window.atlasHash')
    html=html.replace('</style>','</style><style>html,body{height:auto!important;min-height:0!important;margin:0!important;overflow:visible!important;background:#fbf9f2!important}body{display:flow-root!important}nav,header nav,#menu,#focus,#pager,#progress{display:none!important}.layout{display:block!important}main,header,footer{max-width:100%!important;width:100%!important;margin:auto!important;padding:16px!important}header,footer{border-radius:10px}header h1{font-size:clamp(28px,4vw,45px)!important}.tools{position:static!important}section{scroll-margin-top:0!important}@media(max-width:600px){main{padding:6px!important}}</style>')
    templates[key]=format_reader(html)
    panels+=f'<section id="{key}" class="embedded" hidden><div class="k">{g}</div><div class="subbar">'+''.join(f'<a href="#{key}-{i}">{v}</a>' for i,v in items.items())+f'</div><div class="mount"></div></section>'
    return entry(g,key,title,''.join(f'<a href="#{key}-{i}">{v}</a>' for i,v in items.items()))
def group(n,g,entries):
    return f'<div class="groupbox"><button class="group" aria-expanded="false" aria-controls="group{n}">{g}</button><div class="links" hidden id="group{n}">{entries}</div></div>'
def insert(i,e):
    global s
    k=f'<div class="links" hidden id="group{i}">'
    assert k in s
    s=s.replace(k,k+e,1)
pin,origins=(docs/'origins/sections.html').read_text().split('<!--split-->')
s=s.replace("<small>VARĀHA · EARTH HISTORY</small>",'<small><a href="#overview">BIG BANG · KALPA</a></small>')
newitems=''.join(entry('Start here',k,v) for k,v in [('cosmos','Big Bang and Earth'),('kalpatime','Kalpa arithmetic'),('pralaya','Three or four pralayas'),('beforekalpa','Before this kalpa')])
import runpy
night=runpy.run_path(str(docs/'night/build.py'))['html']
nightlinks=[('phasechart','Two complete cycles'),('nighttexts','Vedic readings'),('sleep','What survives?'),('solarclock','Sūrya Siddhānta'),('verdict','Conclusions')]
newitems+=entry('Start here','night','Creation during the night?', ''.join(f'<a data-section="{key}" data-group="Start here" href="#{key}">{title}</a>' for key,title in nightlinks))
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#night">Creation during the night?</a>')
pin=pin.replace('<p><b>What preceded this kalpa?', '<p><a href="#phasechart">Why two cycles back?</a> The previous dawn was 10.613 billion years ago. The hot Big Bang predates that dawn by about 3.187 billion years.</p><p><b>What preceded this kalpa?')
origins=origins.replace('<h2>What preceded the present kalpa?</h2>', '<h2>What preceded the present kalpa?</h2><p><a href="#night">Read the creation accounts and both full cycles →</a></p>')+night
grahalinks=[('threeworlds','Bhū, Bhuvar and Svar'),('objection','Raṅganātha’s reply'),('otherclocks','Other Siddhāntas'),('survival','Purāṇic counterexamples'),('angletest','Nine mean angles'),('gresult','Evidence summary')]
newitems+=entry('Start here','graha','Do grahas dissolve?', ''.join(f'<a data-section="{key}" data-group="Start here" href="#{key}">{title}</a>' for key,title in grahalinks))
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#graha">Three worlds and grahas</a>')
origins=origins.replace('<h3 id="solarclock">','<p><a href="#graha">Does planetary motion stop? Compare the schools →</a></p><h3 id="solarclock">')
origins+=runpy.run_path(str(docs/'graha/build.py'))['html']
turnlinks=[('agegrid','Sixteen pādas'),('slowprint','Printed offsets'),('otherturns','Three Siddhāntas'),('fullnight','Night and restart')]
newitems+=entry('Start here','turns','Planetary cycles', ''.join(f'<a data-section="{key}" data-group="Start here" href="#{key}">{title}</a>' for key,title in turnlinks))
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#turns">Planetary cycles</a>')
origins+=runpy.run_path(str(docs/'turns/build.py'))['html']
splinks=[('correctedages','Corrected ages'),('sphutamethod','Four corrections'),('correctednight','Corrected night'),('restarttest','Restart tests')]
newitems+=entry('Start here','sphuta','True longitudes', ''.join(f'<a data-section="{key}" data-group="Start here" href="#{key}">{title}</a>' for key,title in splinks))
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#sphuta">True longitudes</a>')
origins=origins.replace('<a href="#turns">Return to the Mahāyuga','<a href="#sphuta">Apply the corrections →</a><a href="#turns">Return to the Mahāyuga')+runpy.run_path(str(docs/'sphuta/build.py'))['html']
latlinks=[('latages','Sixteen pādas'),('lattext','Time and node rules'),('latnight','Night latitudes'),('latpaths','Paired returns')]
newitems+=entry('Start here','latitude','Bhujāntara and latitude', ''.join(f'<a data-section="{key}" data-group="Start here" href="#{key}">{title}</a>' for key,title in latlinks))
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#latitude">Time and latitude</a>')
origins=origins.replace('<a href="#turns">Mean study','<a href="#latitude">Add bhujāntara and latitude →</a><a href="#turns">Mean study')+runpy.run_path(str(docs/'latitude/build.py'))['html']
s=s.replace('<h2>Who moves continually?</h2>','<h2>Who moves continually?</h2><p><a href="#objection">Read the objection and the reply →</a></p>')
newitems+=''.join(entry('Start here',k,v) for k,v in [('flood','Light, water and grahas'),('transitions','Kali and Manu transitions'),('floodtest','Global flood evidence')])
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#flood">Light, water and grahas</a>')
origins=origins.replace('Reading verse 31 alone', 'Viśvanātha reads the night figuratively in a sudden daytime flood. <a href="#transitions">Compare the Cākṣuṣa accounts</a>. Reading verse 31 alone')
newitems+=''.join(entry('Start here',k,v) for k,v in [('wenlock','430 Ma highstand'),('six','Six Manu junctions'),('nasasea','NASA and oxygen')])
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#wenlock">430 Ma and the six junctions</a>')
origins+=(docs/'flood/sections.html').read_text().replace('<a href="flood/windows.csv"', '<a href="#wenlock">430 Ma detail</a><a href="#six">All six tests</a><a href="flood/windows.csv"')
newitems+=''.join(entry('Start here',k,v) for k,v in [('bangiomorpha','1,047 Ma fossil age'),('borden','Borden Basin flood'),('craton1047','Cratons at 1,047 Ma')])
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#bangiomorpha">1,047 Ma · Bangiomorpha</a>')
origins+=(docs/'six/sections.html').read_text().replace('An independent 1,047 Ma fossil coincidence</summary>','The 1,047 Ma fossil coincidence</summary><p><a href="#bangiomorpha">Isotope dating, regional flooding and the craton inventory</a></p>')
origins+=(docs/'bangiomorpha/sections.html').read_text()
newitems+=''.join(entry('Start here',k,v) for k,v in [('victor','1,046 Ma · Victor Bay'),('seaways','Independent marine dates'),('offisland','Exclude Baffin Island')])
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#victor">1,046 Ma · Beyond Baffin</a>')
origins=origins.replace('<a href="#bangiomorpha">Age calculation</a>', '<a href="#victor">Test outside Baffin Island</a><a href="#bangiomorpha">Age calculation</a>')
from hashlib import sha256
from html import escape
protocol=(docs/'METHODOLOGY.md').read_bytes()
if sha256(protocol).hexdigest()+'  METHODOLOGY.md' != (docs/'METHODOLOGY.sha256').read_text().strip():
    raise ValueError('Frozen research methodology has changed')
heading,lead,questions=protocol.decode().strip().split('\n\n')
items=''.join('<li>'+escape(line.split('. ',1)[1])+'</li>' for line in questions.splitlines())
newitems+=entry('Start here','methodology','Research methodology')
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#methodology">Research methodology</a>')
origins+=f'''<section id="methodology"><div class="k">Frozen · 27 December 2026</div><h2>{escape(heading[3:])}</h2>
<p>{escape(lead)}</p><ol style="line-height:1.9">{items}</ol>
<div class="subbar"><a href="METHODOLOGY.md" download>Original checklist ↓</a><a href="METHODOLOGY.sha256" download>SHA-256 ↓</a><a href="#omens">Chapter readings</a></div></section>'''
newitems+=entry('Start here','review','782 context reviews')+entry('Start here','findings','Ice, omens &amp; pralaya')
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#review">782 reviews</a><a href="#findings">Context findings</a>')
origins=origins.replace('<a href="METHODOLOGY.md"', '<a href="#review">All 782 records</a><a href="#findings">Context findings</a><a href="METHODOLOGY.md"')
origins+=runpy.run_path(str(docs/'review/build.py'))['html']
newitems+=entry('Start here','cold','Cold and mountain texts')+entry('Start here','oformula','Oxygen equations')
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#cold">Mountain manuscripts</a><a href="#oformula">Oxygen equations</a>')
origins=origins.replace('<a href="#review">Record browser','<a href="#cold">Manuscript evidence</a><a href="#review">Record browser')
origins+=(docs/'cold/sections.html').read_text()
newitems+=entry('Start here','sulfate','Original sulfate samples')+entry('Start here','basins','Zaonega and other basins')
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#sulfate">Sulfate samples</a><a href="#basins">Basin tests</a>')
origins+=runpy.run_path(str(docs/'sulfate/build.py'))['html']
newitems+=entry('Start here','zaonega','Zaonega ages and redox','<a data-section="redox" data-group="Start here" href="#redox">Four shale cores</a><a data-section="independent" data-group="Start here" href="#independent">Exclude Cuddapah</a>')
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#zaonega">Zaonega ages and redox</a>')
s=s.replace('<h3 id="onega">Onega Basin · why the dated object matters</h3>','<h3 id="onega">Onega Basin · why the dated object matters</h3><a href="#zaonega">Age and redox tests →</a>')

s=s.replace('<h3 id="oxygen">04 · Oxygenation</h3>','<h3 id="oxygen">04 · Oxygenation</h3><a href="#oformula">Formula and frozen windows →</a> · <a href="#sulfate">Original samples →</a>')
newitems+=entry('Start here','ice','Ice ages &amp; omens','<a data-section="omens" data-group="Ice ages" href="#omens">Snow in Sanskrit</a><a data-section="icecheck" data-group="Ice ages" href="#icecheck">Six glacial tests</a>')
pin=pin.replace('<div class="subbar">','<div class="subbar"><a href="#ice">Ice ages &amp; omens</a>')
origins+=(docs/'victor/sections.html').read_text().replace('<a href="#seaways">Basin comparisons','<a href="#ice">Upper carbonates &amp; ice</a><a href="#seaways">Basin comparisons')
origins+=(docs/'ice/sections.html').read_text()
mark0='<div class="entry" data-key="fields">'
s=s.replace(mark0,newitems+mark0,1)
s=s.replace('<section id="fields">',origins+'<section id="fields">',1)
s=s.replace('</style>',Path('analysis/origins.css').read_text()+'</style>',1)
insert(1,mod('text','Sanskrit & sources'))
insert(3,mod('pair','Independent tests'))
g='One yojana'
extra=group(6,g,''.join(mod(k,g) for k in ['gola','soil','deep']))
g='Thermal history'
extra+=group(7,g,''.join(entry(g,k,t) for k,t in [('thermal','Mantle expansion'),('cooling','Secular cooling'),('core','Core crystallization'),('radius','Planetary radius'),('tsuchiya','Tsuchiya · figures'),('solver','Independent solver'),('cyclecheck','One-yojana cycle test')]))
mark='<div class="groupbox"><button class="group" aria-expanded="false" aria-controls="group4">'
assert mark in s
s=s.replace(mark,extra+mark)
s=s.replace('<div class="pager">',panels+(docs/'thermal/sections.html').read_text()+(docs/'tsuchiya/sections.html').read_text()+'<div class="pager">')
s=s.replace('<h1>Varāha and the record in stone</h1>','<h1>Earth across kalpas</h1>')
s=s.replace('<div class="cards">','''<div class="subbar jumpbar"><a href="#fields">Eight evidence fields</a><a href="#text-coverage">Textual coverage</a><a href="#roots">Mountain roots</a><a href="#pair-ages">Congo and Limpopo</a><a href="#gola-witness">One yojana</a><a href="#soil">Sediments</a><a href="#deep">Mantle</a><a href="#thermal">Thermal expansion</a><a href="#radius">Radius history</a><a href="#tsuchiya">Tsuchiya model</a></div><div class="cards">''',1)
s=s.replace('<a href="#reader"><strong>542</strong>Text entries</a>','<a href="#text-reader"><strong>782</strong>Combined records</a>')
s=s.replace('</style>', '''.subbar{display:flex;gap:7px;flex-wrap:wrap;margin:14px 0 20px}.subbar a{display:inline-block;padding:6px 11px;background:#e5eee7;color:#124d47;border-radius:6px;text-decoration:none;font-size:.91rem}.subbar a:hover,.subbar a[aria-current]{background:#174d47;color:white}.mount iframe{width:100%;border:0;display:block}.embedded{padding-top:12px}#thermoCase{width:100%}.tmeter{position:relative;background:#edf0eb;height:16px;margin:6px 0 16px;border-radius:3px}.tmeter i{position:absolute;height:100%;background:#157063}.tmeter.mid:after{position:absolute;content:'';left:50%;height:24px;top:-4px;border-left:1px solid #183b37}.tmeter.mid i{min-width:2px}.tval{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}.navrow a[aria-current],.subs a[aria-current]{font-weight:700}#thermal [lang=sa]{font-size:1.3rem;line-height:1.8;color:#834819}#atlas-nav .links{max-height:none}.embedded[hidden]{display:none!important}</style>''',1)
s=s.replace("let target=el(location.hash.slice(1)),page=target?.closest('section')||el('overview');","""let hash=location.hash.slice(1),key=hash.split('-')[0],inside=Object.hasOwn(books,key);
let target=el(inside?key:hash),page=target?.closest('section')||el('overview');""")
s=s.replace("el('active').textContent=link.dataset.group", """if(inside)openStudy(page,hash.slice(key.length+1));
const wrap=link.closest('.groupbox'),branch=link.closest('.entry').querySelector('.child');
el('nav-search').value='';el('notice').hidden=true;
all('.entry,.groupbox').forEach(x=>x.hidden=false);
all('.group,.child').forEach(x=>toggle(x,x===wrap.querySelector('.group')||x===branch));
if(innerWidth>820)requestAnimationFrame(()=>{const n=el('atlas-nav'),a=wrap.querySelector('.subs a[aria-current]')||link;if(a.getBoundingClientRect().bottom>innerHeight-20||a.getBoundingClientRect().top<80)n.scrollTop+=a.getBoundingClientRect().top-150});
el('active').textContent=link.dataset.group""")
s=s.replace("all('.child',g).forEach(b=>toggle(b,false))","all('.child',g).forEach(b=>toggle(b,!!q&&!b.closest('.entry').hidden))")
s=format_reader(s)
s=s.replace('showTable();route();','showTable();\nconst books='+json.dumps(templates,ensure_ascii=False).replace('</','<\\/')+';\nconst routes='+json.dumps({v[0]:k for k,v in modules.items()})+';\nconst heat='+ (docs/'thermal/results.json').read_text()+';\n'+'const tsuRows='+(docs/'tsuchiya/chart.json').read_text()+';\n'+Path('analysis/atlas.js').read_text()+'\nroute();')
s=s.replace('<div class="subbar jumpbar">',pin+'<div class="subbar jumpbar">',1)
s=s.replace('Two accounts of Earth’s restoration meet a test in ancient rocks. Explore how isotope measurements, mineral chemistry and Sanskrit verbs change the interpretation of two fixed dates.', 'Follow the universe from the Big Bang to Earth’s formation. Compare that history with the cycles of creation, dissolution and renewal in Sanskrit texts.')
assert 'const books=' in s and 'id="pralaya"' in s
(docs/'atlas.html').write_text(s)
# Preserve existing standalone studies in the source tree. Pages redirects are generated for all old entry points.
for k,(folder,_,_) in modules.items():
    (docs/folder/'atlas-link.html').write_text(f'''<!doctype html><meta charset=utf-8><title>Earth across kalpas</title><a href="../index.html#{k}">Open the combined atlas</a><script>location.replace('../index.html#{k}'+(location.hash.length>1?'-'+location.hash.slice(1):''))</script>''')

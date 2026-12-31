(() => {
  const el = id => document.getElementById(id)
  const all = (sel,root = document) => [...root.querySelectorAll(sel)]
  const pages = all('.page')
  const links = all('.links a')
  const rail = document.querySelector('.rail')
  const search = el('search')
  const normalize = value => value.toLowerCase().normalize('NFD')
      .replace(/[\u0300-\u036f]/g,'').replace(/[०-९]/g,d=>d.charCodeAt(0)-2406)
      .replace(/sh/g,'s').replace(/\s+/g,' ').trim()
  const setPanel = (btn,open) => {
    btn.setAttribute('aria-expanded', String(open))
    el(btn.getAttribute('aria-controls')).hidden = !open
  }
  all('.group button').forEach(btn=>btn.onclick=()=>setPanel(btn,btn.getAttribute('aria-expanded')!=='true'))
  const appendix = all('.group button').at(-1)
  setPanel(appendix,false)
  const topics = links.map((a,i) => normalize([a.textContent,a.dataset.keywords,pages[i].querySelector('h1').textContent].join(' ')))
  function findTopics(){
    const words = normalize(search.value).split(' ')
    links.forEach((a,i)=>a.hidden = !words.every(w=>topics[i].includes(w)))
    all('.group').forEach(g=>{
      g.hidden=!g.querySelector('a:not([hidden])')
      if(!g.hidden){
        const button=g.querySelector('button')
        setPanel(button,button!==appendix || !!search.value || !!g.querySelector('[aria-current]'))
      }
    })
    el('empty').hidden = links.some(a=>!a.hidden)
  }
  search.oninput = findTopics
  search.onkeydown = e=>{
    if(e.key==='Enter'){
      const visible=links.filter(a=>!a.hidden)
      const q=normalize(search.value)
      const match=visible.find(a=>normalize(a.textContent)===q)
        || visible.find(a=>normalize(a.closest('.group').querySelector('button').textContent)===q)
        || visible.find(a=>a.hash!=='#overview') || visible[0]
      match?.click()
    }
    if(e.key==='Escape'){ search.value='';findTopics() }
  }
  el('reset').onclick=()=>{search.value='';findTopics();search.focus()}
  function menu(open){
    rail.classList.toggle('open',open)
    el('mobile').setAttribute('aria-expanded',String(open))
    if(!open) rail.scrollTop=0
  }
  el('mobile').onclick = () => menu(!rail.classList.contains('open'))
  el('toggle').onclick = () => {
    const compact = el('shell').classList.toggle('compact')
    el('toggle').setAttribute('aria-expanded',String(!compact))
  }
  document.addEventListener('keydown', e=>{
    if(e.key==='Escape' && rail.classList.contains('open')){menu(false);el('mobile').focus()}
  })
  const reset = {}
  all('.filters').forEach(box=>{
    const page = box.closest('.page')
    const rows = all('tbody tr',page)
    const query = box.querySelector('input')
    const type = box.querySelector('select')
    const data = rows.map(tr=>normalize(tr.textContent))
    function filter(){
      let shown=0
      let words=normalize(query.value).split(' ')
      rows.forEach((row,i)=>{
        row.hidden = !words.every(w=>data[i].includes(w)) || !!(type && type.value && row.dataset.kind!==type.value)
        if(!row.hidden) shown++
      })
      box.querySelector('output').textContent = shown ? shown+' of '+rows.length+' rows' : 'No matches. Try another term.'
    }
    query.oninput=filter
    if(type)type.onchange=filter
    reset[page.id]=()=>{query.value=''; if(type)type.value='';filter()}
    box.querySelector('button').onclick=()=>{reset[page.id]();query.focus()}
    filter()
  })
  const work = el('work-select')
  const theme = el('topic-select')
  const phrase = el('passage-query')
  const volumes = all('.work',el('corpus')).map(section=>({
    section,
    records: all('.record',section).map(row=>({
      row, text: normalize(row.textContent.replace(/\s+/g,' '))
    }))
  }))
  function choosePassages(){
    let visible=0, books=0
    const words=normalize(phrase.value).split(' ')
    volumes.forEach(({section,records})=>{
      let found=false
      const allowed=!work.value || work.value===section.dataset.work
      records.forEach(({row,text})=>{
        row.hidden=!(allowed && (!theme.value || row.dataset.theme===theme.value)
                     && words.every(w=>text.includes(w)))
        if(!row.hidden){visible++;found=true}
      })
      section.hidden=!found
      if(found)books++
    })
    el('matches').textContent=visible
      ? visible+' passage'+(visible===1?'':'s')+' in '+books+' text'+(books===1?'':'s')
      : 'No passages match. Clear a filter or try a shorter word.'
  }
  theme.onchange=work.onchange=phrase.oninput=choosePassages
  reset.corpus=()=>{work.value=theme.value=phrase.value='';choosePassages()}
  el('clear-passages').onclick=()=>{reset.corpus();phrase.focus()}
  choosePassages()
  const book = el('book-select')
  const collection = el('set-select')
  const themeChoice = el('theme-select')
  const queryVerse = el('verse-search')
  // Keep word boundaries in the source, but allow quotations without spaces.
  const verseNorm = text => normalize(text).replace(/[\s।॥\u200c\u200d]/g,'')
  const volumesFull = all('.volume').map(volume=>({
    volume,
    groups: all('.reading-set',volume).map(set=>{
      const heading=normalize(volume.querySelector('h2').textContent+' '+set.querySelector('summary').textContent)
      return {set, heading, terms:null}
    })
  }))
  // Accept the edition label, its numeric part and known subdivision numbers.
  // A bare chapter can match several works. The work filter narrows that choice.
  const subdivisions = {
    'pa':{'Pātāla':'5','Sṛṣṭi':'1'},
    'sk':{'Brahmottara':'3.3','Nāgara':'6','Ambikā':'8'},
    'sh':{'Vāyavīya Pūrva':'7.1','Vāyavīya Uttara':'7.2'},
    'fv':{'Pratisarga IV':'3.4'},
    'bv':{'Brahma':'1','Prakṛti':'2'}
  }
  function indexLines(entry){
    if(!entry.terms){
      entry.terms=all('.verse-run',entry.set).flatMap(run=>{
        const ref=run.querySelector('strong').textContent
        const chapter=ref.includes('.') ? ref.slice(0,ref.lastIndexOf('.')+1) : ''
        const code=entry.set.closest('.volume').dataset.code
        const prefixes=new Set([normalize(chapter)])
        const numeric=chapter.match(/(?:\d+\.)+$/)?.[0]
        if(numeric){
          prefixes.add(numeric)
          const part=chapter.slice(0,-numeric.length).trim()
          const section=subdivisions[code]?.[part]
          if(section)prefixes.add(section+'.'+numeric)
        }else if(!chapter){
          const name=normalize(entry.set.querySelector('.run-name').textContent)
          const n=name.match(/अध्यायः\s*(\d+)$/)?.[1]
          if(n)prefixes.add(Number(n)+'.')
        }
        return all('p[lang=sa]',run).map(p=>{
          const n=normalize(p.querySelector('.endno').textContent.match(/([०-९]+[कख]?) ॥$/)[1])
          const numbers=[...new Set([n,n.replace(/[कख]$/,'')])]
          const refs=[...prefixes].flatMap(prefix=>numbers.map(num=>prefix+num))
          return {p,q:verseNorm(p.textContent),refs}
        })
      })
    }
    return entry.terms
  }
  function filterEdition(){
    const text=normalize(queryVerse.value)
    const term=verseNorm(text)
    const reference=/\d+\.\d+[कख]?$/.test(text)
    let visible=0, units=0
    all('.verse-match').forEach(e=>e.classList.remove('verse-match'))
    volumesFull.forEach(({volume,groups})=>{
      let found=false
      groups.forEach(entry=>{
        const {set,heading}=entry
        const ok=(!book.value || volume.dataset.code===book.value) &&
          (!collection.value || collection.value===set.dataset.part) &&
          (!themeChoice.value || set.dataset.themes.includes(themeChoice.value))
        let match=ok && (!text || (!reference && heading.includes(text)))
        if(ok && term){
          for(const line of indexLines(entry)){
            if(line.refs.includes(text) || (!reference && line.q.includes(term))){
              match=true
              line.p.classList.add('verse-match')
            }
          }
        }
        set.hidden=!match
        if(match){found=true; visible++;units+=Number(set.dataset.size)}
      })
      volume.hidden=!found
    })
    el('print-verse').disabled=!visible
    el('verse-count').textContent=visible ? visible+' reading'+(visible===1?'':'s')+' · '+units.toLocaleString('en-US')+' units with context' : 'No match. Try a shorter term or clear the filters.'
  }
  queryVerse.oninput=book.onchange=collection.onchange=themeChoice.onchange=filterEdition
  reset.fulltext=()=>{
    queryVerse.value=book.value=collection.value=themeChoice.value=''
    filterEdition()
  }
  el('reset-verse').onclick=()=>{reset.fulltext();queryVerse.focus()}
  el('expand-verse').onclick=()=>all('.reading-set:not([hidden])').forEach(set=>set.open=true)
  el('fold-verse').onclick=()=>all('.reading-set[open]').forEach(set=>set.open=false)
  filterEdition()
  let current
  function progress(){
    const max = document.documentElement.scrollHeight-innerHeight
    el('progress').style.width = (max>0 ? Math.min(100,Math.max(0,100*scrollY/max)):100)+'%'
  }
  function route(focus=true){
    const hash=location.hash.slice(1)
    const target=el(hash)
    const page=target?.closest('.page')||pages[0]
    const i=pages.indexOf(page)
    if(search.value){search.value='';findTopics()}
    menu(false)
    pages.forEach(p=>p.hidden=(p!==page))
    links.forEach(a=>a.removeAttribute('aria-current'))
    const a=links[i]
    a.setAttribute('aria-current','page')
    const btn=a.closest('.group').querySelector('button')
    setPanel(btn,true)
    el('crumb').textContent=btn.textContent+' / '+a.textContent
    document.title=(i===0 ? '' : a.textContent+' · ')+'Multiverse, Gender and Multiple Creations | Research Papers'
    if(target && target!==page && target.closest('.page')){
      if(target.matches('.reading-set')){
        if(target.hidden || target.closest('.volume').hidden)reset.fulltext()
        target.open=true
        target.scrollIntoView({block:'start'})
      }else{
        reset[page.id]?.()
        target.scrollIntoView({block:'center'})
      }
    }else window.scrollTo(0,0)
    if(focus)el('reading').focus({preventScroll:true})
    if(matchMedia('(min-width:901px)').matches && (a.getBoundingClientRect().bottom>innerHeight||a.getBoundingClientRect().top<0)){
      rail.scrollTop+=a.getBoundingClientRect().top-innerHeight/2
    }
    current=target?.closest('.page') ? target.id : page.id
    progress()
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest('a[href^="#"]')
    if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return
    if(a.classList.contains('skip')){e.preventDefault();menu(false);el('reading').focus();return}
    if(a.hash===location.hash){e.preventDefault();route()}
  })
  window.addEventListener('hashchange',()=>route())
  window.addEventListener('scroll',progress,{passive:true})
  window.addEventListener('resize',progress)
  let clear
  el('copy').onclick = async ()=>{
    const address = (location.protocol==='file:'?'@@LIVE@@':location.href.split('#')[0])+'#'+current
    try{
      await navigator.clipboard.writeText(address)
      el('notice').textContent='Section link copied'
      clearTimeout(clear)
      clear=setTimeout(()=>el('notice').textContent='',1900)
    }catch{window.prompt('Copy this section link',address)}
  }
  let folded=[]
  function preparePrint(allResults=false){
    if(el('fulltext').hidden || folded.length)return
    const selected=all('.reading-set:not([hidden])')
    if(!allResults && selected.some(s=>s.open))return
    // Avoid accidentally printing the entire library from a newly opened page.
    if(!allResults && ![book,collection,themeChoice,queryVerse].some(field=>field.value))return
    folded=selected.filter(s=>!s.open)
    folded.forEach(s=>s.open=true)
  }
  function restoreFolds(){
    folded.forEach(s=>s.open=false)
    folded=[]
  }
  window.addEventListener('beforeprint',()=>preparePrint())
  window.addEventListener('afterprint',restoreFolds)
  el('print-verse').onclick=()=>{preparePrint(true);window.print()}
  el('print').onclick=()=>{
    if(!el('fulltext').hidden && !all('.reading-set[open]:not([hidden])').length &&
       ![book,collection,themeChoice,queryVerse].some(field=>field.value)){
      el('verse-count').textContent='Open a reading or filter results before printing. Use Print results for the entire edition.'
      queryVerse.focus()
      return
    }
    window.print()
  }
  document.body.classList.add('ready')
  if(!location.hash)try{history.replaceState(null,'','#overview')}catch{}
  route(false)
})()

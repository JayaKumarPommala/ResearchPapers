/* DOM contract and interaction tests, no network or browser dependency. */
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const html=fs.readFileSync(new URL('./index.html',import.meta.url),'utf8');
const ids=new Map();
class Element {
  constructor(id,tag,value=''){this.id=id;this.tag=tag;this.value=value;this.textContent='';this.hidden=false;this.style={setProperty(){}};this.classList={remove(){},toggle(){return true;}}}
  set innerHTML(s){this._innerHTML=s;if(this.tag==='select'){const m=/<option value="([^"]*)"/.exec(s);this.value=m?.[1]??''}}
  get innerHTML(){return this._innerHTML||''}
  setAttribute(){}
  addEventListener(evt,fn){this['on'+evt]=fn}
}
const unescape=s=>s.replaceAll('&amp;','&').replaceAll('&quot;','"').replaceAll('&#39;',"'");
for(const m of html.matchAll(/<([a-z]+)\b[^>]*\bid="([^"]+)"[^>]*>/g)){
 const [tag,id]=[m[1],m[2]],e=new Element(id,tag);
 if(tag==='select'){
  const inner=html.slice(m.index+m[0].length).split('</select>')[0];
  const options=[...inner.matchAll(/<option\b([^>]*)>([^<]*)/g)];
  const chosen=options.find(x=>/\bselected\b/.test(x[1]))||options[0];
  if(chosen)e.value=unescape(/value="([^"]*)"/.exec(chosen[1])?.[1]??chosen[2]);
 } else e.value=/\bvalue="([^"]*)"/.exec(m[0])?.[1]??'';
 ids.set(id,e);
}
ids.get('research-data').textContent=html.split('<script id="research-data" type="application/json">')[1].split('</script>')[0];
const location={hash:'#overview',href:'https://example.test/#overview'};
const document={getElementById:id=>ids.get(id),querySelectorAll:()=>[],documentElement:{scrollHeight:100,clientHeight:100,scrollTop:0}};
const window={addEventListener(){},scrollTo(){}};
const ctx=vm.createContext({document,window,location,console,URL,Blob,setTimeout});
const script=html.split('<script>')[1].split('</script>')[0];
vm.runInContext(script,ctx);
const run=x=>vm.runInContext(x,ctx);
const check=(name,fn)=>{fn();console.log('PASS',name)};
check('page registry and links',()=>{assert.equal(run('pages.length'),39);for(const id of run('pages.map(p=>p.id)')){assert(ids.has(id));location.hash='#'+id;run('navigate()');assert(ids.get('crumb').textContent.length>5);}});
check('overview',()=>assert.equal((ids.get('overviewCards').innerHTML.match(/class="card"/g)||[]).length,4));
check('event network',()=>{assert.equal(run("reach('R','K')"),true);assert.equal(run("reach('K','L')||reach('L','K')"),false);ids.get('eventA').value='K';ids.get('eventB').value='L';run('compare()');assert.match(ids.get('eventRelation').innerHTML,/Order not established/);});
check('dynasty lanes',()=>{assert.match(ids.get('laneCount').textContent,/19 of 19/);ids.get('laneSearch').value='Kuru';run('renderLanes()');assert.match(ids.get('lanes').innerHTML,/Kuru/);});
check('alternative witnesses',()=>{for(const [k,v] of Object.entries({MT:257,VA:251,BD:261,PARGITER:267})){ids.get('parallelSelect').value=k;run('pchart()');assert.equal(Number(ids.get('parallelTotal').textContent),v)}});
check('836 calculator',()=>{for(const [m,a,t,expected] of [[123,456,836,'Exact conditional match'],[133,456,836,'+10 years']]){ids.get('maurya').value=m;ids.get('andhra').value=a;ids.get('interval').value=t;run('calc()');assert(ids.get('calcResult').innerHTML.includes(expected));}});
check('153 and 154 audit',()=>{for(const n of ['153','154']){ids.get('hypSelect').value=n;run('hypRender()');assert.equal(run('hypRows().length'),Number(n));}});
check('source and Sanskrit filtering',()=>{assert.match(ids.get('verseCount').textContent,/19 selected/);ids.get('verseSearch').value='Vajra';run('renderVerses()');assert.match(ids.get('verseList').innerHTML,/Vajra/);assert(ids.get('commentList').innerHTML.includes('Research finding'));});
check('register filtering and pagination',()=>{ids.get('dataset').value='Sanskrit witness ledger (496)';run('renderData()');assert.match(ids.get('dataCount').textContent,/496 records/);ids.get('dataSearch').value='zzzzzz';run('renderData()');assert.match(ids.get('dataCount').textContent,/0 records/);});
check('diagnostic logger',()=>{assert.match(ids.get('logCount').textContent,/960 diagnostic records/);ids.get('logRun').value='R05';run('renderLogs()');assert.match(ids.get('logCount').textContent,/280 diagnostic records/);ids.get('logSearch').value='graph_result';run('renderLogs()');assert.match(ids.get('logOutput').textContent,/graph_result/);});
check('CSV export formatting',()=>assert.equal(run('csv([{a:1},{a:2}])'),'"a"\r\n"1"\r\n"2"'));
check('R06 generation variants',()=>{for(const [v,n] of Object.entries({BP_VRSNI:15,BP_ANDHAKA:12,BP_ANU:15,VP_ANDHAKA:12})){ids.get('generationPath').value=v;run('generationRender()');assert.equal(run('generationRows().length'),n)}}); 
check('R06 conditional slot counts',()=>{for(const [v,n] of Object.entries({founder_included:148,founder_excluded:149})){ids.get('slotConvention').value=v;run('slotRender()');assert.equal(run('slotRows().length'),153);assert.match(ids.get('slotSummary').textContent,new RegExp(n+' unidentified'))}});
check('R06 regional records and filters',()=>{assert.equal(run('R6.nepal.length'),43);assert.equal(run('R6.chinese.length'),39);ids.get('nepalDynasty').value='Kirāta';assert.equal(run('nepalRows().length'),32);ids.get('regionFilter').value='China';run('regionRender()');assert.match(ids.get('regionPassages').innerHTML,/大同意王/);assert(!ids.get('regionPassages').innerHTML.includes('Singapore Stone'))});
check('R06 separate commentaries',()=>assert.match(ids.get('commentList').innerHTML,/pūrvoktavicitrathātmajādvidūrathāt/));
check('R07 pair constraints',()=>{assert.equal(run("sum7('known_pairs')"),254);assert.equal(run("sum7('incomplete_pairs')"),553);assert.equal(run("sum7('exact_numeric')"),0);assert.match(ids.get('r07PairTable').innerHTML,/separate overlapping kingdoms/);});
check('R07 ethnonym filtering',()=>{ids.get('r07PeopleSearch').value='Pahlava';run('r07PeopleRender()');assert.match(ids.get('r07PeopleTable').innerHTML,/Parthava/);assert.equal(run('r07PeopleRows().length'),1);});
check('R07 river and commentary filters',()=>{ids.get('r07RiverSearch').value='Volga';run('r07RiverRender()');assert.match(ids.get('r07RiverTable').innerHTML,/Rha/);assert.match(ids.get('commentList').innerHTML,/Sāyaṇa/);assert.match(ids.get('r07RiverPassages').innerHTML,/phalarasaḥ/);});
check('Historical Association navigation and sources',()=>{
  assert.equal(run("pages.filter(p=>p.group==='Historical Association').length"),14);
  assert.equal(run("pages.find(p=>p.id==='sam-lineage').group"),'Historical Association');
  assert.equal((html.match(/href="#sam-lineage"/g)||[]).length,14);
  assert.match(html,/PROVISIONAL_GENEALOGICAL_LINK/);
  assert.equal(run('haTexts.length'),82);
  assert.equal(run('new Set(haTexts.map(x=>x.locus)).size'),82);
  assert.equal(run("haTexts.every(t=>t.url.startsWith('https://')&&t.original&&t.reading)"),true);
  assert.equal(run("haGroupsData.filter(x=>x.comparison).length"),4);
  assert.equal(run("haGroupsData.every(x=>x.external_war_identification==='Unverified')"),true);
  assert.match(ids.get('haPlataea').innerHTML,/Βακτρίους/);
  assert.match(ids.get('haCounts').innerHTML,/ἕνδεκα/);
});
check('People, inscriptions and distinct translations',()=>{
  assert.equal(run('profileRows().length'),19);
  assert.ok(run('haGroupsData.every(g=>detailData.some(d=>d.group===g.group))'));
  assert.ok(run("detailData.every(d=>[d.reading_url,d.original_url].every(u=>u.startsWith('https://')))"));
  assert.equal(run("detailData.filter(d=>d.group==='Kāmbojas').every(d=>d.scope==='Unresolved')"),true);
  ids.get('pdGroup').value='Tukhāras';run('renderDetails()');
  assert.equal(run('profileRows().length'),2);
  assert.equal(run('new Set(profileRows().map(x=>x.source_id)).size'),1);
  assert.equal(run('new Set(profileRows().map(x=>x.reading_by)).size'),2);
  ids.get('pdReset').onclick();
  ids.get('pdSearch').value='Paradan';run('renderDetails()');
  assert.equal(run('profileRows().length'),1);
  assert.match(ids.get('pdList').innerHTML,/Παραδηνήν/);
  ids.get('pdReset').onclick();
  ids.get('pdType').value='Relief label';run('renderDetails()');
  assert.equal(run('profileRows().length'),3);
  assert.match(ids.get('pdList').innerHTML,/sg\?shkš/);
  ids.get('pdReset').onclick();
});
check('Historical Association group search and reader',()=>{
  assert.equal(run('haPeopleRows().length'),7);
  ids.get('haSearch').value='Parada';run('haRender()');
  assert.equal(run('haPeopleRows().length'),1);
  assert.match(ids.get('haGroups').innerHTML,/15.9/);
  ids.get('haSearch').value='';ids.get('haStatus').value='Unresolved';run('haRender()');
  assert.equal(run('haPeopleRows().length'),3);
  ids.get('haLanguage').value='Avestan';ids.get('haTopic').value='Conflict';run('haRead()');
  assert.equal(run('haPassageRows().length'),6);
  ids.get('haReset').onclick();
  assert.equal(run('haPassageRows().length'),82);
});
check('Independent event evidence and spelling screen',()=>{
  assert.equal(run('haScreenRows.length'),16);
  assert.equal(run('haScreenRows.reduce((n,x)=>n+Number(x.candidate_tokens),0)'),17);
  assert.match(ids.get('haKadesh').innerHTML,/Swtḫ/);
  assert.match(ids.get('haDeployment').innerHTML,/Σακέων/);
  assert.match(ids.get('haHorse').innerHTML,/kauruuahe/);
  assert.match(ids.get('haArachosia').innerHTML,/Gadutava/);
  assert.equal(run("haTexts.filter(r=>r.language==='Greek').length"),35);
});
check('External sources only and reproducible number counts',()=>{
  assert.equal(run("haTexts.every(x=>['Egyptian','Avestan','Old Persian','Greek'].includes(x.language))"),true);
  assert.equal(run("haExt.filter(x=>x.language==='Egyptian').reduce((n,x)=>n+Number(x.screened),0)"),101796);
  assert.equal(run("haExt.filter(x=>x.language==='Egyptian').reduce((n,x)=>n+Number(x.eleven_seven),0)"),2);
  assert.equal(run("haTexts.filter(x=>x.language==='Egyptian').length"),13);
  assert.match(ids.get('haSusa').innerHTML,/sg\?shkš/);
  ids.get('haStatus').value='';ids.get('haSearch').value='Bāxtriš';run('haRender()');
  assert.equal(run('haPeopleRows().length'),1);
  ids.get('haSearch').value='';run('haRender()');
});
check('Alternative numbers and parallel copies',()=>{
  assert.equal(run('hVariants.length'),10);
  assert.equal(run('hCopies.length'),10);
  assert.equal(run("hCopies.filter(x=>x.division_at_58==='Pre preserved').length"),4);
  assert.equal(run("hVariants.filter(x=>x.test==='Adjacent sentences').length"),2);
  assert.equal(run("hVariants.filter(x=>x.test.startsWith('18 by')).length"),5);
  assert.match(ids.get('hThebes').innerHTML,/ἑβδόμῳ/);
  assert.match(ids.get('hAbydos').innerHTML,/δεούσαις/);
  assert.match(ids.get('hEgyptAdjacent').innerHTML,/⸮⸢7⸣/);
  assert.ok(run("haGroupsData.every(x=>x.passages.split('|').every(k=>haTexts.some(t=>t.locus===k)))"));
});


check('Reconstructed family tree and direct link',()=>{
 const tree=ids.get('reconstructed-family-tree');
 let scrolled=false;
 tree.scrollIntoView=()=>{scrolled=true};
 location.hash='#reconstructed-family-tree';run('navigate()');
 assert.equal(run('active'),'sam-lineage');
 assert.ok(scrolled);
 const markup=html.split('id="reconstructed-family-tree"')[1].split('</section>')[0];
 assert.match(markup,/2\. Reconstructed family tree/);
 for(const name of ['Pratīpa','Śantanu','Bāhlīka','Somadatta','Bhūriśravas','Unnamed princess','Narīmān','Sām','Zāl','Rostam','Farāmarz'])assert.ok(markup.split('class="bt-sr"')[0].includes(name),name);
 assert.ok(markup.includes('bt-proposed')&&markup.includes('King of Balkh?'));
});


check('Regional map, family trees and source links',()=>{
  const file='Regional_Lineages_Balkh_Zabul_Gandhara.png';
  const img=fs.readFileSync(new URL('./'+file,import.meta.url));
  const digest=value=>createHash('sha256').update(value).digest('hex');
  assert.equal(digest(img),'2beb3838e714ab5b79e297923843328757e7378b87a0741193d1bd4f6979e808');
  assert.equal(img.readUInt32BE(16),1760);
  assert.equal(img.readUInt32BE(20),2020);
  const region=html.split('id="regional-lineages"')[1].split('</section>')[0];
  assert.ok(region.includes('<img src="'+file+'"'));
  assert.equal((region.match(/class="rl-tree"/g)||[]).length,7);
  assert.equal(run("pages.find(p=>p.id==='regional-lineages').group"),'Historical Association');
  for(const [id,marker] of [['kirata-nepal','पंवी'],['hastinapura-flood','Road 2']]){
    assert(html.split('id="'+id+'"')[1].split('</section>')[0].includes(marker));
  }
  assert(html.includes('NN 0939') && html.includes('krthrn whrkyn'));
  for(const nav of html.matchAll(/<nav class="ha-tabs".*?<\/nav>/g)){
    assert.equal((nav[0].match(/href="#india-archives"/g)||[]).length,1);
    assert.equal((nav[0].match(/href="#regional-lineages"/g)||[]).length,1);
    assert.equal((nav[0].match(/aria-current="page"/g)||[]).length,1);
  }
  for(const id of ['regional-family-trees','regional-epic-families','regional-evidence','regional-hypothesis']){
    let jumped=false;
    ids.get(id).scrollIntoView=()=>{jumped=true};
    location.hash='#'+id;run('navigate()');
    assert.equal(run('active'),'regional-lineages');
    assert.ok(jumped);
  }
  for(const term of ['Garšāsp as uncle','Garšāsp as grandfather','Gāndhārī','Sudakṣiṇa','Sunandā','Sukumārī','7.19.9–11','Unverified identification'])assert.ok(region.includes(term));
  const rows=JSON.parse(ids.get('research-data').textContent).datasets['Historical hypothesis 153'];
  // Preserve every field of the original 153 records, including source and status.
  assert.equal(digest(JSON.stringify(rows)),'cc6e9d699fd4d77082978134dd3dd1fa534482ec89cc5a426e83c24872a31ec3');
  assert.deepEqual(rows.map(x=>Number(x.ordinal)),Array.from({length:153},(_,i)=>i+1));
});
check('Iranian and Greek audit, trees and deep links',()=>{
 const audit=html.split('id="iranian-greek-audit"')[1].split('</section>')[0];
 assert.equal((audit.match(/class="rl-tree"/g)||[]).length,6);
 for(const label of ['Rohhām','Bāzūr','yabbū-xāgān','Bānūgošasp','گردان بلخ','Σάγγαλα','Jayadratha','1,472','1,422']) assert.ok(audit.includes(label));
 for(const id of ['families','campaign','iran','greece','verdict']){
  ids.get('audit-'+id).scrollIntoView=()=>{};
  location.hash='#audit-'+id;run('navigate()');assert.equal(run('active'),'iranian-greek-audit');
 }
});
console.log('All static-atlas contract tests passed.');

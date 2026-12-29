// Offline JavaScript smoke test with a minimal DOM stub, no external packages.
// This validates data binding and generated markup, not browser visual layout.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.join(__dirname,'..'),html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const data=html.match(/<script id="research-data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const code=html.match(/<script>\s*([\s\S]*?)<\/script>\s*<\/body>/)[1];
class Element {
 constructor(id){this.id=id;this._html="";this.value="";this.textContent="";this.hidden=false;this.children=[];this.firstChild={textContent:""};this.classList={contains:x=>x==="panel"};this.dataset={tab:id};}
 set innerHTML(value){this._html=value;const m=value.match(/^<option value="([^"]*)"/);if(m)this.value=m[1];}
 get innerHTML(){return this._html}
 addEventListener(){}
 setAttribute(k,v){this[k]=v;}
}
const ids=new Map();function get(id){if(!ids.has(id))ids.set(id,new Element(id));return ids.get(id)}
get("research-data").textContent=data;
for(const [id,value] of Object.entries({dataset:"reference","chart-format":"north",tier:"all",metric:"solar_relative_resid","stage-body":"Moon","file-filter":""}))get(id).value=value;
const tabs=["overview","charts","trajectory","dates","researchers","residuals","texts","method","files"].map(get);
get("register-doc").children=[{textContent:"Rohiṇī",hidden:false},{textContent:"Other",hidden:false}];
const loc={hash:""},context={document:{getElementById:get,querySelectorAll:s=>s===".panel"||s==="#nav button"?tabs:[]},location:loc,history:{replaceState:(_,__,h)=>loc.hash=h},window:{addEventListener(){},scrollTo(){}},console};
vm.createContext(context);vm.runInContext(code,context);
const D=JSON.parse(data),count=(id,p)=>[...get(id).innerHTML.matchAll(p)].length;
assert.equal(count("metrics",/class="stat"/g),4);
assert.equal(count("south",/class="number"/g),12);
assert.equal(count("birth-gallery",/class="number"/g),84);
get("chart-format").value="south";get("chart-format").onchange();
assert.equal(count("south",/class="sign /g),12);
assert.equal(count("graha-table",/<tr>/g),11);
assert.match(get("south").innerHTML,/Kṛṣṇa/);
assert.equal(count("birth-gallery",/data-chart-person=/g),7);
assert.equal(count("person",/<option/g),7);
get("person").value="Nakula";get("person").onchange();
assert.match(get("chart-status").innerHTML,/Illustrative/);
assert.equal(count("graha-table",/<tr>/g),11);
assert.equal(D.twin_births.length,36);assert.equal(D.twins.length,360);
assert.equal(D.researcher_charts.authors.length,6);
assert.equal(D.researcher_charts.authors.reduce((n,a)=>n+a.branches.length,0),8);
assert.match(get("author-chart-Raman").innerHTML,/35\.482/);
assert.match(get("author-chart-Fagan").innerHTML,/5\/8/);
assert.match(get("author-chart-Rao").innerHTML,/not a same-date error/);
assert.match(get("author-chart-Rajaram").innerHTML,/No source natal positions published/);
assert.equal(count("author-summary-table",/class="compare-person"/g),9);
assert.equal(count("author-summary-table",/class="comparison-table"/g),28);
assert.equal(Object.keys(D.researcher_charts.witnesses).length,21);
assert.match(get("author-summary-table").innerHTML,/Consolidated planetary deviation matrix/);
const matrix=get("author-summary-table").innerHTML.match(/class="comparison-table-wrap comparison-matrix"[\s\S]*?<\/table>/)[0];
const matrixRows=[...matrix.matchAll(/<tr(?: [^>]*)?>([\s\S]*?)<\/tr>/g)].map(m=>m[1]);
assert.equal(matrixRows.length,30); // heading + ten grahas/lagna + nineteen textual constraints
assert.equal([...matrixRows[0].matchAll(/<th scope="col" role="columnheader" data-matrix-column="\d+">/g)].length,11);
const cells=row=>[...row.matchAll(/<td(?: [^>]*)?>([\s\S]*?)<\/td>/g)].map(m=>m[1]);
const checkVal=(cell,v)=>assert.ok(cell.includes(v.toFixed(3)+"°"),v+" not found in cell");
for(const [i,b] of Object.keys(D.researcher_charts.common_native).entries()){
 const row=matrixRows[i+1],c=cells(row);
 assert.equal(c.length,10);
 checkVal(c[0],D.researcher_charts.common_native[b]);
 for(const [j,a] of D.researcher_charts.authors.entries()){
  const pos=a.common.find(r=>r.body===b),cell=c[j+1];
  if(pos.source_lon!==null){checkVal(cell,pos.source_lon);checkVal(cell,pos.source_minus_common_deg);}
  else if(pos.source_sign===null)assert.match(cell,/Not published/);
  else assert.ok(cell.includes(D.researcher_charts.signs[pos.source_sign]));
  for(const branch of a.branches){
   const v=branch.rows.find(r=>r.body===b);
   checkVal(cell,v.native_lon);checkVal(cell,v.native_minus_common_deg);
  }
 }
 for(const [j,y] of ["3227","4533"].entries())checkVal(c[7+j],D.researcher_charts.dated_references[y][b]);
 assert.match(c[9],/Bhāgavata|Viṣṇu|Garga/);
}
const w=D.researcher_charts.witnesses;
const textKeys=[...D.researcher_charts.gate_definitions.map(g=>g[0]),"weekday","rise","karana","joint","month","abhijit","grahas","balarama","offsets","ages","duration","kali","saptarshi","linked_events"];
assert.equal(textKeys.length,19);
const evidenceCells=Object.fromEntries(textKeys.map((k,i)=>[k,cells(matrixRows[11+i])]));
const statusClass=b=>b===true?'yes':b===false?'no':'unknown';
function statusFor(cell,label){
 const block=cell.split('<span class="matrix-source-label">'+label+'</span>')[1];
 assert.ok(block,'missing status label '+label);
 const m=block.match(/<span class="gate-result (yes|no|unknown|partial)">/);
 assert.ok(m,'missing status for '+label);return m[1];
}
for(const [i,k] of textKeys.entries()){
 const c=evidenceCells[k];assert.equal(c.length,10);
 assert.match(c[9],/witness-ref/);
 assert.ok(c[9].includes(w[k][1].replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;")));
 for(let j=0;j<9;j++){
  assert.match(c[j],/class="gate-result (yes|no|unknown|partial)"/);
  assert.match(c[j],/matrix-mobile-label/);
 }
 for(const [j,a] of D.researcher_charts.authors.entries()){
  const cell=c[j+1];
  assert.ok(cell.includes(a.name));assert.ok(statusFor(cell,'Published / reported'));
  if(i<5){
   const g=D.researcher_charts.gate_definitions[i],v=a.source_chart_gate_values[k];
   if(v!==null){checkVal(cell,v);assert.equal(statusFor(cell,'Published / reported'),statusClass(v>=g[4]&&v<g[5]));}
  }
  if(a.branches.length){
   for(const b of a.branches){
    const label=b.calendar==="Julian"?"Native J":"Native G";
    if(i<5){const g=b.text_gates.angular[i];checkVal(cell,g.native_deg);assert.equal(statusFor(cell,label),statusClass(g.native_pass));}
    if(k==="weekday")assert.equal(statusFor(cell,label),statusClass(b.text_gates.wednesday));
    if(k==="rise")assert.equal(statusFor(cell,label),statusClass(b.text_gates.limb_within_muhurta));
    if(k==="karana")assert.equal(statusFor(cell,label),statusClass(b.text_gates.karana==="Bava"));
    if(k==="joint")assert.equal(statusFor(cell,label),statusClass(b.text_gates.joint_hits>0));
   }
   if(i>=9)assert.equal(statusFor(cell,'Native J / G'),'unknown');
  }else assert.equal(statusFor(cell,'Native'),'unknown');
 }
}
assert.equal(statusFor(evidenceCells.solar[2],'Published / reported'),'yes'); // Rao: entire Siṃha sign
assert.equal(statusFor(evidenceCells['rohiṇī'][2],'Published / reported'),'unknown'); // Taurus alone ≠ Rohiṇī
assert.equal(statusFor(evidenceCells.offsets[0],'Undated reference'),'no');
assert.equal(statusFor(evidenceCells.rise[0],'Undated reference'),'partial');
assert.equal(statusFor(evidenceCells.balarama[7],'Native at moonrise'),'partial');
assert.equal(statusFor(evidenceCells.balarama[8],'Native at moonrise'),'partial');
assert.equal(statusFor(evidenceCells.joint[8],'Native at moonrise'),'yes');

// Aggregate every displayed textual status independently from the detailed matrix.
// Alternative J/G views are kept separate; the joint row counts only once.
const expectedViews=[];
for(const [j,a] of D.researcher_charts.authors.entries()){
 expectedViews.push({id:a.key+'-source',group:'source',states:textKeys.map(k=>statusFor(evidenceCells[k][j+1],'Published / reported'))});
 for(const b of a.branches){
  const id=b.calendar==='Julian'?'J':'G';
  expectedViews.push({id:a.key+'-'+id,group:'native',states:textKeys.map((k,i)=>statusFor(evidenceCells[k][j+1],i>=9?'Native J / G':'Native '+id))});
 }
}
for(const [id,j,label] of [['Ref',0,'Undated reference'],['3227',7,'Native at moonrise'],['4533',8,'Native at moonrise']]){
 expectedViews.push({id:id+'-model',group:'model',states:textKeys.map(k=>statusFor(evidenceCells[k][j],label))});
}
const summaryTable=get("author-summary-table").innerHTML.match(/class="comparison-table-wrap status-summary"[\s\S]*?<\/table>/)[0];
const summaryRows=[...summaryTable.matchAll(/<tr role="row" data-status-view="([^"]+)"[^>]*>([\s\S]*?)<\/tr>/g)];
assert.equal(summaryRows.length,17);
assert.equal(expectedViews.length,17);
const classes=['yes','no','partial','unknown'],statuses=['Pass','Fail','Partial','Not evaluable','Total'];
const summaryCounts={};
for(const [id,v] of expectedViews.map(v=>[v.id,v])){
 const row=summaryRows.find(r=>r[1]===id);
 assert.ok(row,'missing count row '+id);
 const actual=[...row[2].matchAll(/data-status-count="([^"]+)">[\s\S]*?<span class="(?:gate-result (?:yes|no|partial|unknown)|count-total)">(\d+)<\/span>/g)];
 assert.deepEqual(actual.map(r=>r[1]),statuses);
 const nums=actual.map(r=>Number(r[2])),expected=classes.map(c=>v.states.filter(s=>s===c).length);
 assert.deepEqual(nums,[...expected,19],id);
 assert.equal(nums.slice(0,4).reduce((a,b)=>a+b,0),19);
 summaryCounts[id]=nums.slice(0,4);
}
assert.deepEqual(summaryCounts['Raman-source'],[4,3,0,12]);
assert.deepEqual(summaryCounts['Ref-model'],[7,2,2,8]);
assert.deepEqual(summaryCounts['3227-model'],[5,4,2,8]);
assert.deepEqual(summaryCounts['4533-model'],[8,1,2,8]);
const allPass=textKeys.filter((k,i)=>expectedViews.every(v=>v.states[i]==='yes'));
assert.equal(allPass.length,0);
assert.match(get("author-summary-table").innerHTML,/data-universal-pass="0"/);
const sharedModel=textKeys.filter((k,i)=>expectedViews.filter(v=>v.group==='model').every(v=>v.states[i]==='yes'));
assert.deepEqual(sharedModel,['solar','rohiṇī','ashtami','lagna']);
const commonSource=textKeys.filter((k,i)=>{
 const x=expectedViews.filter(v=>v.group==='source').map(v=>v.states[i]);
 return x.filter(z=>z==='yes').length>=2&&x.every(z=>z==='yes'||z==='unknown');
});
assert.deepEqual(commonSource,['solar','lagna']);
const nativeFail=textKeys.filter((k,i)=>expectedViews.filter(v=>v.group==='native').every(v=>v.states[i]==='no'));
assert.deepEqual(nativeFail,['yoga','joint']);
assert.equal([...matrix.matchAll(/All 3 model configurations pass/g)].length,4);
assert.equal([...matrix.matchAll(/All scored published sources pass · 3\/6 covered/g)].length,2);
assert.equal([...matrix.matchAll(/All 8 native date branches fail/g)].length,2);
assert.equal([...matrix.matchAll(/All 3 model configurations partial/g)].length,1);
assert.equal([...matrix.matchAll(/All 3 model configurations fail/g)].length,1);

// Independently verify matched denominators, status restrictions and exact
// angular/time residuals against archived source/native data and matrix states.
const matchKeys=['solar','rohiṇī','ashtami','yoga','lagna','weekday','rise','karana'];
const domainKeys=matchKeys.slice(0,5);
const srcViews=expectedViews.filter(v=>v.group!=='model');
function expectedAngle(modelKey,k){
 const m=modelKey==='Ref'?D.researcher_charts.common_native:D.researcher_charts.dated_references[modelKey];
 const row=modelKey==='Ref'?D.births.find(x=>x.person==='Krishna'):D.dated_constraints.find(x=>String(x.year_BCE)===modelKey);
 return k==='solar'?m.Sun:k==='rohiṇī'?m.Moon:k==='lagna'?m.Lagna:Number(row[k==='ashtami'?'elongation_deg':'yoga_deg']);
}
const angleDelta=(a,b)=>((a-b+180)%360+360)%360-180;
const angleMiss=(v,lo,hi)=>v>=lo&&v<hi?0:Math.min(Math.abs(angleDelta(v,lo)),Math.abs(angleDelta(v,hi)));
for(const key of ['Ref','3227','4533']){
 const groups=JSON.parse(vm.runInContext('JSON.stringify(matchedGroups(D.researcher_charts,researchModels(D.researcher_charts).find(m=>m.key==='+JSON.stringify(key)+')))',context));
 assert.equal(groups.length,14);
 const model=expectedViews.find(v=>v.id===key+'-model');
 let n=0,deltas=0;
 for(const g of groups){
  const comparison=srcViews.find(v=>v.id===g.key);
  assert.ok(comparison);
  const [authorKey,basis]=g.key.split('-'),a=D.researcher_charts.authors.find(a=>a.key===authorKey);
  const br=a.branches.find(b=>(b.calendar==='Julian'?'J':'G')===basis);
  const expected=matchKeys.filter(k=>{
   const i=textKeys.indexOf(k);
   return ['yes','no'].includes(model.states[i])&&['yes','no'].includes(comparison.states[i])&&(k!=='rise'||(key!=='Ref'&&!!br));
  });
  assert.deepEqual(g.rows.map(r=>r.k),expected,g.key);
  n+=g.rows.length;
  for(const r of g.rows){
   const i=textKeys.indexOf(r.k);
   assert.equal(r.mc.status,model.states[i]==='yes'?'Pass':'Fail');
   assert.equal(r.rc.status,comparison.states[i]==='yes'?'Pass':'Fail');
   const expectedOutcome=r.mc.status==='Pass'?(r.rc.status==='Pass'?'both-pass':'case-fail'):(r.rc.status==='Pass'?'model-fail':'both-fail');
   assert.equal(r.outcome,expectedOutcome);
   if(domainKeys.includes(r.k)){
    const mc=expectedAngle(key,r.k),rc=br?br.text_gates.angular.find(x=>x.key===r.k).native_deg:a.source_chart_gate_values[r.k];
    if(rc!==null){
     assert.equal(r.deviation.unit,'deg');
     assert.ok(Math.abs(r.deviation.delta-angleDelta(rc,mc))<1e-9);
     const domain=D.researcher_charts.gate_definitions.find(x=>x[0]===r.k);
     assert.ok(Math.abs(r.deviation.modelMiss-angleMiss(mc,domain[4],domain[5]))<1e-9);
     assert.ok(Math.abs(r.deviation.caseMiss-angleMiss(rc,domain[4],domain[5]))<1e-9);
     deltas++;
    }else{
     assert.equal(r.deviation.unit,'sign');assert.equal(r.deviation.delta,null);
     const body={solar:'Sun','rohiṇī':'Moon',lagna:'Lagna'}[r.k],si=a.common.find(x=>x.body===body).source_sign;
     assert.ok(Math.abs(r.deviation.minimum-angleMiss(mc,si*30,si*30+30))<1e-9);
    }
   }
   if(r.k==='rise'){
    const row=D.dated_constraints.find(x=>String(x.year_BCE)===key);
    assert.equal(r.deviation.unit,'min');
    assert.ok(Math.abs(r.deviation.delta-(br.text_gates.moonrise_limb_min-Number(row.moonrise_minus_midnight_min)))<1e-9);
    assert.ok(Math.abs(r.deviation.modelMiss-Math.max(0,Math.abs(Number(row.moonrise_minus_midnight_min))-48))<1e-9);
    assert.ok(Math.abs(r.deviation.caseMiss-Math.max(0,Math.abs(br.text_gates.moonrise_limb_min)-48))<1e-9);
   }
   if(r.k==='karana'){assert.equal(r.deviation.unit,'category');assert.equal(r.deviation.delta,null);}
   if(r.k==='weekday'){const days=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];const row=D.dated_constraints.find(x=>String(x.year_BCE)===key);assert.equal(r.deviation.delta,(days.indexOf(br.text_gates.weekday)-days.indexOf(key==='Ref'?'Wednesday':row.weekday_before_sunrise)+10)%7-3);}
  }
 }
 assert.equal(n,key==='Ref'?66:74);
 assert.equal(deltas,45);
 for(const [a,qty] of [['Raman',6],['Rao',2],['Fagan',2],['Bansal',0],['Gyananand',0],['Rajaram',0]])assert.equal(groups.find(g=>g.key===a+'-source').rows.length,qty);
 console.log('PASS: '+key+' matched comparison ('+n+' common pairs, '+deltas+' exact angular residuals).');
 const markup=vm.runInContext('matchedTable(D.researcher_charts,researchModels(D.researcher_charts).find(m=>m.key==='+JSON.stringify(key)+'))',context);
 assert.equal([...markup.matchAll(/data-match-key="/g)].length,n);
 assert.equal([...markup.matchAll(/data-match-key="joint"/g)].length,0);
 assert.equal([...markup.matchAll(/data-match-key="rise"/g)].length,key==='Ref'?0:8);
 assert.equal([...markup.matchAll(/data-common-count="0"/g)].length,3);
 assert.equal([...markup.matchAll(/data-match-unit="sign"/g)].length,4);
 assert.match(markup,/Exact Δ unavailable/);
 assert.ok(!markup.includes('Δ Ref ')); // every signed residual is to the selected model
}
const matched=get("author-summary-table").innerHTML.match(/class="comparison-table-wrap matched-comparison"[\s\S]*?<\/table>/)[0];
assert.equal([...matched.matchAll(/data-match-key="/g)].length,66);
for(const k of matchKeys.filter(k=>k!=='rise'))assert.ok(matched.includes(w[k][1].replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;")));
const filtered=vm.runInContext('matchedTable(D.researcher_charts,researchModels(D.researcher_charts)[0],"Raman","source")',context);
assert.equal([...filtered.matchAll(/data-matched-view="/g)].length,1);
assert.equal([...filtered.matchAll(/data-match-key="/g)].length,6);
assert.match(html,/@media\(max-width:840px\)\{[\s\S]*?\.matched-comparison \{border:0;max-width:100%;overflow:visible;min-width:0\}/);
assert.match(html,/@media\(max-width:600px\)\{\s*#author-summary-table \.matched-comparison \.comparison-table tr \{grid-template-columns:minmax\(0,1fr\)\}/);

assert.match(html,/@media\(max-width:700px\)[\s\S]*?\.status-summary \{overflow:visible;border:0\}/);
console.log("PASS: 17 evidence-view totals × 19 statuses; 323 matrix-to-summary reconciliations and commonality scope checks.");

assert.equal([...matrix.matchAll(/data-matrix-kind="evidence"/g)].length,19);
assert.equal([...matrix.matchAll(/data-matrix-kind="planet"/g)].length,10);
assert.equal([...matrix.matchAll(/class="matrix-mobile-label"/g)].length,290);
assert.match(get("author-summary-table").innerHTML,/id="matrix-scope"/);
assert.match(get("author-summary-table").innerHTML,/id="matrix-case"/);
assert.equal([...matrix.matchAll(/data-matrix-column="\d+"/g)].length,301);
// Non-browser CSS/markup regression: mobile table uses intrinsic-width-free grid rows,
// visible researcher labels and no scroll container. Visual layout not asserted.
const mobileCSS=html.match(/@media\(max-width:1100px\)\{[\s\S]*?\n\}/)[0];
assert.match(mobileCSS,/comparison-matrix \{overflow:visible/);
assert.match(mobileCSS,/comparison-table \{display:block;width:100%;min-width:0;max-width:100%/);
assert.match(mobileCSS,/grid-template-columns:repeat\(2,minmax\(0,1fr\)\)/);
assert.match(mobileCSS,/td:last-child \{grid-column:1\/-1;grid-row:2/);
assert.match(mobileCSS,/matrix-mobile-label \{display:block/);
assert.match(html,/@media\(max-width:600px\)\{\s*#author-summary-table \.comparison-matrix \.comparison-table tr \{grid-template-columns:minmax\(0,1fr\)\}/);
assert.match(matrix,/tabindex="0"/);
assert.match(get("author-summary-table").innerHTML,/Green · \|Δ\|/);
assert.match(get("author-summary-table").innerHTML,/not historical validity/);
for(const id of ["birth-chart-key","research-chart-key"]){
 assert.match(get(id).innerHTML,/How to read the Vedic charts/);
 assert.match(get(id).innerHTML,/Sūrya · Sun/);
 assert.match(get(id).innerHTML,/Rāhu · Ascending lunar node/);
 assert.match(get(id).innerHTML,/absolute nirayaṇa longitude/);
}

assert.match(get("author-summary-table").innerHTML,/delta large/);
assert.match(get("author-summary-table").innerHTML,/Δ Ref/);
assert.match(get("author-summary-table").innerHTML,/Moonrise|moonrise/);
assert.match(get("author-summary-table").innerHTML,/Karaṇa/);
assert.match(get("author-summary-table").innerHTML,/Named lunar month/);
assert.match(get("author-summary-table").innerHTML,/Solar-relative/);
assert.match(get("author-summary-table").innerHTML,/boundary miss/);
assert.match(get("author-summary-table").innerHTML,/ViP_5,1.78/);
assert.match(get("author-summary-table").innerHTML,/SS 2.64–65/);
assert.match(get("author-summary-table").innerHTML,/01,115.028d@067_0061–0062/);
assert.match(get("author-summary-table").innerHTML,/Yugala bave; Wisdomlib vave/);
assert.ok(D.researcher_charts.authors.every(a=>a.common.length===10));
assert.equal(D.researcher_charts.authors[0].branches[0].text_gates.angular.length,5);
assert.ok(Math.abs(D.researcher_charts.authors[0].branches[0].rows[0].signed_residual-9.492146915609737)<1e-9);
assert.ok(D.researcher_charts.authors[4].branches[0].rows.every(x=>x.signed_residual===null&&x.native_minus_common_deg!==null));
for(const key of ["Bansal","Gyananand","Rajaram"]){
 get("research-chart-format").value="north";get("research-chart-format").onchange();
 assert.equal(count("author-chart-"+key,/class="blank-house"/g),12);
 const card=get("author-chart-"+key).innerHTML.split("</article>")[0];
 assert.ok(!card.includes('class="planet"')&&!card.includes('lagna-fill'));
}

get("research-calendar").value="Gregorian";get("research-calendar").onchange();
assert.match(get("author-chart-Raman").innerHTML,/41\.915/);
get("research-chart-format").value="south";get("research-chart-format").onchange();
assert.equal(count("author-chart-Raman",/class="sign /g),36);
assert.equal(count("author-chart-Rao",/class="sign /g),24);
for(const key of ["Bansal","Gyananand","Rajaram"]){
  const card=get("author-chart-"+key).innerHTML.split("</article>")[0];
  assert.equal([...card.matchAll(/class="sign /g)].length,12);
  assert.ok(!card.includes('class="graha"'));
}

assert.match(html,/id="complete-verse-doc"/);
assert.match(html,/01,115.028d@067_0062/);
assert.match(html,/GS 1.10.45/);
assert.match(html,/YV VJ 43/);
assert.match(html,/SS chapter 14/);
assert.equal(D.researcher_dates.length,4);
assert.equal(count("researcher-summary",/<tr>/g),5);
assert.deepEqual(JSON.parse(vm.runInContext('JSON.stringify(parseCSV("a,b\\r\\n1,\\\"two, three\\\"\\r\\n"))',context)),[["a","b"],["1","two, three"]]);
get("dataset").value="nominal";get("dataset").onchange();assert.equal(count("seed",/<option/g),17);
get("dataset").value="dated";get("dataset").onchange();assert.equal(count("seed",/<option/g),2);
get("seed").value="4533";get("seed").onchange();assert.match(get("south").innerHTML,/4533 BCE/);
assert.equal(count("groups-table",/<tr>/g),241);
get("tier").value="nominal_years";get("tier").onchange();assert.ok(count("groups-table",/<tr>/g)>1&&count("groups-table",/<tr>/g)<241);
get("stage-body").value="Venus";get("stage-body").onchange();assert.match(get("stage-table").innerHTML,/36\.491869/);
get("scenario").value=String(D.audit.scenarios.findIndex(x=>x.source==="Fagan"));get("scenario").onchange();
assert.match(get("scenario-info").textContent,/Sign-only/);assert.equal(count("resid-table",/<tr>/g),9);
get("text-search").value="Rohiṇī";get("text-search").oninput();assert.match(get("text-matches").textContent,/1 matching/);get("clear-text").onclick();
assert.equal(count("file-table",/<tr>/g),D.files.length+1);
get("file-search").value="native_model.py";get("file-search").oninput();assert.equal(count("file-table",/<tr>/g),2);
for(const tab of tabs){vm.runInContext('openTab('+JSON.stringify(tab.id)+')',context);assert.equal(tab.hidden,false);}
for(const f of D.files){assert.ok(fs.existsSync(path.join(root,f.path)),f.path)}
console.log("PASS: data/rendering smoke test; all tabs, 17 seeds, 2 dated charts, 240 groups, Raman/Fagan selectors, text/file filters, inventory.");

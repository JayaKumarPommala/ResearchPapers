 const fields=w=>db('fields').filter(x=>x.width===w),fmtField=v=>v===null?'No point':v.toLocaleString('en-US',{maximumFractionDigits:3})
 function fieldTable(w){
 return sheet(['Field','Measure','Centre','Value','Units','Control tail'],fields(w).map(r=>[r.field,r.metric,r.label,fmtField(r.value),r.unit,r.tail==null?'Context only':r.direction+' '+r.tail+' / '+r.blocks]))
 }
 function updateFields(){
 let w=+g('fieldWidth').value;
 set('fieldTable',fieldTable(w));set('fieldPlot',fields(w).filter(x=>x.tail!=null).sort((a,b)=>a.metric.localeCompare(b.metric)).map(r=>bar(r.label+' '+r.metric+' '+r.direction,r.tail,r.blocks)).join(''))
 }
 g('fieldWidth').onchange=updateFields;updateFields()
 set('onegaTable',sheet(['Unit','Age Ma','Δ A','Δ B','What is dated'],DB.onega.map(x=>[x.unit,x.age+' ± '+x.error,...[1972.949127,1955.885127].map(t=>(Math.abs(x.age-t)<=x.error?'!':'')+num(x.age-t)+(Math.abs(x.age-t)<=x.error?' · covers':'')),'~'+x.object])))
 let summaries=[]
 for(let family of ['Garnet','Rutile'])for(let w of [5,10,20]){
 let series=db('direct').filter(r=>r.family===family&&r.width===w)
 series.slice(0,2).forEach((r,i)=>summaries.push([family,'AB'[i],'±'+w,r.hits+'/'+r.eligible,r.covers,r.joint,r.missing_error_hits,series.slice(2).filter(y=>y.hits>=r.hits).length+'/'+(series.length-2)]))
 }
 const directTable=sheet(['Clock','Date','Myr','Central hits','Error covers','Both','Hit lacks error','Controls ≥'],summaries)
 set('directStats',directTable);set('allFields',fieldTable(10)+directTable)
 function auditUpdate(){
 const term=g('auditSearch').value.toLowerCase()
 set('auditBox',sheet(['Map feature','Combined','Garnet','Rutile','Study area','Status'],DB['search-audit'].filter(x=>[x.province,x.qualified_link,x.qualification].join(' ').toLowerCase().includes(term)).map(x=>['#'+x.id+' · '+esc(x.province),x.combined_results,x.garnet_results,x.rutile_results,esc(x.qualified_link),'~'+esc(x.qualification)])))
 }
 g('auditSearch').oninput=auditUpdate;auditUpdate()

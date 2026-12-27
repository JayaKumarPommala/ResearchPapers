(()=>{
 const g=id=>document.getElementById(id),set=(id,s)=>g(id).innerHTML=s,db=k=>DB['clean-'+k],esc=t=>String(t??'—').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
 const span=r=>r[1]+(r[1]===r[2]?'':'–'+r[2].split('.').pop()),num=n=>n==null?'—':Number(n.toFixed(3)),guide=r=>span(r)+' · '+r[3];
 const excerpts=Array.from(g('passages').querySelectorAll('.verse')).map(x=>[x.id,x.dataset.book,x.querySelector('a').textContent,x.querySelector('.sa').textContent,x.querySelector('.en').textContent,x.querySelector('small').textContent,x.querySelectorAll('a')[1].href]);
 set('fulltext',corpus.map(([id,b,n,t,k])=>{
 let r=ranges[k],isPaper=id.startsWith('paper');
 return '<div class="verse" data-book="'+b+'" id="'+id+'"><a href="#'+id+'">'+b+' '+n+'</a> · <a href="'+esc(r[4])+'">'+(isPaper?'Branch witness':'Edition')+' ↗</a><p class="sa" lang="sa">'+esc(t).replaceAll(' । ',' ।\n')+(isPaper||id==='ts-5'?'':' ॥')+'</p><p class="en translation">'+esc(english[id])+'</p><details class="en entryguide"><summary>Context · '+esc(span(r))+'</summary>'+(id===k?'':'<a href="#'+k+'">↖</a> ')+esc(r[3])+'</details></div>'
 }).join(''))
 const sheet=(titles,rows)=>'<div class="table sheet" tabindex="0"><table><thead><tr>'+titles.map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(t=>'<td'+(String(t).startsWith('§')?' lang="sa"':String(t).startsWith('~')?' class="wide"':String(t).startsWith('!')?' class="hitcell"':'')+'>'+String(t).replace(/^[§~!]/,'')+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
 const bar=(label,v,total,dark=v)=>'<div class="metricbar"><span>'+label+'</span><div class="trackx"><i style="width:'+v/total*100+'%"><b style="width:'+(v?dark/v*100:0)+'%"></b></i></div><strong>'+v+' / '+total+'</strong></div>';
 const units=db('cratons'),valid=units.filter(x=>x.width===10&&x.id>=0);
 set('coverage',['ig','det'].map(k=>['A','B'].map(l=>{let a=valid.filter(x=>x.label===l&&x[k+'_n']);return bar(l+' · '+(k==='ig'?'Igneous':'Detrital'),a.length,114,a.filter(x=>x[k+'_le']!=null).length)}).join('')).join(''))
 const cols=['Province · map group','Centre','Igneous n · εHf · rank','Detrital n · εHf · rank','P–T sites','Controls ≥ sites','Mapped reworking','Garnet names','Rutile names'];
 const lookup=new Map(db('names').map(r=>[[r.id,r.label,r.width].join(),r]));
 function named(r,k){let a=lookup.get([r.id,r.label,r.width].join());return a&&a[k+'_names']?a[k+'_overlap']+'/'+a[k+'_names']:'—'}
 const hf=(x,k)=>x[k+'_n']?x[k+'_n']+' · '+num(x[k])+' · '+(x[k+'_le']==null?'—':x[k+'_le']+'/'+x[k+'_blocks']):'0 · —';
 const matrix=rows=>sheet(cols,rows.map(x=>['#'+x.id+' · '+esc(x.province)+'<br><small>'+[x.group,x.continent].filter(Boolean).map(esc).join(' · ')+'</small>',x.label,hf(x,'ig'),hf(x,'det'),x.sites,x.site_ge+'/'+x.blocks,x.mapped_reworking??'—',named(x,'Garnet'),named(x,'Rutile')]));
 function regions(){
 let q=g('regionQ').value.trim().toLowerCase(),w=+g('regionW').value;
 let rows=units.filter(x=>x.width===w&&[x.province,x.group,x.continent].join(' ').toLowerCase().includes(q)&&(!g('sampled').checked||x.ig_n+x.det_n+x.sites));
 g('nRegions').textContent=new Set(rows.filter(x=>x.id>=0).map(x=>x.id)).size+' / 114 map features · ±'+w+' Myr';
 set('regionsTable',matrix(rows))
 }
 g('regionQ').oninput=g('regionW').onchange=g('sampled').onchange=regions;regions();set('unitsFinal',matrix(units.filter(x=>x.width===10)));
 let m=db('minerals');
 const delta=(r,l)=>(r['in'+l]?'!':'')+num(r['delta'+l])+(r['in'+l]?' · in':' · out')+(r['covers'+l]==null?' · error unknown':r['covers'+l]?' · covers':' · misses');
 let mt=sheet(['Setting and source','Clock','Ma ± quoted','Δ A','Δ B','What was measured'],m.map((r,i)=>['<a href="'+esc(r.url)+'">'+(i+1)+' · '+esc(r.region)+' ↗</a>',r.clock,r.Ma+(r.error?' ± '+r.error:' approx.'),delta(r,'A'),delta(r,'B'),'~'+esc(r.interpretation)]));
 set('minTable',mt);set('minFinal',mt)
 let X=n=>208+(2260-n)*.93,Y=i=>56+i*29;
 let svg='<svg viewBox="0 0 760 1190" role="img" aria-label="Reported mineral ages from 2260 to 1680 million years ago. Values tabulated below." font-family="system-ui" font-size="12" fill="#173d34">';
 for(let t=2250;t>=1700;t-=50)svg+='<path d="M'+X(t)+' 32v1140" stroke="#e2e7df"/><text x="'+X(t)+'" y="1186" text-anchor="middle">'+t+'</text>';
 for(let [t,l,c] of [[1972.949127,'A','#00776a'],[1955.885127,'B','#b45417']])svg+='<path d="M'+X(t)+' 28v1144" stroke="'+c+'" stroke-width="2"/><text x="'+X(t)+'" y="19" fill="'+c+'" text-anchor="middle">'+l+'</text>';
 m.forEach((r,i)=>{let y=Y(i),c=r.clock.startsWith('Rutile')?'#994315':'#183d42';
 svg+='<g><title>'+esc(r.region+' · '+r.Ma+' ± '+(r.error??'?'))+'</title><text x="4" y="'+(y+4)+'">'+(i+1)+' · '+esc(r.clock)+'</text><path stroke="'+c+'" stroke-width="2" d="M'+X(r.Ma+r.error)+' '+y+'H'+X(r.Ma-r.error)+'"/><circle cx="'+X(r.Ma)+'" cy="'+y+'" r="4" stroke="'+c+'" fill="'+(r.error?c:'white')+'"/></g>'})
 set('agePlot',svg+'</svg>')
 let met=db('metamorphism'),members=(t,w)=>db('sites').filter(x=>x.age>=t-w&&x.age<t+w);
 let stats=[],sites=[],bars='';
 for(let e of db('epochs')){
 let c=met.filter(x=>x.width===e.width),r=c.find(x=>x.age===e.age),ctrl=c.slice(2);
 let ge=k=>ctrl.filter(x=>x[k]>=r[k]).length+'/'+ctrl.length;
 stats.push([e.label,'±'+e.width,r.sites,ge('sites'),r.outside_NCC,ge('outside_NCC'),r.units,ge('units')])
 if(e.width===10){
 bars+=bar(e.label+' · all',r.sites,9)+bar(e.label+' · outside NCC',r.outside_NCC,9)
 for(let x of members(e.age,10).sort((a,b)=>b.age-a.age))sites.push([e.label,esc(x.site),x.age,num(x.age-e.age),x.stage,x.C,x.GPa,esc(x.polygon),esc(x.cite)])
 }}
 set('metBars',bars+'<small>Bars are scaled to nine localities, the larger primary count. NCC denotes North China Craton.</small>');
 let tab=sheet(['Centre','Myr','Sites','Blocks ≥','Outside NCC','Blocks ≥','Unique polygons','Blocks ≥'],stats);
 set('metTable',tab)
 let st=sheet(['Centre','Locality','Ma','Δ Myr','Stage','°C','GPa','Map feature','Study'],sites);
 set('siteTable',st);set('sitesFinal',st)
 set('finalstats','<h3>Independent windows · DS24 excluded</h3>'+sheet(['Date','Myr','Low Lu and Lu/Dy','Controls ≥','Detrital εHf','Controls ≤','Igneous εHf','Controls ≤'],db('epochs').map(e=>{
 let rank=k=>{let a=db('ranks').find(r=>r.label===e.label&&r.width===e.width&&r.metric===k);return (k==='dual'?a.at_least:a.at_most)+'/'+a.controls}
 return [e.label+' · '+e.age,'±'+e.width,e.hits+'/'+e.n,rank('dual'),num(e.sample),rank('sample'),num(e.ign),rank('ign')]
 }))+tab+'<p>Local ranks count equally wide controls with a median at or below the target. P–T ranks count blocks with at least as many site records. Missing ranks indicate sparse coverage. See <a href="#cratons">methods</a>.</p>')
 const occ=db('occurrences'),occStats=[],oBlocks=db('occurrence-blocks');
 let ob='';
 for(let family of ['Garnet','Rutile']){
 let d=occ.filter(x=>x.family===family),count=xs=>new Set(xs.map(x=>x.mindat_id)).size;
 for(let l of ['A','B'])ob+=bar(l+' · '+family,count(d.filter(x=>x[l])),count(d),count(d.filter(x=>x.both)))
 for(let w of [5,10,20]){
 let a=oBlocks.filter(x=>x.family===family&&x.width===w);
 for(let [j,x] of a.slice(0,2).entries()){
 let ge=k=>a.slice(2).filter(r=>r[k]>=x[k]).length+'/'+(a.length-2);
 occStats.push([family,'AB'[j],'±'+w,x.sites,ge('sites'),x.covers,x.contained,ge('contained')])
 }}}
 set('localBars',ob);set('localStats',sheet(['Family','Centre','Myr','Intersects','Controls ≥','Covers centre','Fully inside','Controls ≥ inside'],occStats));
 set('occFinal',sheet(['Family','Species','Mindat ID','Locality','Age code','Range Ma','Intersects A','Intersects B','Both centres'],occ.map(x=>[x.family,x.mineral_name,x.mindat_id,'~'+esc(x.locality_longname),x.age_type,x.lo+'–'+x.hi,...[x.A,x.B,x.both].map(a=>a?'Yes':'—')])));
 /*FIELD_TABLES*/
 const register=corpus.map(([id,b,n,t,k])=>[id,b,n,t,english[id],guide(ranges[k]),ranges[k][4]]).concat(excerpts);
 set('textsFinal',sheet(['Order','Source','Passage','Sanskrit or extract','English translation','Reading notes','Source link'],register.map(([id,b,n,t,en,note,url],i)=>[i+1,b,'<a href="#'+id+'">'+esc(n)+'</a>','§'+esc(t),'~'+esc(en),'~'+esc(note),'<a href="'+esc(url)+'">Witness ↗</a>'])))
})();

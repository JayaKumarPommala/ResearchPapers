function openStudy(page,anchor){
 const key=page.id,host=page.querySelector('.mount'),book=books[key],folder=Object.keys(routes).find(k=>routes[k]===key);
 page.querySelectorAll('.subbar a').forEach(a=>{if(a.hash===location.hash)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});
 const f=document.createElement('iframe');
 f.title=topics.find(x=>x.dataset.section===key).textContent;
 f.style.height='400px';
 const local=/^[a-zA-Z0-9_-]+$/.test(anchor)?'#'+anchor:'';
 const base=new URL(folder+'/',location.href);
 f.onload=()=>{
   const w=f.contentWindow,d=f.contentDocument;
   if(!d.body||!d.querySelector('main'))return;
   const resize=()=>{if(page.hidden||!f.isConnected)return;let h=Math.ceil(d.body.getBoundingClientRect().height)+3;if(h>20&&Math.abs(f.offsetHeight-h)>1)f.style.height=h+'px'};
   new w.ResizeObserver(resize).observe(d.body);resize();
   d.addEventListener('click',e=>{
     const a=e.target.closest('a[href]');if(!a)return;
     const href=a.getAttribute('href'),url=new URL(href,base);
     const root=new URL('./',location.href);
     let dest=null;
     if(href.startsWith('#'))dest=key+'-'+href.slice(1);
     else if(url.href.startsWith(root.href)){
       const rel=url.pathname.slice(root.pathname.length).replace(/index\.html$/,'').replace(/\/$/,'');
       if(!rel)dest=url.hash.slice(1)||'overview';
       else if(routes[rel])dest=routes[rel]+(url.hash?'-'+url.hash.slice(1):'');
     }
     if(dest!==null){e.preventDefault();e.stopPropagation();if(location.hash==='#'+dest)route();else location.hash=dest}
     else if(!a.hasAttribute('download')){a.target='_blank';a.rel='noopener'}
   },true);
   if(local)requestAnimationFrame(()=>requestAnimationFrame(()=>{
      if(page.hidden||!f.isConnected)return;
      const t=d.getElementById(anchor)||d.getElementById('reader');
      if(t){w.scrollTo(0,0);window.scrollBy(0,f.getBoundingClientRect().top+t.getBoundingClientRect().top-77)}
   }));
 };
 f.srcdoc=book.replace('<meta charset=', '<base href="'+base.href+'"><script>window.atlasHash='+JSON.stringify(local)+'<\/script><meta charset=');
 host.replaceChildren(f);
}
function drawMagnitude(label,value,max,split=false){
 const pct=Math.abs(value)*100/max/(split?2:1),x=split?(value<0?50-pct:50):0;
 return '<div class="tval"><span>'+label+'</span><b>'+value.toFixed(2)+(split?' km':'%')+'</b></div><div class="tmeter '+(split?'mid':'')+'"><i style="left:'+x+'%;width:'+pct+'%;background:'+(value<0?'#a75c32':'#157063')+'"></i></div>'
}
heat.thermal.forEach((r,i)=>el('thermoCase').add(new Option(r[0]+' · '+r[1]+' K',i)));
el('thermoCase').value=5;
el('thermoCase').onchange=()=>{const r=heat.thermal[el('thermoCase').value];el('thermoPlot').innerHTML=drawMagnitude('One yojana',100,110)+drawMagnitude(r[4].toFixed(3)+' km equivalent',r[5],110)};
el('thermoCase').onchange();
el('stagePlot').innerHTML=heat.stages.map(r=>drawMagnitude(r[0],r[1],110,true)).join('');
// Figure 1 is a boundary condition. Figures 2 and 3 are comparisons only.
function tsuPlot(){
 const choices=[
 [[5,'Figure 2'],[9,'−2.6 MPa/K'],[13,'−2.9 MPa/K']],
 [[3,'Upper'],[4,'Lower'],[5,'Whole']],
 [[1,'Upper K'],[2,'Lower K']],
 [[6,'Figure 3'],[10,'−2.6 MPa/K'],[14,'−2.9 MPa/K']],
 [[5,'Figure 2'],[15,'Zero slope'],[16,'Fixed split'],[17,'Fixed pressure']]
 ];
 const view=el('tsuView').selectedIndex,series=choices[view],color=['#124e51','#b34c1c','#55409a','#417c2c'];
 const [lo,hi,unit]=[[0,35,'km'],[-5,25,'km'],[1500,2750,'K'],[5,10,'%'],[0,35,'km']][view];
 const x=t=>60+(4.5-t)*145,y=v=>260-(v-lo)*230/(hi-lo),row=tsuRows[Number(el('tsuAge').value)];
 let svg='<svg viewBox="0 0 740 315" role="img" aria-label="Time series, ancient Earth to present. Values below." style="width:100%;height:auto;min-width:510px;font-size:14px">';
 svg+='<rect x="'+x(3.3)+'" y="30" width="72.5" height="230" fill="#f7e7cc"/>';
 for(let i=0;i<=5;i++){let v=lo+i*(hi-lo)/5;svg+='<path stroke="#ccd6d0" d="M60 '+y(v)+' H713"/><text x="53" y="'+(y(v)+5)+'" text-anchor="end">'+v+'</text>'}
 for(let t=0;t<=4.5;t+=.5)svg+='<text text-anchor="middle" x="'+x(t)+'" y="282">'+t+'</text>';
 svg+='<text x="24" y="20">'+unit+'</text><text x="390" y="307" text-anchor="middle">Billions of years before present</text>';
 series.forEach(([k],i)=>{svg+='<polyline fill="none" stroke="'+color[i]+'" stroke-width="3" '+(i===2?'stroke-dasharray="6 5"':'')+' points="'+tsuRows.filter(a=>a[k]!=='').map(a=>x(a[0])+','+y(a[k])).join(' ')+'"/>'});
 svg+='<path stroke="#28362c" stroke-dasharray="3 3" d="M'+x(row[0])+' 30 V260"/>';
 series.forEach(([k],i)=>{if(row[k]!=='')svg+='<circle cx="'+x(row[0])+'" cy="'+y(row[k])+'" r="4" fill="'+color[i]+'"/>'});
 el('tsuChart').style.overflowX='auto';el('tsuChart').innerHTML=svg+'</svg>';
 el('tsuLegend').innerHTML=series.map(([k,n],i)=>'<b style="color:'+color[i]+'">● '+n+'</b>').join('');
 el('tsuDetail').textContent=row[0]+' Ga　·　'+series.map(([k,n])=>n+' '+(row[k]===''?'unavailable':row[k].toFixed(unit==='K'?0:2)+' '+unit)).join('　·　');
}
el('tsuView').onchange=el('tsuAge').oninput=tsuPlot;tsuPlot()
function locateEvent(){
 const ageGa=Number(el('oldEvent').value),A=1.972949127,step=4.32;
 const i=ageGa<A?0:1+Math.floor((ageGa-A)/step);
 const label=['Current daytime','Previous night','Previous daytime','Earlier night','Earlier daytime'][i];
 el('eventResult').textContent=label+' · '+(A+i*step-ageGa).toFixed(5)+' billion years into this interval. '+(i?'The interval ends '+(ageGa-A-(i-1)*step).toFixed(5)+' billion years after this marker.':'The interval continues today.');
}
el('oldEvent').onchange=locateEvent;locateEvent()

{
 const choice=el('boundChoice'), rows=JSON.parse(el('boundData').textContent);
 function describeBoundary(){
  const [,old,young,inside,near,land,sea]=rows[Number(choice.value)];
  const time=old===young?old+' Ma':old+' to '+young+' Ma';
  const result=inside?'Map inside this interval. ':near?'No map at this boundary or inside this interval. Nearest to midpoint, for context only. ':'Outside the 0–520 Ma map series.';
  el('boundReport').textContent=time+' · '+result+(near?Number(near)+' Ma · '+land+' million km² exposed and '+sea+' million km² flooded.':'');
 }
 choice.value=String(rows.findIndex(r=>r[3]));choice.onchange=describeBoundary;describeBoundary();
}

{
 const query=el('baffinFind'),hits=el('baffinHits'),records=[...el('baffinGrid').tBodies[0].rows];
 function filterBaffin(){
  let shown=0;
  for(const row of records){
   const fields=[...row.cells].map(c=>c.textContent);
   const visible=fields.slice(0,4).join(' ').toLowerCase().includes(query.value.trim().toLowerCase())&&(!hits.checked||[4,5,7].some(i=>Number(fields[i])>0));
   row.hidden=!visible;
   if(visible)shown++;
  }
  el('baffinCount').textContent=shown+' of '+records.length+' rows · 114 mapped polygons and 3 location checks';
 }
 query.oninput=hits.onchange=filterBaffin;filterBaffin();
}

{
 const q=el('victorFilter'),only=el('victorOnly'),rows=[...el('victorGrid').tBodies[0].rows];
 function updateVictor(){
  let n=0;
  for(const row of rows){
   const cells=[...row.cells].map(x=>x.textContent);
   row.hidden=(!cells.slice(0,4).join(' ').toLowerCase().includes(q.value.toLowerCase().trim())||(only.checked&&!cells.slice(5).some(x=>Number(x)>0)));
   if(!row.hidden)n++;
  }
  el('victorCount').textContent=n+' of '+rows.length+' rows · 114 mapped polygons and 3 location checks';
 }
 q.oninput=only.onchange=updateVictor;updateVictor();
}

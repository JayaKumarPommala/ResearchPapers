const el=id=>document.getElementById(id),all=(s,root=document)=>[...root.querySelectorAll(s)],norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const shell=el('shell'),topics=all('[data-section]'),sections=all('main>section'),toggle=(btn,on)=>{btn.setAttribute('aria-expanded',on);el(btn.getAttribute('aria-controls')).hidden=!on};
function mobile(on){shell.classList.toggle('open',on);el('menu-toggle').setAttribute('aria-expanded',on)}
function saved(name,fallback){try{return localStorage.getItem('varaha.'+name)??fallback}catch{return fallback}}
function save(name,value){try{localStorage.setItem('varaha.'+name,value)}catch{}}
function compact(on){shell.classList.toggle('compact',on);el('hide').title=on?'Show navigation':'Hide navigation';el('hide').setAttribute('aria-label',el('hide').title);el('hide').setAttribute('aria-expanded',!on);save('compact',on)}
compact(saved('compact','false')==='true');el('hide').onclick=()=>compact(!shell.classList.contains('compact'));
el('menu-toggle').onclick=()=>mobile(!shell.classList.contains('open'));
document.addEventListener('keydown',e=>{if(e.key==='Escape'){mobile(false);if(innerWidth<=820)el('menu-toggle').focus()}});
all('.group,.child').forEach(b=>b.onclick=()=>{let on=b.getAttribute('aria-expanded')!=='true';all(b.classList.contains('group')?'.group,.child':'.child').forEach(x=>toggle(x,false));toggle(b,on)});
el('nav-search').oninput=e=>{const q=norm(e.target.value.trim());let first=null;all('.groupbox').forEach(g=>{let visible=false;all('.entry',g).forEach(item=>{item.hidden=!norm(g.querySelector('button').textContent+' '+item.textContent+' '+item.dataset.key).includes(q);if(!item.hidden){visible=true;first??=g}});g.hidden=!visible;toggle(g.querySelector('.group'),!!q&&first===g);all('.child',g).forEach(b=>toggle(b,false))});el('notice').hidden=!!first};
function progress(){let max=document.documentElement.scrollHeight-innerHeight;el('progress').style.width=(max>0?100*Math.max(0,Math.min(1,scrollY/max)):0)+'%'}
addEventListener('scroll',progress,{passive:true});addEventListener('resize',progress);
function route(){
let target=el(location.hash.slice(1)),page=target?.closest('section')||el('overview');
sections.forEach(s=>s.hidden=s!==page);
let i=topics.findIndex(x=>x.dataset.section===page.id),link=topics[i];
all('nav a').forEach(a=>{a.removeAttribute('aria-current');if(a===link||a.hash===location.hash)a.setAttribute('aria-current',a===link?'page':'location')});
el('active').textContent=link.dataset.group+' / '+link.textContent;document.title=link.textContent+' | Varāha Research Atlas';
for(const [id,d] of [['prev',-1],['next',1]]){let item=topics[i+d],a=el(id);a.hidden=!item;if(item){a.href=item.hash;a.textContent=(d<0?'← ':'Next · ')+item.textContent}}
mobile(false);
if(target?.classList.contains('verse')){el('query').value='';el('source').value='';filterVerses()}
if(target?.closest('details'))target.closest('details').open=true;
requestAnimationFrame(()=>{if(target&&target!==page)target.scrollIntoView({block:'start'});else window.scrollTo(0,0);progress()})
}
addEventListener('hashchange',route);document.addEventListener('click',e=>{let a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash){e.preventDefault();route()}});
all('table').forEach(t=>{if(!t.closest('.table')){let w=document.createElement('div');w.className='table';t.before(w);w.append(t)}let w=t.closest('.table');w.tabIndex=0;w.setAttribute('role','region');w.setAttribute('aria-label','Scrollable research table')});
const green='#15654f',rust='#ae5426';
function bars(id,values,max){el(id).innerHTML=values.map(([title,val,label,color])=>'<div class="graphline"><span>'+title+'</span><i><b style="background:'+color+';width:'+100*val/max+'%"></b></i><span>'+label+'</span></div>').join('')}
bars('removal',[['A · all',6/62,'9.7%',green],['A · omit',1/55,'1.8%',green],['B · all',10/65,'15.4%',rust],['B · omit',5/58,'8.6%',rust]],.20);
const prop=m=>['negative','dual','balanced','strict','soft'].includes(m),fmt=(x,m)=>x==null?'—':prop(m)?(100*x).toFixed(1)+'%':x.toFixed(2);
function svg(id,title,body,height){el(id).innerHTML='<div class="chart"><svg role="img" aria-label="'+title+'" viewBox="0 0 780 '+height+'"><title>'+title+'</title>'+body+'</svg></div>'}
function txt(x,y,text,anchor='middle',fill='#425c50'){return '<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" fill="'+fill+'">'+text+'</text>'}
function line(x,y,X,Y,c,d=''){return '<line x1="'+x+'" y1="'+y+'" x2="'+X+'" y2="'+Y+'" stroke="'+c+'" stroke-dasharray="'+d+'"/>'}
function dot(x,y,c,r=4){return '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>'}
function graph(id,m){
let d=id==='profile'?DB['clean-profile']:DB.profile,vs=d.map(r=>r[m]),lo=Math.min(...vs,0),hi=Math.max(...vs,0),X=a=>76+(2500-a)*.94,Y=n=>220-168*(n-lo)/(hi-lo),s='';
for(let j=0;j<=4;j++){let v=lo+j*(hi-lo)/4;s+=line(76,Y(v),734,Y(v),'#dce5df')+txt(65,Y(v)+5,fmt(v,m),'end')}
for(let a=2500;a>=1800;a-=100)s+=txt(X(a),245,a);
s+=txt(405,268,'Million years ago · older to younger');
for(let [a,l,c,k] of [[1972.949127,'A',green,-8],[1955.885127,'B',rust,8]])s+=line(X(a),35,X(a),220,c,'5 3')+txt(X(a)+k,25,l,'middle',c);
s+='<polyline points="'+d.map(v=>X(v.age)+','+Y(v[m])).join(' ')+'" fill="none" stroke="#327161" stroke-width="2"/>';
d.forEach((v,i)=>s+=dot(X(v.age),Y(v[m]),id==='profile'&&i===+el('band').value?rust:green,id==='profile'&&i===+el('band').value?7:3));
svg(id,'20 Myr profile · '+m,s,276)}
function compare(){
let m=el('measure').value,w=+el('window').value,rs=DB['clean-ranks'].filter(v=>v.width===w&&v.metric===m),low=['det','sample','ign','ratio','lu'].includes(m);
let values=DB['clean-blocks'].filter(v=>v.width===w&&v[m]!==null).map(v=>v[m]).sort((a,b)=>a-b),total=[...values,...rs.map(r=>r.value)],min=Math.min(...total),max=Math.max(...total),X=n=>45+685*(n-min)/(max-min);
el('comparison').innerHTML='<div class="grid2">'+rs.map(r=>'<article><strong>'+r.label+' · '+fmt(r.value,m)+'</strong><br>'+(low?r.at_most:r.at_least)+' / '+r.controls+' controls as '+(low?'low':'high')+'</article>').join('')+'</div>';
let s=line(45,64,730,64,'#a4b7af');values.forEach((v,i)=>s+=dot(X(v),64+(i%3-1)*8,'#859e95'));
rs.forEach((v,i)=>{let x=X(v.value),c=i?rust:green;s+=line(x,28,x,88,c)+txt(x,i?110:20,v.label,'middle',c)+dot(x,64,c,6)});
s+=txt(45,133,fmt(min,m),'start')+txt(730,133,fmt(max,m),'end')+txt(390,133,'Control median '+fmt(rs[0].median,m));svg('strip','Target positions among unrelated time blocks',s,150);
inspect()}
function inspect(){let m=el('measure').value,r=DB['clean-profile'][el('band').value];graph('profile',m);el('inspect').textContent=(r.age+10)+'–'+(r.age-10)+' Ma · '+fmt(r[m],m)+' · '+r.n+' trace analyses · '+r.sample_n+' detrital samples · '+r.ign_n+' igneous analyses'}
el('measure').onchange=el('window').onchange=compare;el('band').oninput=inspect;
graph('hfplot','sample');graph('rootplot','dual');compare();
function filterVerses(){let q=norm(el('query').value),src=el('source').value,n=0;
all('.verse').forEach(v=>{v.hidden=!!(src&&v.dataset.book!==src)||!norm(v.textContent).includes(q);if(!v.hidden)n++});el('count').textContent=n+' of '+all('.verse').length+' passages';progress()}
el('query').oninput=el('source').onchange=filterVerses;
function reading(){let mode=el('mode').value,size=el('size').value;el('passages').className=mode;el('passages').style.setProperty('--size',size+'px');save('mode',mode);save('size',size);progress()}
el('mode').value=saved('mode','parallel');el('size').value=saved('size','23');el('mode').onchange=el('size').oninput=reading;reading();filterVerses();
el('jump').onchange=e=>{if(e.target.value){location.hash=e.target.value;e.target.value=''}};
function showTable(){const k=el('dataset').value,rows=DB[k],cols=Object.keys(rows[0]);el('download').href='data/'+k+'.csv';el('preview').innerHTML='<table><thead><tr>'+cols.map(c=>'<th>'+c+'</th>').join('')+'</tr></thead><tbody>'+rows.slice(0,100).map(r=>'<tr>'+cols.map(c=>'<td>'+(r[c]??'—')+'</td>').join('')+'</tr>').join('')+'</tbody></table>';el('total').textContent='Showing '+Math.min(rows.length,100)+' of '+rows.length+' records'}
el('load').onclick=el('dataset').onchange=showTable;showTable();route();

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

(()=>{
 const number=/^(?:[±+−–-]?\s*[<>≤≥≈~]?\s*\d[\d,.]*(?:\s*[–−—/±:+×-]\s*[\d,.]+)?\s*(?:%|‰|Ma|Ga|Myr|Gyr|km|km²|km³|m|mm|K|ppm|°|yr)?|—|–|n\/a)$/i;
 function paint(t){
  if(t.closest('#oformula')||!t.rows.length)return;
  let box=t.parentElement;
  if(!box.matches('.scroll,.table,.readbox')||box.children.length!==1){
   box=document.createElement('div');t.before(box);box.append(t)
  }
  box.classList.add('readbox');box.tabIndex=0;
  t.classList.add('readgrid');
  const [head,...rows]=Array.from(t.rows),names=Array.from(head.cells,c=>c.textContent.trim());
  if(!rows.length)return;
  const simple=head.querySelector('th')&&rows.every(r=>r.cells.length===names.length)&&!t.querySelector('[colspan],[rowspan]');
  if(!simple)return;
  let prose=0;
  names.forEach((name,i)=>{
   const cells=rows.map(r=>r.cells[i]),values=cells.map(x=>x.textContent.trim()).filter(Boolean);
   const quant=values.length&&values.filter(v=>number.test(v)).length/values.length>=.8;
   const avg=values.reduce((s,v)=>s+v.length,0)/Math.max(1,values.length);
   const size=avg>70?'15em':avg>32?'12em':avg>16?'9em':'6.4em';
   if(!quant&&avg>32)prose++;
   for(const c of [head.cells[i],...cells]){
    c.classList.toggle('quantity',!!quant);c.classList.toggle('phrase',!quant&&avg>10);
    if(!quant)c.style.setProperty('--cell-size',size)
   }
  });
  const flow=!!prose&&names.length<=5&&rows.length<90&&!t.querySelector('input,button');
  t.classList.toggle('flow',flow);
  if(flow)rows.forEach(r=>Array.from(r.cells).forEach((c,i)=>c.dataset.label=names[i]));
  if(!box.hasAttribute('aria-label'))box.setAttribute('aria-label',names.slice(0,3).join(' · '))
 }
 document.querySelectorAll('table').forEach(paint);
 new MutationObserver(ms=>{
  const tables=new Set();
  for(const m of ms){
   const t=m.target.closest?.('table');if(t)tables.add(t);
   for(const el of m.addedNodes)if(el.nodeType===1){
    if(el.matches('table'))tables.add(el);else el.querySelectorAll('table').forEach(x=>tables.add(x))
   }
  }
  for(const t of tables)if(t.isConnected)paint(t)
 }).observe(document.body,{childList:true,subtree:true})
})();

let width=10;
const $=id=>document.getElementById(id);
function paint(){
const m=$('metric').value,low=m==='hafnium',rows=data.filter(r=>r.metric===m&&r.halfwidth===width);
$('bars').innerHTML=rows.map((r,i)=>{const n=r[low?'at_most':'at_least'],percent=100*n/r.controls;return '<div class="row"><span>'+['A','B'][i]+' · '+r.value.toLocaleString('en-US',{maximumFractionDigits:2})+'</span><i><b style="width:'+percent+'%"></b></i><span>'+n+' / '+r.controls+'</span></div>'}).join('');
$('sensitivity').textContent='Bars show the share of unrelated dates with values '+(low?'as low or lower':'as high or higher')+'. Shorter bars mean fewer comparable dates.';
$('caption').textContent=({height:'Model elevation in km. Extreme terrain can be dominated by a few locations.',cell95:'95th percentile of median elevation by present-day 5° cell, in km.',crust:'Median predicted thickness in km. The terrain model also uses crustal thickness.',positive:'Fraction from 0 to 1. Sample locations do not measure global land area.',samples:'Unique igneous sample identifiers with a dated grain in the window.',detrital:'Unique samples containing a detrital grain of this age. Sediment deposition can be later.',hafnium:'Median initial εHf of detrital grains. Low values may reflect older crustal sources.',sediment:'Mean of North American preserved sediment volume bins with midpoints inside the window.'})[m];
document.querySelectorAll('[data-w]').forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.w)===width))}
$('metric').onchange=paint;document.querySelectorAll('[data-w]').forEach(b=>b.onclick=()=>{width=Number(b.dataset.w);paint()});paint();

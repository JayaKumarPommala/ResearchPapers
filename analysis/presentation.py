"""Format display mathematics in the generated reader. Keep source studies immutable."""
from pathlib import Path
import re
css=Path('analysis/reader.css').read_text()
js=Path('analysis/tables.js').read_text()
def frac(a,b):
 return f'<span class="quotient"><span>{a}</span><span>{b}</span></span>'
def equations(body):
 pairs=[
 ('R<sub>zircon</sub>(t)','R<sub>CHUR</sub>(t)'),('¹⁷⁶Hf','¹⁷⁷Hf'),('Lu','Dy'),('0.0254','0.254'),
 ('t + w − ageᵢ','σᵢ'),('t − w − ageᵢ','σᵢ'),('Σ(wᵢ × indicatorᵢ)','Σwᵢ'),('1296','T<sub>climate,kyr</sub>'),('Σ(bg)','Σb'),('1296','p'),
 ('pore volume','bulk volume'),('H₂','H₁'),('(1 − φ₁)','(1 − φ₂)'),('2R','1,050'),('4π[(R + y)³ − R³]','3'),('ΔV','T'),('y','T'),('y','D'),('V','D'),('2z','2,891'),('4π(1,221.5 km)³','3')]
 for a,b in pairs:body=body.replace(a+' / '+b,frac(a,b))
 for a,b in [('1','D'),('z','λ'),('h','λ'),('ρ₁','ρ₂'),('ρ₂','ρ₁'),('2(ρ₂ − ρ₁)','(ρ₂ + ρ₁)'),('2c','(2 − c)'),('4π[r³ − (r − d)³]','3'),('3V','(4πf)'),('3|ΔV|','(4π)'),('ρ<sub>solid</sub>','ρ<sub>liquid</sub>')]:
  body=body.replace(a+'/'+b,frac(a,b))
 body=body.replace('2 × 6,371.0084 ÷ 1,050',frac('2 × 6,371.0084','1,050')).replace('Y ÷ D',frac('Y','D'))
 body=body.replace('　·　','<br>').replace('At burial depth z, φ(z)','φ(z)').replace('with r = R − depth','with r = R − depth')
 if '⇌' in body: return '<div class="chemistry">'+body.replace(' ⇌ ',' <wbr>⇌ ').replace(' + ',' +<wbr> ')+'</div>'
 lines=[];notes=[]
 for line in body.split('<br>'):
  if line.startswith('Primary screen') or line.startswith('Stricter comparison'):
   notes.append(line);continue
  m=re.match(r'^(.*?) *(=|≈) (.*)$',line)
  if not m: raise ValueError(line)
  l,op,r=m.groups()
  r=r.replace(' = ',' <wbr>= ').replace(' − Φ',' <wbr>− Φ')
  lines.append(f'<div class="identity"><span>{l}</span><span>{op}</span><span>{r}</span></div>')
 return '<div class="mathzone"><div class="aligned">' + ''.join(lines)+'</div>'+''.join('<p>'+x+'</p>' for x in notes)+'</div>'
def format_reader(s):
 s=re.sub(r'<div class="?(?:eq|math)"?>(.*?)</div>',lambda m:equations(m[1]),s,flags=re.S)
 s=re.sub(r'<p>((?:α\(z\)|V<sub>solid</sub>) = .*?)</p>',lambda m:equations(m[1]),s)
 for original,display in [
 ('For each interval ΔV = 4π[(R + h₂)³ − (R + h₁)³]/3. M means million.', 'For each interval,</p>'+equations('ΔV = '+frac('4π[(R + h₂)³ − (R + h₁)³]','3'))+'<p>M means million.'),
 ('At fixed pressure α = (1/V)(∂V/∂T). A shell','At fixed pressure,</p>'+equations('α = '+frac('1','V')+' × '+frac('∂V','∂T'))+'<p>A shell'),
 ('T ≈ 1,500 + (199 − y) × 500/70.5 K','T ≈ 1,500 + (199 − y) × '+frac('500','70.5')+' K'),
 ('area = R² Δlongitude × (sin north − sin south) with angles in radians.', 'use angles in radians.</p>'+equations('Area = R² Δlongitude × (sin north − sin south)')+'<p>'),
 ('405 × 0.089 / 3.3',frac('405 × 0.089','3.3')),('96.2 / 8.9',frac('96.2','8.9')),('1296 / 10.9',frac('1296','10.9'))]:
  s=s.replace(original,display)
 if '</head>' not in s:
  return s.replace('</style>','</style><style>'+css+'</style>',1).replace('</html>','<script>'+js+'</script></html>',1)
 return s.replace('</head>' ,'<style>'+css+'</style></head>',1).replace('</body>','<script>'+js+'</script></body>',1)

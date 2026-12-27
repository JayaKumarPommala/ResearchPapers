from pathlib import Path
import csv
from html import escape

base=Path(__file__).resolve().parent
def read(name):
    with (base/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))

def tr(*fields,median=False):
    tag='<tr class="middle">' if median else '<tr>'
    return tag+''.join(f'<td>{x}</td>' for x in fields)+'</tr>'

samples=read('samples')
tables=''
for label,group in [('2,017',samples[27:]),('1,950',samples[:27])]:
    assert len(group)==int(group[-1]['rank']) and sum(x['median_row']=='True' for x in group)==1
    tables+=f'<details open><summary>{label} Ma · {len(group)} measurements</summary><div class="ledger scroll"><table><thead><tr>'
    tables+=''.join(f'<th>{x}</th>' for x in ['Rank','Wang cell','Age Ma','Sample ID','Basin','Δ′¹⁷O (‰)','Source row'])+'</tr></thead><tbody>'
    for x in group:
        mid=x['median_row']=='True'
        tables+=tr(x['rank'],x['cell'],x['age_Ma'],escape(x['sample_id'] or 'Unverified'),escape(x['basin']),f"{float(x['delta17_used']):.8f}".replace('-','−'),escape(x['cross_reference'] or x['source']),median=mid)
    tables+='</tbody></table></div></details>'

tests=''
for x in read('windows'):
    tests+=tr(x['label'],'±'+x['half_width']+' Myr',f"[{x['lower']}, {x['upper_exclusive']})",x['bins'],x['analyses'],x['frozen_mean'].replace('-','−')+'‰' if x['frozen_mean'] else 'No data',x['control_coverage']+' / '+x['controls'])

def hit(x,key):
    w=x[key+'_min_window_Myr']
    return ('±'+w+' Myr' if w else '—')+(' · Within error' if x[key+'_within_error']=='True' else '')

basins=''
for x in read('basins'):
    error=x['reported_plus_minus_Myr']
    basins+=tr(f'<a href="{escape(x["url"])}">{escape(x["region"])}</a>',x['age_Ma']+(' ± '+error if error else ''),hit(x,'A'),hit(x,'B'),escape(x['note']))
html=(base/'sections.html').read_text().replace('SAMPLE_TABLES',tables).replace('TEST_TABLE',tests).replace('BASIN_TABLE',basins)

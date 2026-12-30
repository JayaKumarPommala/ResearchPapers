"""Refresh the context review from its CSVs. Run after editing notes or classifications."""
import csv,json,re
from pathlib import Path
HOME=Path(__file__).resolve().parent
PAGE=HOME.parent/'index.html'
def read(name):
    with (HOME/name).open(encoding='utf8') as fp:
        return list(csv.DictReader(fp))
def payload(page,name):
    return json.loads(re.search('id="'+name+'">(.*?)</script>',page)[1])
def compile_review(page):
    old=payload(page,'review-data')
    layers,types=old['layers'],old['types']
    catalog=payload(page,'corpus-data')
    units=payload(page,'data')
    by_id=dict(zip(catalog['ids'],catalog['items'],strict=True))
    valid_numbers={0}|{int(u['id'][6:]) for u in units}
    items=read('review.csv')+read('presentation.csv')
    for key in layers:
        if len(key)>1:items+=read('review-'+key.lower()+'.csv')
    notes=[]
    rows=[]
    for x in sorted(items,key=lambda r:('EXAP'.index(r['review_id'][0]),int(r['review_id'][1:]))):
        rid=x['review_id']
        f=int(x['source_id'])
        line=int(x['head_line'])
        label,host,path,_=by_id[f]
        expected=catalog['hosts'][host]+path+('?plain=1' if path.endswith('.md') else '')+'#L'+str(line)
        if expected!=x['source'] or label!=x['edition']:raise ValueError('Check source for '+rid)
        c=x['code']
        note=[c,x['editorial_note'],int(x['reader_entry'] or 0),x['commentary_page']]
        if not note[1] or note[2] not in valid_numbers or types[c]!=x['finding']:raise ValueError(rid)
        if note[3] and not (PAGE.parent/'commentaries'/(note[3]+'.html')).is_file():raise ValueError(rid)
        if note not in notes:notes.append(note)
        mode=x['layer'] if rid[0]=='A' else rid[0]
        if mode not in layers:raise ValueError(rid)
        rows.append([rid,f,line,list(map(int,x['nearby_lines'].split())),mode,notes.index(note),x['layer']])
    return {'types':types,'layers':layers,'notes':notes,'rows':rows}
if __name__=='__main__':
    page=PAGE.read_text(encoding='utf8')
    new=compile_review(page)
    raw=json.dumps(new,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    output,count=re.subn('id="review-data">.*?</script>',lambda m:'id="review-data">'+raw+'</script>',page)
    if count!=1:raise ValueError('Missing or repeated review section')
    PAGE.write_text(output,encoding='utf8')
    print('Embedded',len(new['rows']),'rows. Check narrative counts after any change of classification.')

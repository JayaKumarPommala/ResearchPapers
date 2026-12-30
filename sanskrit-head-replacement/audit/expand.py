"""Find further wording near the head anchors already in hits.csv. Preserve the first search."""
from pathlib import Path
import csv,re,hashlib,argparse
from scan import HOME,norm
# Independent follow-up on 7,068 base or edition lines.
EXTRA = {
'join':r'samāyoj|yojy|yojay|yojayām|yujya|yojayet|samādadh|samādhā|sa[ṃn]yukt|समायोज|योज्य|युज्य|समादध|समाधा|संयुक्त',
'return':r'samānīya|sa[ṃñ]jīv|pratyujjīv|jīvasva|समानीय|स[ंञ्]+जीव|प्रत्युज्जीव|जीवस्व',
}
def expand(root):
    def table(name):
        with (HOME/name).open(encoding='utf8') as f:return list(csv.DictReader(f))
    src={x['id']:x for x in table('sources.csv')}
    for r in table('hits.csv'):
        if r['layer'] not in ('base','edition') or not r['head']:continue
        item=src[r['source_id']]
        buf=(root/item['repository']/item['path']).read_bytes()
        if hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest()!=item['blob']:raise ValueError(item['path'])
        lines=buf.decode().split('\n')
        used=set(map(int,r['head_join'].split()))
        for n in map(int,r['head'].split()):
            if n in used:continue
            hit=[]
            for j in range(n-1,max(-1,n-7),-1):
                if '<summary>' in lines[j] or '</details>' in lines[j]:break
                hit.append(j)
            for j in range(n,min(n+5,len(lines))):
                if '<summary>' in lines[j] or '</details>' in lines[j]:break
                hit.append(j)
            candidates=sorted(j+1 for j in hit if any(re.search(rx,norm(lines[j])) for rx in EXTRA.values()))
            if candidates:yield r['source_id'],n,candidates,r['layer']
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('data',type=Path)
    for a,b,c,d in expand(p.parse_args().data):print(a,b,' '.join(map(str,c)),d,sep='\t')

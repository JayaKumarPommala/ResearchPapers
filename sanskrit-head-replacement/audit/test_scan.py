"""Run in the atlas audit directory after generating hits.csv."""
import csv, json, re, unittest
from scan import HOME, RX, norm

def readcsv(name):
    with (HOME/name).open(encoding='utf8') as fp:
        return list(csv.DictReader(fp))

class CorpusTest(unittest.TestCase):
    def test_examples(self):
        for raw, keys in [
            ('तच्छिरश्च तदा नीत्वा तत्र तेऽयोजयन् ध्रुवम्', ['head','join']),
            ('tacchiraś ca', ['head']),
            ('śi<orig>̍</orig>raḥ', ['head']),
            ('यज्ञस्य हि शिरश्छिन्नं पुनस्ताभ्यां समाहितम्', ['head','rite','cut','join']),
            ('अश्विनौ', []),
            ('śiraḥ kāyena saṃdhāya',['head','join'])]:
            self.assertEqual({k for k,r in RX.items() if r.search(norm(raw))},set(keys))

    def test_review(self):
        from test_review import check
        self.assertEqual(check(),765)

    def test_inventory(self):
        sources=readcsv('sources.csv')
        hits=readcsv('hits.csv')
        self.assertEqual(len(sources),1133)
        self.assertEqual({r['id'] for r in sources},{r['source_id'] for r in hits})
        self.assertEqual(sum(x['layer']=='empty' for x in hits),10)
        for k,n in [('mbh_',18),('sushruta-saMhitA',186),('charaka-saMhitA',120),('shiva-purANam',305),('devI-bhAgavatam',333),('vAyu-purANam',111)]:
            self.assertEqual(sum(k in x['path'] for x in sources),n)
        catalog={(int(x['source_id']),x['layer']): x for x in hits}
        for key,i in [((5,'edition'),5133),((52,'edition'),1116),((77,'edition'),243),((82,'base'),545),((554,'base'),1119),((702,'base'),1891),((886,'base'),617)]:
            self.assertIn(str(i),catalog[key]['head_join'].split())
        for r in hits:
            for k in ('join','cut'):
                near={v for v in map(int,r[k].split()) for v in range(v-5,v+6)}
                self.assertEqual(set(map(int,r['head_'+k].split())),set(map(int,r['head'].split())) & near)

    def test_reader_links_and_counts(self):
        html=(HOME.parent/'index.html').read_text(encoding='utf8')
        data=json.loads(re.search('id="data">(.*?)</script>',html)[1])
        expected={}
        for row in data:
            expected[row['work']]=expected.get(row['work'],0)+len(row['full'])
        self.assertEqual(expected,{w:int(n) for w,n in re.findall(r'<tr><th scope="row">([^<]+)</th><td>([0-9]+)</td>',html)})
        self.assertEqual(list(readcsv('hits.csv')[0]),['source_id','layer','searchable_lines','head','join','cut','sage','animal','rite','head_join','head_cut'])
        md=(HOME.parent/'README.md').read_text(encoding='utf8')
        ids={int(d['id'][6:]) for d in data}
        self.assertEqual(ids,{int(n) for n in re.findall(r'^### ([0-9]+)\. ',md,re.M)})
        for a,b in re.findall(r'#compare/([0-9]+)/([0-9]+)',md):
            self.assertTrue({int(a),int(b)} <= ids)
        for entry in data:
            for v in entry['full']:
                self.assertIn('> '+v['text'].replace('\n','  \n> '),md)

    def test_commentaries(self):
        root=HOME.parent
        pages=list((root/'commentaries').glob('*.html'))
        self.assertEqual(len(pages),14)
        main=(root/'index.html').read_text(encoding='utf8')
        data=json.loads(re.search('id="data">(.*?)</script>',main)[1])
        ids={r['id'] for r in data}
        self.assertEqual(len({r['work'] for r in data if int(r['id'][6:])>=149}),16)
        for f in pages:
            page=f.read_text(encoding='utf8')
            self.assertTrue(f.with_suffix('.md').exists())
            self.assertEqual(page.count('aria-current="true"'),1)
            self.assertIn('href="commentaries/'+f.name+'"',main)
            self.assertTrue(all('href="'+p.name+'"' in page for p in pages))
            for item in re.findall(r'#reader/(entry-[0-9]+)',page):
                self.assertIn(item,ids)
            for text in re.findall(r'<blockquote[^>]*>(.*?)</blockquote>',page,re.S):
                self.assertRegex(text,'[अ-ह]')
                self.assertNotRegex(text,'[a-zA-Zāīūṛśṣ]')
        for row in data:
            for a in row.get('also',[]):
                if a['url'].startswith('commentaries/'):
                    target,_,anchor=a['url'].partition('#')
                    contents=(root/target).read_text(encoding='utf8')
                    if anchor:self.assertIn('id="'+anchor+'"',contents)

    def test_page(self):
        html=(HOME.parent/'index.html').read_text(encoding='utf8')
        def payload(name):
            return json.loads(re.search(r'id="'+name+'">(.*?)</script>',html)[1])
        cat=payload('corpus-data')
        rows=readcsv('hits.csv')
        items=cat['items']
        previously=0
        for f,item in zip(readcsv('sources.csv'),items,strict=True):
            self.assertEqual(item[2],f['path'])
            self.assertEqual(cat['hosts'][item[1]],'https://github.com/{repository}/blob/{revision}/'.format(**f))
            for part in item[3]:
                self.assertEqual([f['id'],*map(str,part)],list(rows[previously].values()))
                previously+=1
        self.assertEqual(previously,len(rows))
        data=payload('data')
        self.assertEqual(len(data),159)
        self.assertEqual(len({d['work'] for d in data}),41)
        self.assertEqual(sum(len(d['full']) for d in data),502)
        ids={int(d['id'][6:]) for d in data}
        self.assertEqual(ids,set(range(1,207))-{24, 43, 45, 52, 53, 54, 55, 61, 64, 66, 82, 85, 89, 91, 117, 118, 119, 121, 133, 134, 148, 159, 160, 163, 164, 168, 170, 171, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 188, 189, 192, 193, 194, 195, 196, 202})
        self.assertEqual(cat['ids'],[int(f['id']) for f in readcsv('sources.csv')])
        self.assertEqual(set(cat['ids']),set(range(1,1137))-{21,25,26})
        for a,b in re.findall(r'href="#compare/(\d+)/(\d+)"',html):
            self.assertTrue({int(a),int(b)} <= ids)
        for a in re.findall(r'href="#reader/entry-(\d+)"',html):
            self.assertIn(int(a),ids)
        for d in data:
            for u in d['full']:
                self.assertRegex(u['text'],'[अ-ह]')
                self.assertNotRegex(u['text'],'[a-zA-Zāīūṛśṣ]')
                self.assertRegex(u['url'],'^https?://')
            for r in d.get('related',[]):
                self.assertIn(r,ids)
            if 'comment' in d:
                self.assertTrue((HOME.parent/'commentaries'/(d['comment']+'.html')).exists())
        self.assertIn('d.full.map(v=>v.text)',html)

if __name__=='__main__':unittest.main()

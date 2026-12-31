"""Local regression tests for the Sanskrit boundaries and evidence links."""
import re
import unittest
from unittest.mock import patch
import verify_survey as survey
from full_text import readings
from corpus import ROOT, WORKS


class AlignmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spans = survey.load_spans()
        cls.records = {key:runs for w in WORKS for key,_,_,_,runs in readings(w)}

    def test_alignment_is_pinned(self):
        self.assertEqual(len(self.spans), 5221)
        for rev, pairs in survey.full.items():
            if rev in survey.EPICS:
                continue
            for key, ref, q in pairs:
                start, end = self.spans[rev, key, ref]
                self.assertEqual(len(survey.letters(q)), end-start, (rev, key, ref))

    def test_shortened_or_moved_text_fails(self):
        text = 'प्रथमः ॥ १ ॥ द्वितीयः ॥ २ ॥'
        spans = {('rev','test','1'):(0,len(survey.letters('प्रथमः')))}
        with patch.dict(survey.full, {'rev':[('test','1','प्रथमः')]}):
            self.assertEqual(survey.check_purana('rev', text, spans),1)
            for mutation in ('प्रथम', 'द्वितीयः'):
                survey.full['rev']=[('test','1',mutation)]
                with self.assertRaises(AssertionError):
                    survey.check_purana('rev', text, spans)

    def test_labels_and_speakers(self):
        def lines(key):
            return self.records[key][0]['verses']
        a,b=lines('va-ws125816')[:2]
        self.assertIn('(दुर्वासा नाम तपसो तस्य देहमकल्मषः) ॥ २७ ॥',a)
        self.assertTrue(b.startswith('तस्य चेष्टे'))
        self.assertIn('दुर्वासा',survey.source_letters(a))
        self.assertNotIn('अनुष्टुप्',survey.source_letters('( अनुष्टुप् )'))
        k=lines('ku-ws46779')
        self.assertEqual([v.rsplit(' ॥ ',1)[1] for v in k[-3:]],['३३क ॥','३३ख ॥','३४ ॥'])
        self.assertTrue(k[-2].startswith('अधर्मो मुनिशार्दूलाः'))
        a,b=lines('sk-ws67569')[:2]
        self.assertNotIn('ईश्वर उवाच',a)
        self.assertTrue(b.startswith('ईश्वर उवाच'))
        self.assertTrue(lines('bv-ws117454')[0].startswith('तत्तेजो'))

    def test_reading_inventory(self):
        page=(ROOT/'audit.md').read_text(encoding='utf-8').split('## Corrections')[0]
        links=re.findall(r'\(sanskrit/(\w+).md#read-([a-z0-9-]+)\)',page)
        self.assertEqual(len(set(links)),32)
        for w,k in links:
            self.assertTrue(k.startswith(w+'-') and k in self.records,k)
        self.assertEqual(len(self.records['sk-ws68615'][0]['verses']),93)
        self.assertEqual(len(self.records['mb-iravan'][0]['verses']),86)


if __name__ == '__main__':
    unittest.main()

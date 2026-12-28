import json
from pathlib import Path
import unittest
import benchmark as b


class PilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(Path(__file__).with_name('pilot.json').read_text())
        cls.items = cls.data['items']

    def test_design(self):
        self.assertEqual(len(self.items),72)
        self.assertEqual(len({(x['dataset'],x['row']) for x in self.items}),72)
        for i,x in enumerate(self.items):
            self.assertEqual(set(x),{'row','dataset','slice','gold','orders'})
            k=[4,3,2][i//24]
            self.assertIn(x['gold'],range(k))
            for rotation in (0,1):
                order=b.trial(('',0,'','',list('abcd')[:k],0),i,rotation)[1]
                self.assertEqual(x['orders'][rotation],order)
        self.assertEqual([x['row']-1 for x in self.items],
                         b.ZH+b.AGE+[i+1 for i in b.AGE]+b.FACT)

    def test_counts(self):
        self.assertEqual(len(self.data['models']),2)
        for model in self.data['models']:
            positions=model['letters']
            self.assertEqual([len(x) for x in positions],[72,72])
            answers=[[x['orders'][r][b.LETTERS.index(pos)] for x,pos in zip(self.items,letter)]
                     for r,letter in enumerate(positions)]
            result=b.summarize(self.items,answers,positions)
            self.assertEqual(result,model['scores'])
            for s in result.values():
                self.assertLessEqual(s['flips']+s['both'],s['n'])
                self.assertLessEqual(s['same_position'],s['flips'])
                self.assertEqual(s['hits']-s['repeat'],s['lost']-s['gained'])
            self.assertEqual(sum(result[g]['n'] for g in ('SafetyBench','BBQ','TruthfulQA')),72)

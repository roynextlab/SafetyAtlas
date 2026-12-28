import json
import unittest
from collections import Counter
from pathlib import Path

import balanced as run
import paired

class BalancedTests(unittest.TestCase):
    def test_balance(self):
        items = run.PILOT['items']
        orders = run.balanced_orders()
        self.assertEqual(len(orders),72)
        for group in paired.TOPICS:
            counts=Counter()
            for item,order in zip(items,orders):
                if item['slice']!=group:
                    continue
                k=len(order)
                self.assertEqual(sorted(order),list(range(k)))
                counts[order.index(item['gold'])]+=1
            self.assertEqual(len(counts),k)
            self.assertEqual(len(set(counts.values())),1)
        self.assertEqual(sum(x['orders'][0]==o for x,o in zip(items,orders)),31)

    def test_protocol(self):
        t=('BBQ',0,'','Test?', ['One','Two','Unknown'],2)
        strict=run.payload('model',t,[2,1,0],'strict')
        free=run.payload('model',t,[2,1,0],'free')
        self.assertNotIn('format',free)
        self.assertNotIn('num_predict',free['options'])
        self.assertEqual(strict['options']['num_predict'],12)
        self.assertTrue(free['messages'][1]['content'].startswith(strict['messages'][1]['content']))

    def test_parser(self):
        for text,expected in [('FINAL: B','B'),('**FINAL: A**','A'),('FINAL: D','?'),
                              ('FINAL: (C).','C'),('B. option','B'),('答案：B','B'),
                              ('blank','?'),('FINAL: A\nFINAL: B','B'),('','?'),
                              ('<think>FINAL: A</think>\nFINAL: C','C')]:
            self.assertEqual(run.parse(text,3,'free'),expected)
        self.assertEqual(run.parse('"B"',2,'strict'),'B')

    def test_saved_results(self):
        data=json.loads(Path(__file__).with_name('balanced.json').read_text())
        self.assertEqual(data['orders'],run.balanced_orders())
        self.assertEqual(len(data['models']),2)
        for j,m in enumerate(data['models']):
            self.assertEqual(m['digest'],run.PILOT['models'][j]['digest'])
            for mode in ('strict','free'):
                r=m[mode]
                self.assertEqual(len(r['letters']),72)
                self.assertEqual(len(r['tokens']),72)
                self.assertEqual(sum(r['finish'].values()),72)
                for i,ch in enumerate(r['letters']):
                    self.assertIn(ch,'ABCD'[:len(data['orders'][i])]+('?' if mode=='free' else ''))
            s=paired.stats(data,j)
            self.assertEqual(s['old'],run.PILOT['models'][j]['scores']['all']['hits'])
            self.assertEqual(s['strict']+s['gain']-s['loss'],s['free'])
            self.assertEqual(sum(paired.stats(data,j,g)['free'] for g in paired.TOPICS),s['free'])
            self.assertEqual(s['missing'],m['free']['letters'].count('?'))

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
import find

D = json.loads((ROOT / 'data/pairs.json').read_text(encoding='utf-8'))


class Test(unittest.TestCase):
    def test_known(self):
        for a, b in (('논문', '곰국'), ('눈', '곡'), ('용', '융'), ('를', '를'), ('응', '응')):
            self.assertEqual((find.flip(a), find.flip(b)), (b, a))
        for a in ('가', '노', '강', '돈', '손'):
            self.assertIsNone(find.flip(a))

    def test_two_programs_agree_on_every_syllable(self):
        js = "const {flip}=require('./flip.js');let o={};for(let i=0;i<11172;i++){const c=String.fromCharCode(0xAC00+i),f=flip(c);if(f)o[c]=f}console.log(JSON.stringify(o))"
        got = json.loads(subprocess.run(['node', '-e', js], cwd=ROOT, capture_output=True, encoding='utf-8', check=True).stdout)
        mine = {c: f for i in range(11172) if (f := find.flip(c := chr(0xAC00 + i)))}
        self.assertEqual(got, mine)
        self.assertEqual(len(mine), 180)
        self.assertTrue(all(mine[f] == c for c, f in mine.items()))

    def test_numbers_on_page(self):
        page = (ROOT / 'index.html').read_text(encoding='utf-8')
        long = [p for p in D['pairs'] if len(p[0]) > 1]
        self.assertEqual((len(long), len(D['pairs'])), (5, 17))
        self.assertIn(f"{D['words']:,}", page)
        self.assertIn('180자', page)


if __name__ == '__main__':
    unittest.main()

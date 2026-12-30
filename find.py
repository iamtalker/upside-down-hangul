"""위키낱말사전 표제어에서 180도 돌리면 다른 표제어가 되는 짝을 찾아 data/pairs.json에 적는다.

work/kowiktionary.gz: https://dumps.wikimedia.org/kowiktionary/latest/kowiktionary-latest-all-titles-in-ns0.gz
"""
import gzip
import json
import unicodedata
from pathlib import Path

HERE = Path(__file__).parent
# 첫소리·가운뎃소리·끝소리를 나눈 유니코드 낱자로 바꾼다 (flip.js와 따로 짠 것)
TURN = dict(zip('\u1100\u1102\u1105\u1106\u110b\u1111', '\u11ab\u11a8\u11af\u11b7\u11bc\u11c1'))
TURN |= {v: k for k, v in zip('\u1102\u1100\u1105\u1106\u110b\u1111', '\u11a8\u11ab\u11af\u11b7\u11bc\u11c1')}
TURN |= dict(zip('\u1169\u116e\u116d\u1172\u1173', '\u116e\u1169\u1172\u116d\u1173'))


def flip(s):
    out = ''
    for c in reversed(s):
        d = unicodedata.normalize('NFD', c)
        if len(d) != 3 or any(x not in TURN for x in d):
            return None
        out += unicodedata.normalize('NFC', ''.join(TURN[x] for x in reversed(d)))
    return out


if __name__ == '__main__':
    with gzip.open(HERE / 'work/kowiktionary.gz', 'rt', encoding='utf-8') as f:
        words = {line.strip() for line in f}
    turned = {w: f for w in words if (f := flip(w))}
    d = {'words': len(words), 'turnable': len(turned),
         'pairs': sorted({tuple(sorted(p)) for p in turned.items() if p[1] in words and p[0] != p[1]}, key=lambda p: (-len(p[0]), p)),
         'same': sorted((w for w, f in turned.items() if w == f), key=lambda w: (-len(w), w))}
    (HERE / 'data').mkdir(exist_ok=True)
    (HERE / 'data/pairs.json').write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
    print(d)

// 180도 돌렸을 때 읽히는 한글. 닿소리는 ㄱ↔ㄴ, 홀소리는 ㅗ↔ㅜ, ㅛ↔ㅠ가 바뀌고 나머지는 제 모양 그대로다.
const FIRST = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', MID = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ', LAST = ' ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ';
const CON = {ㄱ: 'ㄴ', ㄴ: 'ㄱ', ㄹ: 'ㄹ', ㅁ: 'ㅁ', ㅇ: 'ㅇ', ㅍ: 'ㅍ'}, VOW = {ㅗ: 'ㅜ', ㅜ: 'ㅗ', ㅛ: 'ㅠ', ㅠ: 'ㅛ', ㅡ: 'ㅡ'};
function flipOne(c) {
  if (c === ' ') return c;
  const i = c.charCodeAt(0) - 0xAC00;
  if (!(i >= 0 && i < 11172)) return null;
  const a = CON[FIRST[Math.floor(i / 588)]], v = VOW[MID[Math.floor(i % 588 / 28)]], z = CON[LAST[i % 28]];
  return a && v && z ? String.fromCharCode(0xAC00 + FIRST.indexOf(z) * 588 + MID.indexOf(v) * 28 + LAST.indexOf(a)) : null;
}
const flip = s => { const o = [...s].reverse().map(flipOne); return o.includes(null) ? null : o.join(''); };
if (typeof module !== 'undefined') module.exports = {flip, flipOne};

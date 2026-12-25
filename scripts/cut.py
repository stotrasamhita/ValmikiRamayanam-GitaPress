#!/usr/bin/env python3
"""source/N-*.txt (decoded Gita Press text) -> TeX/<kanda>/<kanda>-sarga-NNN.tex, one file per sarga.

    python3 scripts/cut.py            # writes TeX/, kandas.tex and REPORT.md

The words are not changed. What is done:
  * a sarga's closing verses, which the decoder read after the first verses of the NEXT sarga (they
    are printed full width), go back to their own sarga, by verse number;
  * verses are put in number order inside a sarga; a half-verse parted from its number is rejoined;
  * a word broken over a line ("प्रकाशा- नर्चिष्मतः") is rejoined;
  * a vowel sign decoded twice (पितृृणां) is written once;
  * an anusvara decoded before its vowel sign (द्रष्टंु) is put after it (द्रष्टुं).
  * the verses in scripts/fixes.tsv are replaced: lines the decoder gave to a neighbouring verse, one verse
    it dropped, and a few letters. They were found by comparing every verse with the PDFs' own text order
    (lipi-drishti, gitapress/full/).
  * a verse of two or three halves with 20 syllables or more in each is set as four pādas (fourlineindentedshloka). The
    pādas are the print's own lines (kept here as ' / '). Where the print runs a word over the break, or the
    source does not divide the line, scripts/padas.tsv says how the half is set: sandhi is kept, and its consonant
    ends the pāda with a hyphen (चमू- र्निरीक्ष° -> चमूर्- / निरीक्ष°); a compound keeps its hyphen too. Three such halves make six pādas (sixlineindentedshloka).
  * scripts/added.tsv: verses that are not in the print's numbered text, put in with a comment saying why.
Verses keep the print's number; one that is missing or repeated gets the next number, and the comment says so.
Everything odd is listed in REPORT.md. TeX/ is overwritten: once proofreading starts in TeX/, do not re-run.
"""
import re, glob, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
D = str.maketrans('०१२३४५६७८९', '0123456789')
KANDAS = [('BalaKanda', 'bala-kanda', 'बाल-काण्डः'), ('AyodhyaKanda', 'ayodhya-kanda', 'अयोध्या-काण्डः'),
          ('AranyaKanda', 'aranya-kanda', 'अरण्य-काण्डः'), ('KishkindhaKanda', 'kishkindha-kanda', 'किष्किन्धा-काण्डः'),
          ('SundaraKanda', 'sundara-kanda', 'सुन्दर-काण्डः'), ('YuddhaKanda', 'yuddha-kanda', 'युद्ध-काण्डः'),
          ('UttaraKanda', 'uttara-kanda', 'उत्तर-काण्डः')]
MACRO = {1: 'onelineshloka', 2: 'twolineshloka', 3: 'threelineshloka', 4: 'fourlineindentedshloka', 6: 'sixlineindentedshloka'}
END = re.compile(r'॥+ ?([०-९]+) ?॥*|([०-९]+) ?॥+|॥⟨\w+⟩॥')     # ॥५॥, ॥५, ५॥, an undecoded number


def clean(l):
    l = re.sub(r'\s+', ' ', l).strip()
    l = re.sub(r'([ािीुूृेैोौंः])\1+', r'\1', l)
    return re.sub(r'ं([ािीुूृेैोौ])', r'\1ं', l)


def parse(path):
    out, cur, buf = [], None, []
    lines = [clean(l) for l in open(path, encoding='utf8')]
    i = 0
    while i < len(lines):
        l = lines[i]; i += 1
        if not l: continue
        if re.search(r'सर्गः ?[०-९]?$', l) and len(l) < 60 and '॥' not in l and not l.startswith('इत'):
            if buf and cur: cur['left'] = ' / '.join(buf)
            cur = dict(head=l, v=[], col='', left=''); out.append(cur); buf = []; continue
        if cur is None: continue
        if l.startswith('इत्यार्षे'):                      # colophon, one line or two or three
            col = l
            while '॥' not in col and i < len(lines) and '॥' in lines[i] and 'सर्ग' in lines[i]: col += ' ' + lines[i]; i += 1
            cur['col'] = col
            if buf: cur['left'] = ' / '.join(buf); buf = []
            continue
        if re.match(r'सर्गः? ?॥', l):                      # its last line, read inside the next sarga
            for s in reversed(out):
                if s['col'] and '॥' not in s['col']: s['col'] += ' ' + l; break
            continue
        if 'सम्पूर्णम्' in l and ('काण्डं' in l or 'रामायणं' in l): continue
        pos = 0
        for m in END.finditer(l):
            buf.append(l[pos:m.start()]); pos = m.end()
            n = m[1] or m[2]
            cur['v'].append([int(n.translate(D)) if n else None, ' / '.join(b.strip() for b in buf if b.strip())]); buf = []
        if l[pos:].strip(' ॥'): buf.append(l[pos:])
    return out


def repair(S, log):
    for a, c in zip(S, S[1:]):
        have = {n for n, _ in a['v']}; N = 0
        while N + 1 in have or (N + 1 <= len(a['v']) and a['v'][N][0] in (None, N)): N += 1
        N = max(N, len(a['v'])); keep, mv, exp = [], [], 1
        for k, x in enumerate(c['v']):
            later = [y[0] for y in c['v'][k + 1:]]
            if x[0] == N + 1 and N + 1 > exp and exp in later and k < 12: mv.append(x); N += 1; continue
            keep.append(x); exp += x[0] == exp
        if mv:
            if a['left']: mv[0 if '।' not in mv[0][1] else -1][1] = a['left'] + ' / ' + mv[0 if '।' not in mv[0][1] else -1][1]; a['left'] = ''
            a['v'] += mv; c['v'] = keep; log['moved'] += len(mv)
    for s in S:
        ns = [n for n, _ in s['v']]
        if None not in ns and len(set(ns)) == len(ns) and ns != sorted(ns): s['v'].sort(key=lambda x: x[0]); log['sorted'] += 1


def fixes():
    out = {}
    for l in open(ROOT / 'scripts/fixes.tsv', encoding='utf8'):
        if not l.startswith('#'): i, _, _, t = l.rstrip('\n').split('\t'); out[i] = t.replace(' | ', '। ')  # ' / ' parts the pādas of a four-line verse
    return out


def syllables(s):
    return len(re.findall(r'[अ-औॠॡ]|[क-हळ](?!्)', s))


def padas(vid, txt, P, done):
    """The four (or six) pādas of a long-metre verse, or None."""
    h = [x.strip(' /') for x in re.split('[।॥]', txt) if x.strip(' /')]
    if len(h) not in (2, 3) or min(map(syllables, h)) < 20: return None
    out = []
    for q, x in zip('abc', h):
        if vid + q in P:
            pr, st = P[vid + q]; assert pr == x, (vid + q, pr, x); done.add(vid + q); x = st
        p = [y.strip() for y in x.split(' / ')]; assert len(p) == 2, (vid + q, x)
        out += p
    return out


def main():
    FIX = fixes(); used = set(); half = []; done = set(); four = 0
    ADD = collections.defaultdict(list)
    for l in open(ROOT / 'scripts/added.tsv', encoding='utf8'):
        if l[0] != '#': a, *r = l.rstrip('\n').split('\t'); ADD[a].append(r)
    left = set(ADD)
    P = {l.split('\t')[0]: l.rstrip('\n').split('\t')[2:4] for l in open(ROOT / 'scripts/padas.tsv', encoding='utf8') if l[0] != '#'}
    rep, log, kt = [], collections.Counter(), []
    for k, (d, p, name) in enumerate(KANDAS, 1):
        S = parse(glob.glob(str(ROOT / f'source/{k}-*.txt'))[0]); repair(S, log)
        out = ROOT / f'TeX/{k}-{d}'; out.mkdir(parents=True, exist_ok=True)
        n = pk = nv = 0; files = []
        for s in S:
            if s['head'].startswith('प्रक्षिप्त'): pk += 1; tag, fid = f'{n:03d}-prakshipta-{pk}', f'{k}-{n}p{pk}'
            else: n += 1; pk = 0; tag, fid = f'{n:03d}', f'{k}-{n}'
            t = [f"\\sect{{{s['head']}}}\n"]
            i = 0
            extra = [[int(x.rsplit('-', 1)[1]), ''] for x in FIX if x.rsplit('-', 1)[0] == fid and int(x.rsplit('-', 1)[1]) > len(s['v'])
                     and int(x.rsplit('-', 1)[1]) not in [y[0] for y in s['v']]]
            s['v'] += extra
            for num, txt in s['v']:
                prev, i = i, num if num and num > i else i + 1
                if f'{fid}-{i}' in FIX: txt = FIX[f'{fid}-{i}']; used.add(f'{fid}-{i}')
                if i > prev + 1 and not any(r[0] == f'{fid}-{prev + 1}' for r in ADD[f'{fid}-{prev}']): rep.append(f'- {fid}: no verse numbered ' + ', '.join(map(str, range(prev + 1, i))))
                pd = padas(f'{fid}-{i}', txt, P, done); four += bool(pd)
                txt = re.sub(r'- (?=[ऀ-ॿ])', '', txt.replace(' / ', ' '))
                parts = pd or [x.strip() for x in re.split(r'[।॥]', txt) if x.strip()]
                note = '' if num == i else f' (print: {num or 'Latin 4' if f'{fid}-{i}' == '6-38-4' else num})'
                if note: rep.append(f'- {fid}-{i}: the number is {num or "undecoded"} in the text')
                if len(parts) == 1: half.append(f'{fid}-{i}')
                elif len(parts) > 3 and not pd: rep.append(f'- {fid}-{i}: {len(parts)} line(s): {txt[:70]}')
                bad = re.search(r'[ािीुूृेैोौ]{2}|्[ािीुूृेैोौंः]|[^ऀ-ॿ \u200c\u200d*।॥-]', ' '.join(parts))
                if bad: rep.append(f'- {fid}-{i}: odd character sequence `{bad[0]}`: {txt[:90]}')
                while parts:
                    c = parts if pd else parts[:3] if len(parts) in (1, 2, 3) else parts[:2]; parts = parts[len(c):]
                    t.append(f'\\{MACRO[len(c)]}\n' + '\n'.join(f'{{{x}}}' for x in c) + (f' %{fid}-{i}{note}\n' if not parts else '\n'))
                why = None
                for num2, pg, w, x in ADD[f'{fid}-{i}']:
                    left.discard(f'{fid}-{i}'); c = x.split(' | ')
                    if w != why: t.append(f'% added (PDF p. {pg}): {w}'); why = w
                    t.append(f"\\{MACRO[len(c)]}{'*' if num2 == '-' else ''}\n" + '\n'.join(f'{{{y}}}' for y in c) + ('' if num2 == '-' else f' %{num2}') + '\n')
            nv += len(s['v']) + sum(r[0] != '-' for x in s['v'] for r in ADD[f'{fid}-{x[0]}'])
            if s['left']: rep.append(f"- {fid}: text left over at the end: {s['left'][:90]}"); t.append('% left over: ' + s['left'] + '\n')
            if s['col']: t.append(re.sub(r'- (?=[ऀ-ॿ])', '', s['col']) + '\n')
            if '॥' not in s['col']: rep.append(f"- {fid}: colophon missing or cut short: {s['col']}")
            (out / f'{p}-sarga-{tag}.tex').write_text('\n'.join(t), encoding='utf8'); files.append(f'{k}-{d}/{p}-sarga-{tag}')
        kt.append(f'\\chapt{{{name}}}\n' + '\n'.join(f'\\input{{TeX/{f}}}' for f in files) + '\n')
        print(k, d, 'sargas', n, 'files', len(files), 'verses', nv)
    assert used == set(FIX), set(FIX) - used
    assert not left, left
    assert done == set(P), set(P) - done
    (ROOT / 'kandas.tex').write_text('\n'.join(kt), encoding='utf8')
    (ROOT / 'REPORT.md').write_text(f"# What scripts/cut.py could not settle\n\nMoved back to their own sarga: {log['moved']} closing verses. "
        f"Sargas put back in number order: {log['sorted']}.\nVerses replaced from scripts/fixes.tsv: {len(FIX)}.\nEach line below needs the printed page.\n\n" + '\n'.join(rep) + '\n\n## Half verses\n\nThe PDFs number these as single lines: ' + ', '.join(half) + '.\n', encoding='utf8')
    print('four pādas', four, dict(log), 'report lines', len(rep))


main()

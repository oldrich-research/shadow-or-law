"""Recounts the numbers that are new or reworded in version 2, from the raw replies and dossiers of this package.
No scorer of the package is imported. Every number is asserted against the value printed in the paper.
Usage: python -B supplement/version2/recount.py   (standard library only; writes recount.json beside this file)"""
import csv, json, math, re
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from statistics import NormalDist

H = Path(__file__).resolve().parent; S = H.parent
H_, G_, E_, C_, L_ = 'OUTPUT-OF-HISTORY', 'ALREADY-GOVERNED', 'EPOCH-DEPENDENT', 'CONVENTION-BOUND', 'LAW-CANDIDATE'
out = {}


def say(name, got, want):
    ok = got == want if not isinstance(want, float) else abs(got - want) <= 0.5 * 10 ** -len(repr(want).split('.')[1].split('e')[0]) * (10 ** int(repr(want).split('e')[1]) if 'e' in repr(want) else 1)
    out[name] = got if not isinstance(got, (F, tuple)) else str(got)
    print(f'{name}: {out[name]}')
    if not ok: raise SystemExit(f'  the paper prints {want!r}')


def blocks(path):
    """reply file -> {item: {field: text}}"""
    found, cur = {}, None
    for line in (S / path).read_text(encoding='utf-8').splitlines():
        m = re.match(r'^\W*item\W*:\W*([a-z]\d\d)\b', line.strip())
        if m: cur = found.setdefault(m[1], {}); continue
        m = re.match(r'^\W*([a-z_0-9]+)\W*:\s*(.*?)\s*$', line.strip())
        if m and cur is not None: cur.setdefault(m[1], m[2].strip('*` '))
    return found


def alpha(rows):
    n = sum(map(len, rows)); c = Counter(x for r in rows for x in r)
    do = sum(F(2, len(r) - 1) * sum(a != b for a, b in combinations(r, 2)) for r in rows) / n
    return 1 - do / F(n * n - sum(v * v for v in c.values()), n * (n - 1))


label = lambda b: b['disposition'].split()[0]
table = lambda p: list(csv.DictReader((S / p).open(encoding='utf-8'), delimiter='\t'))
controls = lambda p: set(re.findall(r'"(q\d\d)"', (S / p).read_text(encoding='utf-8')))

# ---- the census as votes
lanes = {x: blocks(f'reliability/census/lanes/{x}_verdicts.md') for x in 'GMC'}
rows = {r['id']: r for r in table('census/CENSUS_TABLE_74.tsv')}
votes = {i: [label(lanes[x][i]) for x in 'GMC'] for i in rows}
top = {i: Counter(v).most_common(1)[0] for i, v in votes.items()}
say('rows', len(rows), 74)
against = {i: sum(x != L_ for x in v) for i, v in votes.items()}
say('at least two of three votes against candidacy', sum(n > 1 for n in against.values()), 73)
say('all three votes against candidacy', sum(n == 3 for n in against.values()), 72)
say('two against, one for; one against, two for', ([i for i in rows if against[i] == 2], [i for i in rows if against[i] == 1]), (['c62'], ['c56']))
say('same non-candidate label by majority', sum(k > 1 and x != L_ for x, k in top.values()), 69)
say('three different votes', [i for i in rows if top[i][1] == 1], ['c15', 'c17', 'c48', 'c62'])
say('labels printed for them', [rows[i]['adjudicated'] for i in ('c15', 'c17', 'c48', 'c62')], [E_, G_, 'NOT-YET-A-QUANTITY', 'NOT-YET-A-QUANTITY'])
say('rows with a candidate vote', [i for i in rows if L_ in votes[i]], ['c56', 'c62'])
say('same candidate label by majority', [i for i, (x, k) in top.items() if k > 1 and x == L_], ['c56'])
say('printed against the majority\'s label', [i for i in rows if top[i][1] > 1 and top[i][0] != rows[i]['adjudicated']], ['c01', 'c23'])
say('adjudicated not a candidate', sum(r['adjudicated'] != L_ for r in rows.values()), 73)
say('adjudicated history', sum(r['adjudicated'] == H_ for r in rows.values()), 40)
leak = {r['id'] for r in table('reliability/census/leak_rows.tsv')}
say('rows touched by examples of the card', (len(leak), 'c56' in leak), (27, True))
say('agreement on the other 47', alpha([votes[i] for i in rows if i not in leak]), F(4467, 6847))

# ---- third round: who stopped at the units, and with which words
ctl = controls('reliability/control_key_v3.json'); v3 = {x: blocks(f'reliability/lanes/{x}_verdicts.md') for x in 'GMC'}
items = sorted(set(v3['G']) - ctl); say('round 3 items', len(items), 60)
say('round 3 agreement', alpha([[label(v3[x][i]) for x in 'GMC'] for i in items]), F(189, 1979))
stop = {x: {i for i in v3[x] if v3[x][i]['step1'].startswith('FAIL-UNIT')} for x in 'GMC'}
say('stops at the units (M; with controls)', (len(stop['M'] - ctl), len(stop['M'])), (43, 45))
same = {i for i in v3['M'] if 'carries units and its numerical value depends on a choice of reference conventions' in v3['M'][i]['justification']}
say('of them with one sentence', len(same - ctl), 40)
say('stops shared by all three', sorted((stop['G'] & stop['M'] & stop['C']) - ctl), ['q33', 'q39', 'q56'])
say('M stopped alone', len(stop['M'] - ctl - stop['G'] - stop['C']), 39)
say('M and one other', sorted((stop['M'] & (stop['G'] | stop['C'])) - ctl - (stop['G'] & stop['C'])), ['q20'])

# ---- fourth round
ctl = controls('reliability-v4/control_key_v4.json'); v4 = {x: blocks(f'reliability-v4/lanes/{x}_verdicts.md') for x in 'GMC'}
items = sorted(set(v4['G']) - ctl)
say('round 4 items with one label from all three', (len(items), sum(len({label(v4[x][i]) for x in 'GMC'}) == 1 for i in items)), (60, 60))
say('round 4 labels', dict(Counter(label(v4['G'][i]) for i in items).most_common()), {H_: 41, E_: 10, C_: 6, G_: 3})
say('step 5 reached', [len([i for i in items if v4[x][i]['step5'] != 'NOT-REACHED']) for x in 'GMC'], [3, 3, 3])
unit = {i: re.search(r'dimensions_units:\s*(.*)', (S / f'reliability-v4/dossiers_v4/{i}.md').read_text(encoding='utf-8'))[1] for i in items}
bearing = [i for i in items if not unit[i].lower().startswith('dimensionless')]
step1 = {i: {v4[x][i]['step1'].split()[0] for x in 'GMC'} for i in bearing}
say('unit-bearing items: with a form, definition, epoch', (len(bearing), *(sum(step1[i] == {k} for i in bearing) for k in ('PASS', 'FAIL-UNIT', 'FAIL-EPOCH'))), (43, 32, 6, 5))
say('those that passed name a form', all(not v4[x][i]['natural_form'].lower().startswith('none') for i in bearing if step1[i] == {'PASS'} for x in 'GMC'), True)

# ---- historical arm
key = {k: v['truth'] for k, v in json.loads((S / 'reliability-v4/hist/hist_key_v4.json').read_text(encoding='utf-8'))['items'].items()}
hist = {x: blocks(f'reliability-v4/hist/{x}_hist_verdicts.md') for x in 'GMC'}
maj = {i: sum(label(hist[x][i]) == L_ for x in 'GMC') > 1 for i in key}
say('candidates by majority among six and five', (sum(maj[i] for i in key if key[i] == 'POSITIVE'), sum(maj[i] for i in key if key[i] == 'NEGATIVE')), (6, 0))
say('recognised', [sum(hist[x][i]['recognized'].lower().startswith('yes') for i in key) for x in 'GMC'], [11, 11, 11])
phrase = {i: bool(re.search(r'\bno (accepted )?(theory|principle)\b', (S / f'reliability-v4/hist/{i}.md').read_text(encoding='utf-8').split('## Knowledge state')[1], re.I)) for i in key}
say('the phrase reproduces the key', phrase == {i: k == 'POSITIVE' for i, k in key.items()}, True)
orbit = [0.3871, 0.7233, 1.0000, 1.5237, 2.8, 5.2029, 9.537, 19.189]   # mean distances in astronomical units, a body at 2.8 assumed
gap = [b - a for a, b in zip(orbit, orbit[1:])]
say('ratios of successive gaps', [round(b / a, 2) for a, b in zip(gap, gap[1:])], [0.82, 1.89, 2.44, 1.88, 1.8, 2.23])

# ---- formula search (after rounding_residues.py)
r = json.loads((S / 'story/rounding_residues.json').read_text())
say('values in the range of the targets; zero; undefined', (r['rows in the range of the targets'], r['verdicts']['zero'], r['verdicts']['undefined']), (8684, 309, 25))
w = r['windows']; hits = lambda k: [w[x][k]['hits'] for x in w]
say('hits as stored', hits('as stored'), [148, 849, 1614, 3272]); say('hits without products of rounding', hits('without residues'), [144, 822, 1568, 3170])
a, b = w['22.47 ppm']['as stored'], w['22.47 ppm']['without residues']
say('selected stories', list(b['selected stories'].values()), [13, 87, 140])
for x, e, i in (('narrow', 0.829, 1.037), ('medium', 5.548, 5.145), ('wide', 8.929, 8.255)):
    say(f'{x}: share of hits', b['share of hits, per cent'][x], e); say(f'{x}: integrated', b['integrated share, per cent'][x], i)
say('medium as stored', a['integrated share, per cent']['medium'], 4.99985)
say('interval', [round(x, 2) for x in b['medium, 95 per cent interval']], [4.47, 6.8]); say('ceiling', round(b['ceiling of the likelihood ratio']), 19)
n = w['1.85 ppm']['without residues']; say('narrow window: stories', n['selected stories']['medium'], 6); say('narrow window: integrated', n['integrated share, per cent']['medium'], 5.13)
p = b['hits'] / 1e5; say('one-sided sigma for 1, 6, 12 searches', [round(NormalDist().inv_cdf((1 - p) ** m), 2) for m in (1, 6, 12)], [2.15, 1.34, 0.94])
say('our formula in the search, ppm', (1.751812647547939 / 1.7518093998641384 - 1) * 1e6, 1.854)

# ---- physics numbers; CODATA 2022 unless named
al, me, h, c, G = 0.0072973525643, 9.1093837139e-31, 6.62607015e-34, 299792458.0, 6.67430e-11
base = 4 / 3 * al ** 21 * h / (2 * math.pi) * c / me ** 2
five = [math.exp(-2.5 * al), (1 + 5 * al / 42) ** -21, (1 - 5 * al / 42) ** 21, ((1 - al) / (1 + al)) ** 1.25, (1 - 5 * al / 14) ** 7]
say('five functions, ppm of G', [round((base * f / G - 1) * 1e6, 2) for f in five], [1.84, 9.76, -6.09, 1.52, -21.97])
say('five functions, standard uncertainties', [round((base * f - G) / 0.00015e-11, 2) for f in five], [0.08, 0.43, -0.27, 0.07, -0.98])
say('hadronic part of a_e over the uncertainty of a_e', round(1.693e-12 / 1.8e-13), 9)
E = math.sqrt(0.3153 * 3.2 ** 3 + 0.6847)   # flat model, matter density of Planck 2018, z = 2.2
say('H(2.2)/H0', round(E, 1), 3.3); say('in dex', math.log10(E), 0.52)
g = lambda y, a0: y / (1 - math.exp(-math.sqrt(y / a0)))   # radial acceleration relation, Eq. (4) of McGaugh, Lelli and Schombert 2016
say('difference in observed acceleration at 0.01, 1, 100 a0, dex', [round(math.log10(g(y, E) / g(y, 1)), k) for y, k in ((0.01, 2), (1, 2), (100, 3))], [0.25, 0.18, 0.002])
say('cold dark matter share of matter, per cent', round(100 * 0.1200 / (0.1200 + 0.02237)), 84)
(H / 'recount.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')
print('VERSION 2 RECOUNT PASS:', len(out), 'numbers')

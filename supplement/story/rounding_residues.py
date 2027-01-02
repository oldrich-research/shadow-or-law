"""Which stored values of the archived formula search are products of rounding, and what the hit counts and story rates are without them.
Usage: python -B supplement/story/rounding_residues.py   (numpy, scipy, mpmath; about a minute; run after story_independent.py)
Inputs: inputs/gfull_engine_exprs.csv.gz, inputs/sham_targets.csv, story_replay.json (layers of slopes at n = 21).
Outputs: rounding_residues.tsv (every such row in the range of the targets), rounding_residues.json (counts and rates, before and after).

The search stored the double-precision value of each expression. exp(2) - e^2, for example, is zero, but its two terms are
rounded differently and a small difference is stored; its cube falls near the targets. Every row in the range of the targets is read
again as a tree and evaluated with 60 digits. The printer leaves no brackets round sums and products, so all bracketings of a
flat chain are tried and those that reproduce the stored double value are taken. If none does (22 rows), all bracketings are
evaluated with 60 digits, and the row counts as a residue only if every one of them is zero. The rows of the family
c * alpha^n * exp(-k alpha), which cannot cancel, are evaluated in the same way.

Selection as in the protocol: among the rows within the window of a target the one of lowest cost, then of smallest residual.
The event is that this selected row is a story: c * alpha^21 * exp(-k alpha) with k in the layer and c no longer than 4/3."""
import bisect, csv, gzip, json, math
from collections import Counter
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy import stats

mp.mp.dps = 60
H = Path(__file__).resolve().parent
UR = 0.00015 / 6.67430
WINDOWS = {'1.85 ppm': 1.85e-6, '11.24 ppm': UR / 2, '22.47 ppm': UR, '44.95 ppm': 2 * UR}
# constants as the search engine held them (2018 value of alpha)
NAMES = {'pi': (math.pi, mp.pi), 'e': (math.e, mp.e), 'alpha': (0.0072973525692838015, mp.mpf('0.0072973525692838015')),
         'mp': (1836.15267343, mp.mpf('1836.15267343')), 'mmu': (206.7682827, mp.mpf('206.7682827')),
         'mtau': (3477.23, mp.mpf('3477.23')), 'me': (1.0, mp.mpf(1))}
FUNCTIONS = {'exp': (math.exp, mp.exp), 'log': (math.log, mp.log), 'sqrt': (math.sqrt, mp.sqrt)}


def tokens(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c.isspace(): i += 1; continue
        j = i + 1
        if c.isdigit():
            while j < len(s) and (s[j].isdigit() or s[j] == '.'): j += 1
            out.append(('number', s[i:j]))
        elif c.isalpha():
            while j < len(s) and s[j].isalnum(): j += 1
            out.append(('word', s[i:j]))
        else: out.append((c, c))
        i = j
    return out


class Reader:
    """Recursive reader; every method returns the list of all possible trees."""
    def __init__(self, s): self.s, self.t, self.i = s, tokens(s), 0
    def peek(self): return self.t[self.i][0] if self.i < len(self.t) else None

    def take(self, kind):
        if self.peek() != kind: raise ValueError(f'{kind} expected at token {self.i} of {self.s!r}')
        self.i += 1
        return self.t[self.i - 1][1]

    def all(self):
        out = self.chain()
        if self.i != len(self.t): raise ValueError(f'unread rest of {self.s!r}')
        return out

    def chain(self):
        items, ops = [self.atom()], []
        while self.peek() in ('+', '-', '*', '/'):
            ops.append(self.take(self.peek())); items.append(self.atom())
        memo = {}
        def bracketings(i, j):
            if i == j: return items[i]
            if (i, j) not in memo:
                memo[i, j] = [(ops[k], a, b) for k in range(i, j) for a in bracketings(i, k) for b in bracketings(k + 1, j)]
            return memo[i, j]
        return bracketings(0, len(items) - 1)

    def atom(self):
        sign = 1
        while self.peek() == '-': self.take('-'); sign = -sign
        if self.peek() == '(':
            self.take('('); base = self.chain(); self.take(')')
        elif self.peek() == 'number': base = [('number', self.take('number'))]
        else:
            w = self.take('word')
            if w in FUNCTIONS:
                self.take('('); base = [(w, a) for a in self.chain()]; self.take(')')
            else: base = [('name', w)]
        while self.peek() == '^':
            self.take('^'); s = 1
            while self.peek() == '-': self.take('-'); s = -s
            if self.peek() == '(':
                self.take('('); power = self.chain(); self.take(')')
            else: power = [('number', self.take('number'))]
            base = [('^', b, p if s > 0 else ('neg', p)) for b in base for p in power]
        return base if sign > 0 else [('neg', b) for b in base]


def value(t, exact):
    """value of a tree, in double precision (exact=0) or with 60 digits (exact=1)"""
    k = t[0]
    if k == 'number': return mp.mpf(t[1]) if exact else float(t[1])
    if k == 'name': return NAMES[t[1]][exact] + 0
    if k == 'neg': return -value(t[1], exact)
    if k in FUNCTIONS: return FUNCTIONS[k][exact](value(t[1], exact))
    a, b = value(t[1], exact), value(t[2], exact)
    if k == '*': return a * b
    if k == '/': return a / b
    if k == '^':
        if exact and a == 0 and b <= 0: raise ZeroDivisionError
        return a ** b
    x = a + b if k == '+' else a - b
    # a sum that cancels to 45 digits of its terms is an exact zero
    return mp.mpf(0) if exact and abs(x) < mp.mpf(10) ** -45 * max(abs(a), abs(b)) else x


def verdict(expression, stored):
    trees, fitting = Reader(expression).all(), []
    for t in trees:
        try: x = value(t, 0)
        except (ZeroDivisionError, OverflowError, ValueError): continue
        if not isinstance(x, complex) and math.isfinite(x) and x > 0 and abs(x / stored - 1) < 1e-9: fitting.append(t)
    found = set()
    for t in fitting or trees:
        try: y = value(t, 1)
        except ZeroDivisionError: found.add('undefined'); continue
        found.add('zero' if y == 0 else 'confirmed' if abs(y / mp.mpf(stored) - 1) < mp.mpf('1e-9') else 'other value')
    if 'confirmed' in found: return 'confirmed'
    if len(found) == 1 or fitting: return sorted(found)[0]
    raise ValueError(f'no single verdict for {expression!r}: {found}')


LAYERS = ('narrow', 'medium', 'wide')


def slope(expression):
    """slope k of a row c * alpha^21 * exp(-k alpha) whose prefactor is no longer than 4/3, else None"""
    c, power, exponential = expression.split(' * ')
    c = Fraction(c)
    length = 2 * (c.numerator.bit_length() + c.denominator.bit_length()) - 2
    if power != 'alpha^21' or length > 8: return None
    return -Fraction(exponential[exponential.index('((') + 2:exponential.index(')')])


def rates(rows, targets, w, lo, hi):
    """hit count and selected stories among the drawn targets, and the same share integrated over log target"""
    rows = sorted(rows); v = [r[0] for r in rows]
    def select(t):
        i, j = bisect.bisect_left(v, t * (1 - w)), bisect.bisect_right(v, t * (1 + w))
        return min(rows[i:j], key=lambda r: (r[1], abs(r[0] - t), r[2]))[3] if j > i else None
    n, sel = 0, Counter()
    for t in targets.tolist():
        s = select(t)
        if s is not None: n += 1; sel.update(s)
    points, last = {lo, hi}, {}
    for x, cost, *_ in rows:
        points.update((x / (1 + w), x / (1 - w)))
        if cost in last: points.add((x + last[cost]) / 2)
        last[cost] = x
    points = sorted(p for p in points if lo <= p <= hi)
    length, part = 0.0, Counter()
    for a, b in zip(points, points[1:]):
        s = select((a + b) / 2)
        if s is not None:
            d = math.log(b / a); length += d
            for layer in s: part[layer] += d
    k = sel['medium']
    return {'hits': n, 'selected stories': {x: sel[x] for x in LAYERS}, 'share of hits, per cent': {x: 100 * sel[x] / n for x in LAYERS},
            'integrated share, per cent': {x: 100 * part[x] / length for x in LAYERS},
            'medium, 95 per cent interval': [100 * float(stats.beta.ppf(.025, k, n - k + 1)), 100 * float(stats.beta.ppf(.975, k + 1, n - k))],
            'ceiling of the likelihood ratio': length / part['medium']}


def main():
    layers = {k: {Fraction(s) for s in v} for k, v in json.loads((H / 'story_replay.json').read_text())['n21_slopes'].items()}
    targets = np.array([float(r['sham_value']) for r in csv.DictReader((H / 'inputs/sham_targets.csv').open(newline='', encoding='utf-8'))])
    centre = json.loads((H / 'story_replay.json').read_text())['AG']; lo, hi = centre / 10, 10 * centre
    rows, kinds = [], []
    with gzip.open(H / 'inputs/gfull_engine_exprs.csv.gz', 'rt', newline='', encoding='utf-8') as f:
        for n, r in enumerate(csv.DictReader(f)):
            if r['pool'] != 'cumulative': continue
            x = float(r['value'])
            if not lo * (1 - 3 * UR) <= x <= hi * (1 + 3 * UR): continue
            family = r['root'] == 'alpha_exp_family'
            k = slope(r['expr']) if family else None
            rows.append((x, int(r['cost']), n, tuple(y for y in LAYERS if k is not None and k in layers[y]), r['expr']))
            kinds.append(verdict(r['expr'], x))
    kept = [r for r, k in zip(rows, kinds) if k not in ('zero', 'undefined')]
    out = {'rows in the range of the targets': len(rows), 'verdicts': dict(Counter(kinds)), 'windows': {}}
    for name, w in WINDOWS.items():
        out['windows'][name] = {'as stored': rates(rows, targets, w, lo, hi), 'without residues': rates(kept, targets, w, lo, hi)}
    with (H / 'rounding_residues.tsv').open('w', encoding='utf-8') as f:
        print('verdict\tcost\tstored value\texpression', file=f)
        for r, k in zip(rows, kinds):
            if k != 'confirmed': print(k, r[1], repr(r[0]), r[4], sep='\t', file=f)
    (H / 'rounding_residues.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()

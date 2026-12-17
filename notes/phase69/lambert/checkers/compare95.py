"""Exact comparison of the two committed numerical enclosures.

Usage:  python3 -I -B checkers/compare95.py [--negative]

Reads data/supplied/stdout.txt (output of checkers/Lambert-check.py) and
data/blind/results.csv (output of checkers/blind/blind.py). All arithmetic
uses fractions; no floating point. Writes data/comparisons.csv to stdout
when called with --csv. With --negative it perturbs one endpoint and one
complement and exits 0 only if both perturbations are rejected.
"""
import csv, re, sys
from fractions import Fraction as Q
from pathlib import Path

root = Path(__file__).resolve().parent.parent
CASES = ['ordinary', 'odd', 'plus', 'squarefree', 'squarefree_plus']
ALIAS = {'star': 'squarefree', 'plus_star': 'squarefree_plus'}
GRID = {('ordinary', 2), ('ordinary', 3), ('squarefree', 1)}
# Ringer, Hexagon 2612.01141v1, Theorem A and Corollary 3.14 (binary zero).
EXTERNAL = {('ordinary', 1): ('0.50754291', '0.50754579'),
            ('squarefree', 1): ('0.5140071734829', '0.5140071734830')}
PHASE17 = ('0.492450290', '0.492460864')        # project model, one-bit
RINGER_ONE = ('0.49245421', '0.49245709')       # complement of Theorem A
CEILING = {('ordinary', 2): '0.85', ('ordinary', 3): '0.80',
           ('squarefree', 1): '0.994137369'}


class Reject(Exception):
    pass


def need(ok, msg):
    if not ok:
        raise Reject(msg)


def iv(lo, hi):
    a, b = Q(lo), Q(hi)
    need(0 <= a <= b <= 1, ('interval', lo, hi))
    return (a, b)


def sub(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


def load():
    given = {}
    for line in (root / 'data/supplied/stdout.txt').read_text().splitlines():
        c, k, *_ = line.split()
        key = (ALIAS.get(c, c), int(k))
        pair = [iv(*m) for m in re.findall(r'\[(0\.\d+), (0\.\d+)\]', line)]
        need(len(pair) == 2 + (key in GRID) and key not in given, key)
        given[key] = pair
    blind = {}
    for row in csv.DictReader((root / 'data/blind/results.csv').open()):
        key = (row['case'], int(row['k']))
        z = iv(row['lower'], row['upper'])
        if int(row['grid_bits']):
            need(key in GRID and len(blind[key]) == 2, ('grid', key))
            blind[key].append(z)
        else:
            need(key not in blind, key)
            blind[key] = [z, iv(row['complement_lower'], row['complement_upper'])]
    return given, blind


def check(given, blind):
    roster = {(c, k) for c in CASES for k in range(1, 20)}
    need(set(given) == roster and set(blind) == roster, 'roster of 95')
    rows = []
    for key in sorted(roster, key=lambda x: (CASES.index(x[0]), x[1])):
        a, b = given[key], blind[key]
        need(len(a) == len(b), key)
        for run in (a, b):
            need(run[0] == (1 - run[1][1], 1 - run[1][0]), ('complement', key))
            need(run[0][0] > Q(1, 2), ('zero bias', key))
        for t in range(len(a)):
            need(sub(b[t], a[t]), ('containment', key, t))
        rows.append((key, a, b))
    for key, (lo, hi) in EXTERNAL.items():
        ref = iv(lo, hi)
        need(sub(ref, given[key][0]), ('external inside supplied', key))
        need(max(ref[0], blind[key][0][0]) <= min(ref[1], blind[key][0][1]),
             ('external meets blind', key))
    need(sub(iv(*RINGER_ONE), iv(*PHASE17)), 'Phase 17 model interval')
    for key, c in CEILING.items():
        need(given[key][2][1] < Q(c) and blind[key][2][1] < Q(c), ('ceiling', key))
    return rows


def dec(x, places=12):
    n = x * 10 ** places
    need(n.denominator == 1, 'decimal')
    return '0.' + str(n.numerator).zfill(places)


def main():
    given, blind = load()
    if '--negative' in sys.argv:
        failures = 0
        tampered = {k: list(v) for k, v in blind.items()}
        lo, hi = tampered[('plus', 1)][0]
        tampered[('plus', 1)][0] = (lo - Q(1, 10 ** 12), hi)   # widen past complement
        try:
            check(given, tampered)
        except Reject as e:
            print('REJECTED as required:', e)
            failures += 1
        tampered = {k: list(v) for k, v in blind.items()}
        tampered[('odd', 7)][0] = (Q(1, 2) - Q(1, 10 ** 9), Q(1, 2))  # no zero bias
        tampered[('odd', 7)][1] = (Q(1, 2), Q(1, 2) + Q(1, 10 ** 9))
        try:
            check(given, tampered)
        except Reject as e:
            print('REJECTED as required:', e)
            failures += 1
        need(failures == 2, 'a deliberate negative was accepted')
        print('PASS negatives 2/2')
        return
    rows = check(given, blind)
    out = csv.writer(sys.stdout, lineterminator='\n')
    if '--csv' in sys.argv:
        out.writerow(['case', 'k', 'supplied_p0_lo', 'supplied_p0_hi',
                      'blind_p0_lo', 'blind_p0_hi', 'blind_p1_lo', 'blind_p1_hi',
                      'blind_inside_supplied', 'blind_D_lo', 'blind_D_hi'])
        for (c, k), a, b in rows:
            d = [dec(b[2][0]), dec(b[2][1])] if len(b) == 3 else ['', '']
            out.writerow([c, k, dec(a[0][0]), dec(a[0][1]), dec(b[0][0]), dec(b[0][1]),
                          dec(b[1][0]), dec(b[1][1]), 'yes'] + d)
        return
    for (c, k), a, b in rows:
        if k == 1 or (c, k) in GRID:
            print(c, k, ' '.join('[%s,%s]' % (dec(x), dec(y)) for x, y in b))
    print('pairs', len(rows), 'zero', len(rows), 'one', len(rows), 'discrepancy', len(GRID))
    print('min blind lower zero', dec(min(b[0][0] for _, _, b in rows)))
    print('PASS 95/95 zero, 95/95 one, 3/3 discrepancy by full containment')


if __name__ == '__main__':
    try:
        main()
    except Reject as e:
        print('FAIL', e)
        sys.exit(1)

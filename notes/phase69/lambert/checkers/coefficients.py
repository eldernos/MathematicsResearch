"""Independent check of the geometric and signed divisor expansions.

Usage:  python3 -I -B checkers/coefficients.py [N]

For each of the five series the coefficient of B^(-m) is computed directly
from the definition (expand every summand of the ORIGINAL index n as a
geometric series) and compared with the multiplicative table used by
lean/Five.lean for m = 2^v q, q odd:

  series            H(v) at 2              G(j) at odd p
  ordinary          v+1                    j+1
  odd indices       1                      j+1
  plus              1-v                    j+1
  squarefree        2^[v>0]                2^[j>0]
  squarefree plus   1, 0, -2 (v=0,1,>=2)   2^[j>0]

It also checks the zero-mark density (1/4 in the two plus rows, so the
nonzero intensity is 3/(4k) instead of 1/k), and the floor convention for
negative carries. Three deliberately wrong variants must be rejected.
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4096
CASES = ['ordinary', 'odd', 'plus', 'squarefree', 'squarefree_plus']


def factor(m):
    f, p = {}, 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def squarefree(n):
    return all(e == 1 for e in factor(n).values())


def direct(case, m):
    """Coefficient of B^(-m) obtained from the definition."""
    total = 0
    for n in range(1, m + 1):
        if m % n:
            continue
        if case == 'odd' and n % 2 == 0:
            continue
        if case in ('squarefree', 'squarefree_plus') and not squarefree(n):
            continue
        j = m // n
        total += (-1) ** (j - 1) if case in ('plus', 'squarefree_plus') else 1
    return total


def H(case, v):
    return {'ordinary': v + 1, 'odd': 1, 'plus': 1 - v,
            'squarefree': 1 if v == 0 else 2,
            'squarefree_plus': 1 if v == 0 else (0 if v == 1 else -2)}[case]


def G(case, j):
    if case in ('squarefree', 'squarefree_plus'):
        return 1 if j == 0 else 2
    return j + 1


def table(case, m, h=H):
    f = factor(m)
    out = h(case, f.pop(2, 0))
    for j in f.values():
        out *= G(case, j)
    return out


def agree(h=H, exponent_restriction=False):
    for case in CASES:
        for m in range(1, N + 1):
            want = direct(case, m)
            if exponent_restriction and case.startswith('squarefree'):
                # Wrong: restrict the expanded exponent m instead of the divisor n.
                base = 'plus' if case.endswith('plus') else 'ordinary'
                want = direct(base, m) if squarefree(m) else 0
            if want != table(case, m, h):
                return (case, m, want, table(case, m, h))
    return None


def main():
    bad = agree()
    assert bad is None, ('table disagrees', bad)
    assert direct('squarefree_plus', 4) == -2 and direct('squarefree_plus', 2) == 0
    assert direct('plus', 2) == 0 and direct('plus', 4) == -1
    for case in CASES:
        zeros = sum(direct(case, m) == 0 for m in range(1, N + 1))
        expected = N // 2 - N // 4 if 'plus' in case else 0
        assert zeros == expected, (case, zeros, expected)
    # floor carries: pairs (-2,-1) both give -1; truncation toward zero would not.
    assert [(-2) // 2, (-1) // 2, (-3) // 2] == [-1, -1, -2]
    assert int(-3 / 2) != (-3) // 2
    print('PASS coefficient tables for m <= %d in all five series' % N)
    print('PASS m=4 squarefree plus -2, m=2 zero; zero density 1/4 in both plus rows')

    negatives = 0
    wrong_sign = lambda c, v: (2 if (c == 'squarefree_plus' and v >= 2) else H(c, v))
    off_by_one = lambda c, v: (2 - v if c == 'plus' else H(c, v))
    for name, kw in [('wrong sign at v>=2 in squarefree plus', dict(h=wrong_sign)),
                     ('off-by-one plus factor 2-v', dict(h=off_by_one)),
                     ('squarefree restriction on exponent, not divisor',
                      dict(exponent_restriction=True))]:
        bad = agree(**kw)
        assert bad is not None, ('deliberate negative accepted', name)
        print('REJECTED as required:', name, 'first mismatch', bad)
        negatives += 1
    print('PASS negatives %d/3' % negatives)


if __name__ == '__main__':
    main()

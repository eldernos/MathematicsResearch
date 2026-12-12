"""Replay the moving-cut Pell numerator, linked norms, and covering tests."""

import ast
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import sys


def check(condition, label):
    if not condition:
        raise ValueError(label)


def audit(source):
    banned = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "forbidden AST node")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in banned, "inexact literal")
        for key in ("id", "attr", "arg", "name", "asname", "module"):
            name = getattr(node, key, None)
            if isinstance(name, str):
                check(banned.isdisjoint(name.split(".")), "inexact identifier")


def check_audit():
    audit(Path(__file__).read_bytes())
    specimens = ("1.0", "1j", "float(1)", "complex(1)", "value.float()",
                 "1 / 2", "assert True", "import math as float", "def f(complex): pass")
    for source in specimens:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("audit accepted a negative fixture")
    return len(specimens)


def ilog(value, base):
    lo, hi = 0, value.bit_length()
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if base**mid <= value:
            lo = mid
        else:
            hi = mid
    return lo


def pell(d, index):
    p, q = 1, 0
    a, b = isqrt(d), 1
    while index:
        if index % 2:
            p, q = a*p + d*b*q, b*p + a*q
        index //= 2
        a, b = a*a + d*b*b, 2*a*b
    return p, q


def trits(value, length):
    digits = []
    for _ in range(length):
        value, digit = divmod(value, 3)
        digits.append(str(digit))
    return "".join(reversed(digits))


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def valuation3(value):
    check(value > 0, "positive valuation argument")
    order = 0
    while value % 3 == 0:
        value //= 3
        order += 1
    return order


class Branch:
    def __init__(self, d, k, P, q, m, h):
        self.d, self.k, self.m, self.h = d, k, m, h
        self.P, self.q, self.T = P, q, 2*P-h
        self.sigma = (-1)**k
        self.p, self.Q = 2*P*P-self.sigma, 2*P*q
        self.v = valuation3(self.Q)
        self.R = self.Q // 3**self.v
        self.admissible = self.p + isqrt(d)*self.Q
        check(h <= 2*P < 3*h and self.T % 2 == 1, "moving anchor")
        check(P*P-d*q*q == self.sigma, "half norm")
        check(self.p*self.p-d*self.Q*self.Q == 1, "full norm")
        lift = self.sigma + 2*q*((-self.sigma*pow(q, -1, P)) % P)
        check(lift % self.Q == self.p % self.Q
              and (self.p+self.sigma) % (2*P) == (self.p-self.sigma) % (2*q) == 0,
              "prescribed CRT classes")
        check((h+self.T)*self.p == 2*d*q*self.Q + 2*P*self.sigma, "signed shorter lift")

    def cut(self, scale):
        quotient, residue = divmod(scale*self.p, self.Q)
        check(scale < self.Q*self.admissible, "signed error below one")
        numerator = 2*self.p*scale*residue-residue**2-scale**2
        check(numerator != 0, "irrational floor boundary")
        wrap = numerator < 0
        prefix = quotient-wrap
        lifted = residue+self.Q*wrap
        norm, remainder = divmod(2*self.p*scale*lifted-lifted**2-scale**2, self.Q**2)
        check(remainder == 0 and 0 < norm < 2*prefix+1, "signed lifted norm")
        check(scale*self.p == self.Q*prefix+lifted, "numerator lift")
        return prefix, norm, residue, wrap

    def common_depth(self):
        return ilog(isqrt(self.q // (10*self.T)), 3)

    def phase(self, scale):
        return Fraction(scale*self.p % self.Q, self.Q)

    def error(self, scale):
        return Fraction(scale, self.Q*self.admissible)


def moving_branch(d, k):
    P, q = pell(d, k)
    m = ilog(2*P, 3)
    return Branch(d, k, P, q, m, 3**m)


def direct_prefix(d, scale):
    return isqrt(d*scale*scale)


def verify_link(branch, offsets, grid_depth, terminal, length):
    d, m, h = branch.d, branch.m, branch.h
    start, end, after = offsets
    j, ell = end-start, after-end
    scale, A, B = h*3**start, 3**j, 3**ell
    p0, D0, a0, wrap0 = branch.cut(scale)
    p1, D1, a1, wrap1 = branch.cut(A*scale)
    p2, D2, a2, wrap2 = branch.cut(B*A*scale)
    for offset, prefix in zip(offsets, (p0, p1, p2)):
        check(prefix == terminal // 3**(length-offset), "independent terminal floor")
    word = p2-B*p1
    check(p1 == A*p0+2 and word in (1, 2), "two successive nonzero gaps")
    c0, c1, c2 = a0+branch.Q*wrap0, a1+branch.Q*wrap1, a2+branch.Q*wrap2
    check(c1 == A*c0-2*branch.Q and c2 == B*c1-word*branch.Q, "Pell numerator links")
    check(D1 == A*A*D0-4*A*p0-4 and D2 == B*B*D1-2*B*word*p1-word**2,
          "linked norm identities")
    check(2*(D2-B*B*D1)-B*word*(D1-A*A*D0) == -2*word*(2*B+word),
          "three-cut elimination")
    K = A*D0-4*p0
    check(D1+4 == A*K and K > 0 and K % 3 != 0 and D0 % 3 == 2,
          "exact three-adic orders")
    check((B*D1)**2 < 36*d*(A*scale)**2, "strict next-gap bound")
    b = m+start-j
    if end <= grid_depth:
        grid = 3**end
        shorter = grid*branch.T
        ceiling = direct_prefix(d, shorter)+1
        check(p1 == 2*d*branch.q*grid-ceiling == A*scale*branch.p//branch.Q,
              "same integer lift at the return")
        denominator = 25*shorter
        check(d*(denominator*A*scale)**2 > (denominator*p1+2)**2,
              "positive tail above transferred lower bound")
        check(ell <= b-int(d == 5), "certified return gap ceiling")
    if j < 3:
        return False
    scale_down, scale_up = 3**max(b, 0), 3**max(-b, 0)
    g = gcd(D0, 4)
    U, V = scale_up*D0//g, 4*scale_down//g
    E = U*U-d*V*V
    check(gcd(U, V) == 1 and E > 0, "positive primitive upper norm")
    check(E*g*g*(A-4)*B < 60*d*A*scale_down**2, "strict upper norm ceiling")
    if b < 0 or ell < b+(3 if d == 5 else 2):
        return False
    check(end > grid_depth, "floor lock outside certified grid")
    h_small = 3**b
    ceiling = direct_prefix(d, 4*h_small)+1
    check(ceiling == D0, "backward ceiling lock")
    prefix = direct_prefix(d, h_small)
    check(prefix == (D0-1)//4, "backward floor lock")
    if b >= 1 and (d == 5 or p0 % 2):
        check(prefix % 3 == 1, "backward trit 1")
    if d == 2 and b >= 2 and p0 % 2 == 0 and p0 % 9 in (2, 7):
        check(prefix % 9 == 3, "backward word 10")
    if d == 2 and p0 % 4 == 2:
        check(prefix % 2 == 1 and "1" in trits(p0, j), "parity forces an intervening 1")
    return True


def check_window(branch, length=96):
    h, d, T = branch.h, branch.d, branch.T
    cover_length = 4*ilog(branch.R, 81)
    length = min(length, cover_length)
    depth = branch.common_depth()
    mesh = 3**depth
    anchor = direct_prefix(d, h)
    terminal = direct_prefix(d, h*3**length)
    shorter_cell = mesh*(direct_prefix(d, T)+1)-direct_prefix(d, mesh*T)-1
    check(shorter_cell == direct_prefix(d, mesh*h)-mesh*anchor
          == mesh*(h*branch.p % branch.Q)//branch.Q, "common signed prefix")
    reduced = (pow(3, branch.m-branch.v, branch.R)*branch.p) % branch.R
    check(3**branch.v*reduced == h*branch.p % branch.Q, "actual saturated numerator")
    check(branch.cut(h)[0] == anchor, "lifted anchor floor")
    words = trits(terminal, length)
    positions = [i for i, digit in enumerate(str(anchor % 3)+words) if digit != "0"]
    links = certified = triggers = 0
    for start, end, after in zip(positions, positions[1:], positions[2:]):
        if words[end-1] != "2":
            continue
        triggers += verify_link(branch, (start, end, after), depth, terminal, length)
        links += 1
        certified += end <= depth
    edge = h*3**cover_length
    check(edge < branch.Q*branch.admissible, "signed non-unit horizon")
    check(branch.cut(edge)[0] == direct_prefix(d, edge), "full-horizon signed floor")
    return links, certified, triggers


def raw_residue(branch, scale, expected=None):
    prefix, _, _, _ = branch.cut(scale)
    if expected is None:
        expected = direct_prefix(branch.d, scale)
    check(prefix == expected, "raw residue floor")
    return Fraction(pow(prefix, 2, scale), scale)


def in_union(value):
    return value <= Fraction(1, 20000) or Fraction(4, 81) <= value <= Fraction(1, 2)


def signed_wide_anchor(branch):
    z, error = branch.phase(branch.h), branch.error(branch.h)
    low, high = Fraction(2236067, 10**6), Fraction(2236068, 10**6)
    check(low**2 < 5 < high**2 and 0 < z-error, "signed raw band bracket")
    lower = 2*low*(z-error)-z*z*Fraction(1, branch.h)
    upper = 2*high*z
    integer = lower//1
    check(integer+Fraction(1, 2) < lower <= upper < integer+Fraction(77, 81),
          "signed Pell bracket lies in one raw-wide inverse branch")
    return trits(direct_prefix(5, 9*branch.h), 2)


def check_guard(branch):
    d, m, h, T = branch.d, branch.m, branch.h, branch.T
    q, R = branch.q, branch.R
    J = ilog(R, 81)
    f = min(J, branch.common_depth()//4)
    head = (81**f*(h*branch.p % branch.Q))//branch.Q
    for index in range(f):
        check(head//81**index % 81 not in (11, 12), "test row avoids earlier cover hit")

    B = isqrt(q//(20*T))
    M = B*(B+3)//2
    g = ilog(2*M+1, 79)+1
    r0 = 4*(f+g)
    r = r0+4
    a = m+r
    b = a//2
    first = ((3*a//4, 3*a//4), (a-b, b+3))
    lengths = tuple(ceil_div(r+j+ell, 4) for j, ell in first)
    check(81**(f+g) <= 10*T and max(lengths) <= J, "guard and pattern fit")
    check(first[0][1] > 2*(a-first[0][0])+5 and 3 <= b <= m,
          "disjoint upper-norm and backward-lock templates")
    lower = ceil_div(4*3**b*branch.p, branch.Q)
    check(4*h < branch.admissible and lower == direct_prefix(d, 4*3**b)+1,
          "actual Pell numerator reads the required ceiling")
    anchor = branch.cut(h)[0]
    square = d*(h*3**r)**2-lower
    candidate = isqrt(square)
    mesh = 81**(f+g)
    ceiling_tail = candidate % (81*mesh) if candidate**2 == square else -1
    if ceiling_tail >= 0 and candidate//(81*mesh) != anchor:
        ceiling_tail = -1
    guard_count = ceiling_matches = 0
    admissible = tuple(i for i in range(81) if i not in (11, 12))
    for blocks in product(admissible, repeat=g):
        cell = head
        for block in blocks:
            cell = 81*cell+block
        if any(ceil_div(cell*den, mesh) <= (cell+1)*den//mesh for den in range(1, B+1)):
            continue
        guard_count += 1
        ceiling_matches += 81*cell+2 == ceiling_tail
    check(guard_count >= 79**g-2*M and ceiling_matches <= 1, "guard counts and uniqueness")
    return f, g, B, guard_count, ceiling_matches, J, lengths


def family_census(lines):
    rows = {}
    for d in (2, 5):
        a = isqrt(d)
        P, q, m, h = 1, 0, 0, 1
        qualified = balanced = links = certified = triggers = 0
        raw_hits = []
        for k in range(1, 16001):
            P, q = a*P+d*q, P+a*q
            while 3*h <= 2*P:
                m, h = m+1, 3*h
            T = 2*P-h
            if k*T > 3*P or 20*T > q:
                continue
            branch = Branch(d, k, P, q, m, h)
            check((P, q) == pell(d, k), "independent Pell powering")
            check(branch.m >= branch.v and 3**branch.v <= 18*k, "saturated valuation bound")
            check(h < branch.Q and h*20*T < branch.Q,
                  "unit loses the b=1 separation and the non-wrap numerator")
            check((1+branch.sigma) % (2*P) or (1-branch.sigma) % (2*q), "unit loses CRT signs")
            if d == 5 and in_union(raw_residue(branch, h)):
                raw_hits.append((k, m, signed_wide_anchor(branch)))
            x, y, z = check_window(branch)
            links, certified, triggers = links+x, certified+y, triggers+z
            qualified += 1
            balanced += 4*k*T >= P
            rows[d, k] = branch
        check(qualified == 9, "qualifying index count")
        lines.append(f"d={d} k=1..16000 selected={qualified} balanced={balanced}: "
                     f"links={links} grid-terminal={certified} triggers={triggers}")
        if d == 5:
            check(raw_hits == [(6155, 8088, "10"), (14281, 18766, "01")], "raw-union anchor census")
            lines.append(f"d=5 genuine raw-union anchors: {raw_hits}")
    return rows


def check_controls(rows, lines):
    joint = rows[2, 885]
    z, e = joint.phase(joint.h), joint.error(joint.h)
    check(joint.m == 710 and Fraction(19, 27) < z-e and z < Fraction(13, 18),
          "signed joint witness at cut 710")
    check(trits(direct_prefix(2, 27*joint.h), 3) == "201"
          and trits(direct_prefix(2, 54*joint.h), 3) == "102", "joint words")
    wide = rows[5, 363]
    scale = wide.h*3**8
    z = wide.phase(scale)
    check(wide.m == 477 and 11 <= (81*z)//1 <= 12 and wide.error(scale) < Fraction(1, 128)
          and in_union(raw_residue(wide, scale)), "genuine aligned union hit")
    lines.append("genuine controls: d=2 cut=710 words=201,102; d=5 cut=485 aligned wide hit")

    dense = moving_branch(5, 373277)
    check(dense.m == 490506 and dense.common_depth() == 4 and dense.k*dense.T <= 3*dense.P
          and 20*dense.T <= dense.q, "large selected common cell")
    terminal = direct_prefix(5, dense.h*3**10)
    shorter = 81*(direct_prefix(5, dense.T)+1)-direct_prefix(5, 81*dense.T)-1
    check(shorter == terminal//3**6 % 81 == (81*dense.phase(dense.h))//1 == 24,
          "genuine dense word 0220 on the same Pell branch")
    local = trits(terminal, 10)
    avoids = tuple(r for r in range(5)
                   if not in_union(raw_residue(dense, dense.h*3**r, terminal//3**(10-r))))
    check(avoids == (0, 1, 2), "genuine raw-avoiding initial cuts")
    unit = Fraction(dense.h, dense.Q)
    check((81*unit)//1 == 0 and 10*dense.T*unit < 1, "unit fails transfer at large row")
    lines.append(f"d=5 cut=490506 true={local} shared=0220 unit=0000 raw-avoiding offsets={avoids}")
    lines.append(f"d=5 guard k=373277 (f,g,B,guards,ceiling,J,depths)={check_guard(dense)}")

    wrap = moving_branch(5, 2)
    scale = 3**8
    prefix, _, _, corrected = wrap.cut(scale)
    check(corrected and prefix == direct_prefix(5, scale) == scale*wrap.p//wrap.Q-1,
          "explicit downward floor correction")
    lines.append("signed floor correction: d=5 k=2 cut=8 subtracts one from rational floor")

    short = moving_branch(5, 3)
    check((short.p, short.Q, short.m) == (2889, 1292, 3) and 20*short.T > short.q,
          "genuine early convergent outside the shortening filter")
    visits, residue, step = [], short.p % short.Q, 0
    while step == 0 or residue != short.p % short.Q:
        if Fraction(1, 8) <= Fraction(residue, short.Q) <= Fraction(1, 6):
            visits.append(step)
        check(step < short.Q, "finite modular cycle")
        residue, step = 3*residue % short.Q, step+1
    check(step == 144 and visits == [16, 113, 115, 122] and ilog(short.Q**2, 3) == 13,
          "early convergent wide-phase miss")
    lines.append(f"2889/1292: period={step} J5 offsets={visits} enlarged cutoff=13")


def check_ba267():
    sizes = (2, 4, 12, 32)
    for k in sizes:
        anchor, stop = 6*k, 8*k
        support = (*range(2, 2*k+1, 2), anchor)
        h = 3**anchor
        p = sum(2*3**(anchor-i) for i in support)
        head = sum(4*3**(anchor-i-j) for i in support for j in support if i+j <= anchor)
        check(Fraction(p*p-h*head, h) == 1-Fraction(1, 3**(2*k))+Fraction(4, h),
              "BA-267 truncated square")
        linear = (-1-head)*pow(p, -1, h) % h or h
        constant, rem = divmod(1+linear*p+head, h)
        check(rem == 0 and constant > 0, "BA-267 varying polynomial")
        carry = 1
        for cut in range(anchor, stop+1):
            scale = 3**cut
            prefix = p*3**(cut-anchor)
            norm = constant*scale*scale-linear*prefix*scale-prefix*prefix
            check(0 < norm < linear*scale+2*prefix+1, "BA-267 adjacent genuine floor signs")
            check(carry == (1 if (cut-anchor) % 2 == 0 else 3), "BA-267 alternating carry")
            carry = 3*carry-sum(4 for i in support for j in support if i+j == cut+1)
        check(36*5 < 3**(4*k), "BA-267 fails fixed-square positive-norm size")
    return sizes


def main():
    lines = [f"exact AST audit: {check_audit()} negative fixtures"]
    rows = family_census(lines)
    for k in (363, 14281):
        lines.append(f"d=5 guard k={k} (f,g,B,guards,ceiling,J,depths)={check_guard(rows[5, k])}")
    check_controls(rows, lines)
    lines.append(f"BA-267 genuine varying-quadratic floors and fixed-root exclusions: {check_ba267()}")
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()

"""Phase 80 E. Deterministic finite certificate. All inputs are below."""
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from math import comb, factorial, lcm
from sys import stdout


SAMPLES = (16, 64, 256)
LIMIT = max(SAMPLES)
FAC = [factorial(j) for j in range(LIMIT + 1)]
CASES = [(Q(t), Q(s)) for t in (0, 1) for s in (0, 1, -1)] + [(Q(1, 3), Q(-5, 7))]


def need(ok, context):
    if not ok:
        raise ArithmeticError(context)


def emit(line):
    stdout.buffer.write((line + "\n").encode("ascii"))


def outward(x, mode):
    with localcontext() as ctx:
        ctx.prec = 10
        ctx.rounding = mode
        return format(Decimal(x.numerator) / Decimal(x.denominator), "E")


def interval(lo, hi):
    need(lo <= hi, "reversed interval")
    return f"[{outward(lo, ROUND_FLOOR)}, {outward(hi, ROUND_CEILING)}]"


def prefix(lo, hi):
    need(0 <= lo < hi and lo // 1 == hi // 1, "integer part")
    scale, digits = 1, 0
    while (10 * scale * lo) // 1 == (10 * scale * hi) // 1:
        scale *= 10
        digits += 1
    return digits, str((scale * lo) // 1)


def at(seq, n):
    return seq[n] if n >= 0 else Q(0)


def a_closed(j):
    return Q(2**j, (2*j + 1) * comb(2*j, j))


def reference():
    # Consecutive alternating sums, and a separate positive Wallis sum.
    upper = sum(Q((-1)**k, FAC[k]) for k in range(121))
    lower = upper - Q(1, FAC[121])
    wallis = sum(a_closed(j) for j in range(513))
    return lower**2, upper**2, lower*wallis, upper*(wallis + Q(1, 2**512))


def base_sequences():
    a, h, exp = [], [], []
    for n in range(LIMIT + 1):
        a.append(Q(n, 2*n+1) * a[-1] if n else Q(1))
        need(a[n] == a_closed(n), ("Wallis", n))
        exp.append(Q((-1)**n, FAC[n]))
        h.append((exp[n] + (n-2)*at(h, n-1) + at(h, n-2)) / (2*n+1))
    need(h[:3] == [1, Q(-2, 3), Q(3, 10)], "initial values")
    return a, h, exp


def run(t, s, a, h, exp, ref):
    el, eu, xl, xu = ref
    bl, bu = t + (1-t)*el, t + (1-t)*eu
    dl, du = t+s-eu, t+s-el
    poly = (2*s-t, t-3*s, s)
    b = [(1+t)*exp[k] - t*at(exp, k-1) + (poly[k] if k < 3 else 0)
         for k in range(LIMIT + 1)]
    bound = 27*(1+4*abs(t)) + sum(abs(v)*3**j for j, v in enumerate(poly))
    d_clear = lcm(t.denominator, s.denominator)
    total, common = Q(0), 1
    old = None
    emit(f"t={t} s={s} d={d_clear} B2={interval(bl, bu)} derivative={interval(dl, du)} M={bound}")
    for n in range(LIMIT + 1):
        common = lcm(common, 2*n, 2*n+1) if n else 1
        c = sum(b[k]*a[n-k] for k in range(n+1))
        from_h = (1+t)*h[n] - t*at(h, n-1)
        from_h += sum(v*at(a, n-j) for j, v in enumerate(poly))
        need(c == from_h, ("convolution", t, s, n))
        total += c
        need((d_clear*FAC[n]*common) % lcm(c.denominator, total.denominator) == 0,
             ("denominators", t, s, n))
        need(abs(c) <= bound*a[n], ("coefficient", n))
        radius = Q(bound, 2**n)
        need(total-radius <= xl <= xu <= total+radius, ("tail", t, s, n))
        if n not in SAMPLES:
            continue
        r = c/a[n]
        low, high = n*(r-bu), n*(r-bl)
        errors = max(abs(r-bl), abs(r-bu)), max(abs(low-du), abs(high-dl))
        if old:
            need(all(x < y for x, y in zip(errors, old)), ("sample trend", t, s, n))
        old = max(Q(0), bl-r, r-bu), max(Q(0), dl-high, low-du)
        if n == LIMIT:
            need(errors[0] < Q(1, 100) and errors[1] < Q(1, 20), "final errors")
            need(high < 2*dl or low > 2*du, "wrong derivative factor")
        need(xl > total, ("signed tail", n))
        left, right = xl-total, xu-total
        q = total.denominator
        need(q*left > 1, ("scaled residual", t, s, n))
        digits, head = prefix(2*(total-radius), 2*(total+radius))
        need((2*xl*10**digits)//1 == (2*xu*10**digits)//1 == int(head), "digits")
        emit(f"  n={n} ratio={interval(r,r)} correction={interval(low,high)}")
        emit(f"  den(c)={c.denominator} den(S)={q}")
        emit(f"  tail={interval(left,right)} den(S)*tail={interval(q*left,q*right)}")
        emit(f"  pi/e decimal places={digits} scaled floor={head}")


def main():
    need(prefix(Q(1199, 1000), Q(1201, 1000)) == (0, "1"), "boundary")
    need(prefix(Q(12, 10), Q(121, 100)) == (1, "12"), "closed endpoint")
    a, h, exp = base_sequences()
    ref = reference()
    need(1 < 2*ref[2] < 2*ref[3] < 2, "factor two")
    for t, s in CASES:
        run(t, s, a, h, exp, ref)
    emit(f"PASS {len(CASES)} cases, n=0..{LIMIT}, samples={SAMPLES}")


if __name__ == "__main__":
    main()

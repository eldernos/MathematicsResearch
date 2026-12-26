"""Independent midpoint proof. No imports from verify.py or certificate files."""
from fractions import Fraction as R
import sys


def check(ok):
    if not ok:
        raise ArithmeticError("failed cone test")


def evaluate(a, b, x, y, n):
    """Return 2*b*y*3**n times the signed partial sum at a/b, x/y."""
    v, w = a % b, x % y
    total = 0
    for _ in range(n):
        if 3*w <= y:
            h = -2*(a+b)*w
        elif 3*b*w <= (a+b)*y:
            h = (7*b-2*a)*w-3*b*y
        else:
            h = (2*a-b)*(y-w)
        sweep = v*(y-x) if v*y <= b*x else x*(b-v)
        total = 3*total + h + 2*sweep
        v, w = 3*v % b, 3*w % y
    return 3*total


# Fixed probes for lower bounds. No dependence on the optimizer search.
PROBES = [(1, 3), (2, 3), (54738, 177147), (46179, 177147), (20440, 177147),
          (538254, 1594323), (492643, 1594323), (14946229, 43046721), (5, 8)]


def low(a, b, n):
    values = [R(evaluate(a, b, x, y, n), 2*b*y*3**n) for x, y in PROBES]
    return max(values), -min(values)


def high(a, b, n):
    """Both maxima at fixed a/b via cones centred in ternary z intervals."""
    scale = 4*b*9**n
    pos = neg = 0
    for x, y in PROBES:
        value = evaluate(a, b, x, y, n)*scale//(2*b*y*3**n)
        pos, neg = max(pos, value), max(neg, -value)
    todo = [(0, 0, 1)]
    # Work with the same n terms at every node, including deep endpoint wraps.
    while todo:
        j, k, d = todo.pop()
        f = evaluate(a, b, 2*j+1, 2*d, n)*(3**n//d)
        err = (7*n+3)*(scale//(4*d))
        if k == n:
            pos, neg = max(pos, f+err), max(neg, err-f)
        elif f+err > pos or err-f > neg:
            todo.extend((3*j+i, k+1, 3*d) for i in range(3))
    return R(pos, scale), R(neg, scale)


def prove():
    m, e = R(14510, 100000), R(17388, 100000)
    peak = R(4902813, 10**7)
    for a, b, target, op in [(1813620, 4782969, R(14511, 100000), max),
                             (720608, 4782969, R(17389, 100000), sum),
                             (7, 8, R(49029, 100000), sum)]:
        pair = high(a, b, 16)
        check(op([x+R(3, 2*3**16) for x in pair]) < target*(1+R(a, b)))
    p, q = low(7, 8, 17)
    check(p+q-R(3, 3**17) > peak*R(15, 8))
    todo = [(0, 0), (1, 0)]
    leaves = 0
    while todo:
        j, n = todo.pop()
        check(n <= 22)
        d = 3**n
        a, b = 2*j+1, 2*d
        p, q = low(a, b, n)
        err = R(2*n+9, 4*d)
        y = 1+R(j+1, d)
        if q-err > m*y and max(q-err, p+q-2*err) > e*y:
            leaves += 1
        else:
            todo.extend((3*j+i, n+1) for i in range(3))
    print("minimum cover", leaves)
    todo = [(0, 0), (1, 0)]
    leaves = 0
    while todo:
        j, n = todo.pop()
        check(n <= 22)
        d = 3**n
        a, b = 2*j+1, 2*d
        if abs(R(a, b)-R(7, 8))+R(1, b) <= R(1, 10**6):
            leaves += 1
            continue
        p, q = high(a, b, n)
        if p+q+R(2*n+9, 2*d) < peak*(1+R(j, d)):
            leaves += 1
        else:
            todo.extend((3*j+i, n+1) for i in range(3))
    print("maximum cover", leaves)


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    prove()

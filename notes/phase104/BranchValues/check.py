"""Width-five necessary conditions. No zero-prefix inference."""
from itertools import product


def require(condition, message):
    if not condition:
        raise ValueError(message)


def first_failure(h):
    # The constant of h^j times its reciprocal is a squared coefficient sum.
    power = [1]
    for j in range(1, 18):
        row = [0] * (len(power) + 5)
        for i, a in enumerate(h):
            for k, b in enumerate(power):
                row[i+k] += a*b
        power = [a % 7 for a in row]
        if j % 2 and sum(a*a for a in power) % 7:
            return j
    return None


def second_failure(h):
    # Pack autocorrelation with shift five into integer limbs. At degree
    # j <= 17 the sum of all coefficients is at most 36^34 < 2^176.
    b = 1 << 176
    f = sum(x * b**i for i, x in enumerate(h))
    g = sum(x * b**i for i, x in enumerate(reversed(h)))
    a = f*g
    t = a
    for j in range(1, 18, 2):
        if ((t >> (176*5*j)) & (b-1)) % 7:
            return j
        t *= a*a
    return None


def check():
    require(36**34 < 2**176, "limb carry")
    counts = [0]*9
    survivors = []
    for rest in product(range(7), repeat=5):
        h = (1,) + rest
        stop = first_failure(h)
        require(stop == second_failure(h), "independent odd witness")
        for k in range(9):
            counts[k] += int(stop is None or 2*k+1 < stop)
        if stop is None:
            survivors.append(h)
            lags = [sum(x*y for x,y in zip(h,h[j:])) % 7 for j in range(6)]
            require(lags == [0,0,0,0,1,0], "autocorrelation")
    require(counts == [2352,452,70,70,46,38,20,20,4], "prefix counts")
    require(len(survivors) == 4 and all(h[-1] == 0 for h in survivors), "width")
    print("inputs", 7**5, "surviving odd tests 1..17", *counts)
    print("survivors", survivors)
    # Swapping to the reciprocal polynomial conjugates pi^r by (-1)^r.
    for u in range(1,7):
        c = pow(4,4,7)*pow(5**5*u**4,-1,7) % 7
        for sign in (-1,1):
            x = -4*pow(5*sign*u,-1,7) % 7
            require((5*sign*u*x + 4) % 7 == 0, "critical point")
            require(x**4*(sign*u*x+1) % 7 == c and (2*c) % 7, "opposite collision")
    print("six units, both parities: equal nonzero scaled residues")
    # A shorter prefix is insufficient. Test a deliberately wrong odd-parity sign.
    h = next((1,)+a for a in product(range(7), repeat=5)
             if a[-1] and first_failure((1,)+a) == 17)
    require(second_failure(h) == 17, "shortened sieve")
    require(all(pow(-u,4,7) != -pow(u,4,7) % 7 for u in range(1,7)), "sign flip")
    print("rejected order-15 cutoff at", h, "and reversed fourth-power sign")


if __name__ == "__main__":
    check()

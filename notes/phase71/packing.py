from itertools import product, accumulate
from functools import lru_cache

@lru_cache(None)
def families(n):
    # All packings on [0,n), generated from their final interval.
    return ((),) + tuple(p + ((a, b),) for b in range(1, n+1)
                         for a in range(b) for p in families(a))

def exact(j):
    return max(sum(max(0, j[a] - j[b] - 1) for a, b in p)
               for p in families(len(j)-1))

def dp(j, fee=1, restart=True):
    c, o = 0, j[0]
    for x in j[1:]:
        c = max(c, o-x-fee)
        o = max(o, (c if restart else 0)+x)
    return c

tot, bad_fee, bad_restart = 0, 0, 0
for n in range(7):
    for inc in product(range(-2, 3), repeat=n):
        j = tuple(accumulate(inc, initial=0))
        ans = exact(j)
        if ans != dp(j):
            raise ValueError((j, ans, dp(j)))
        bad_fee += (dp(j, fee=0) != ans)
        bad_restart += (dp(j, restart=False) != ans)
        tot += 1
if min(bad_fee, bad_restart) == 0:
    raise ValueError("undetected mutation")
print("paths", tot, "families at n=6", len(families(6)),
      "mismatches", 0, "fee mutations caught", bad_fee,
      "restart mutations caught", bad_restart)

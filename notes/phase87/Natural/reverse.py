"""Independent check of the decimal period certificate. Silent on success."""

from fractions import Fraction
from hashlib import sha256
from math import isqrt


def verify():
    stop = 10_020_000
    live = bytearray([1]) * stop
    for p in range(2, isqrt(stop - 1) + 1):
        if live[p]:
            live[p*p::p] = bytes((stop - 1 - p*p)//p + 1)

    bits = 13_760
    scale = 1 << bits
    tail = Fraction(0)
    count = 0
    for p in range(stop - 1, 9_999_999, -1):
        if live[p]:
            tail = Fraction(10**7, p) + tail / 10**8
            count += 1
    if count != 1242 or 2*scale >= 10**(8*count):
        raise ValueError("future tail not certified")
    total = int(tail * scale)
    S = terms = 0
    for p in range(9_999_999, 1, -1):
        if live[p]:
            k = len(str(p))
            S += k
            terms += 1
            if p not in (2, 5):
                residue = pow(10, (S + k - 1) % (p - 1), p)
                total += (residue << bits) // p
    if (S, terms) != (4_562_537, 664_579):
        raise ValueError("wrong cut")

    lo = total % scale
    hi = lo + terms + 2
    a = 10**4128 * lo // scale
    if hi >= scale or 10**4128 * hi // scale != a:
        raise ValueError("ambiguous word")
    word = str(a).zfill(4128)
    if sha256(word.encode("ascii")).hexdigest() != (
        "730ade8b30b9105a840e857b6ebeba4f7f69463c7ca7333c7046a759e124eb17"
    ):
        raise ValueError("wrong word")
    for h in range(1, 4097):
        if not any(word[-i-1] != word[-i-h-1] for i in range(5)):
            raise ValueError(("short suffix", h))
        if word[-32:] == word[-32-h:-h]:
            raise ValueError(("repeat", h))


if __name__ == "__main__":
    verify()

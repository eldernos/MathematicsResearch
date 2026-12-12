"""Exact common-shift checks for Phase 52, W2-Ex-Log. Run with python -I -B."""

import ast
import sys
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def require(test, where):
    if not test:
        raise ValueError(where)


def audit():
    tree = ast.parse(Path(__file__).read_bytes())
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Assert, ast.Div)), ("inexact syntax", node))
        if isinstance(node, ast.Constant):
            require(not isinstance(node.value, (float, complex)), "nonrational literal")
        if isinstance(node, ast.Call):
            require(getattr(node.func, "id", "") not in {"float", "complex"}, "cast")


def report(line):
    sys.stdout.buffer.write((line + "\n").encode("ascii"))


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def common(q, p):
    lo = (p + 1) // 2
    hi = min(p - 1, (3 * q - 5) // 2)
    return range(lo, hi + 1)


def powers3(limit):
    j = 3
    while j <= limit:
        yield j
        j *= 3


BITS = 7000
UNIT = 1 << BITS


def term_box(indices):
    """Enclose the unshifted sum at scale UNIT by outward integer rounding."""
    lo = 0
    hi = 0
    for j in indices:
        den = j << j
        lo += UNIT // den
        hi += (UNIT + den - 1) // den
    return lo, hi


def difference(a, b):
    return a[0] - b[1], a[1] - b[0]


def bin_index(box, n, bins):
    shift = BITS - 2 * n
    lo = (bins * box[0]) >> shift
    hi = (bins * box[1]) >> shift
    require(lo == hi, ("ambiguous bin", n, bins))
    return lo % bins


def residue(value, p):
    return value.numerator * pow(value.denominator, -1, p) % p


def cert_word(lo, hi):
    a = (16 * lo) // 1
    require(a == (16 * hi) // 1, "uncertain truncated word")
    return a % 16


def collision(table):
    total = sum(table)
    result = F()
    for v in range(16):
        row = table[v::16]
        count = sum(row)
        if count:
            result += F(sum(x * x for x in row), total * count)
    return result


def character_energy(table):
    """Compute F conjugate(F) in Z[zeta_16], using zeta_16**8 = -1."""
    energy = [0] * 8
    mixed = 0
    for h in range(1, 16):
        for g in range(16):
            coeff = [0] * 8
            for cell, count in enumerate(table):
                u, v = divmod(cell, 16)
                power = (h * u + g * v) % 16
                coeff[power % 8] += count if power < 8 else -count
            for i, a in enumerate(coeff):
                for j, b in enumerate(coeff):
                    power = (i - j) % 16
                    energy[power % 8] += a * b if power < 8 else -a * b
            mixed += int(g != 0)
    marginal = [sum(table[v::16]) for v in range(16)]
    parseval = 256 * sum(c * c for c in table) - 16 * sum(c * c for c in marginal)
    require(energy == [parseval] + [0] * 7 and mixed == 225, "Parseval")
    return parseval


def twisted_tests(rows, p, label):
    passes = 0
    designated = None
    for twist in range(p):
        table = [0] * 256
        for u, fine, a in rows:
            v = ((fine + 16 * (twist - 1) * a) // p) % 16
            table[16 * u + v] += 1
        q_value = collision(table)
        passes += int(12 * q_value < 1)
        if twist == 1:
            designated = q_value
            energy = character_energy(table)
            hits = sum(n for i, n in enumerate(table) if (i // 16 + i % 16) % 16 < 4)
    report(f"{label} p={p} N={len(rows)} twist1 hits={hits} "
           f"floor(1e6 Q)={int(10**6 * designated)} energy={energy} passing={passes}/{p}")
    return designated, hits


def actual_blocks(x, sbox, heads):
    rbox = difference(x, sbox)
    sampled = [(m, p) for m in range(1, 5) for p in range(3**m + 1, 3**(m+1)) if prime(p)]
    selected = [(5, 271), (6, 907), (7, 2731)]
    checked = 0
    empty = 0
    quantized = 0
    for m, p in sampled + selected:
        q = 3**m
        indices = common(q, p)
        require(list(indices) == [n for n in range((q + 1) // 2, (3 * q - 3) // 2)
                                  if (p + 1) // 2 <= n < p], "intersection endpoints")
        if not indices:
            empty += 1
            continue
        require(prime(p) and q < p < 3 * q, "fresh prime range")
        core = sum(F(1, j << j) for j in powers3(q))
        clock_origin = residue(q * core, q)
        stride = 3**((m + 1) // 2 - 1)
        step = pow(4, stride, q)
        require((step - 1)**2 % q == 0, "degree-one truncation")
        rows = []
        first = None
        for n in indices:
            k = 2 * n
            a = pow(2, k - p, p)
            head_s = (1 << k) * core
            clock = int(q * (head_s % 1))
            z, y = n % stride, n // stride
            # Use q*core (dyadic denominator), valid even at the class start z.
            clock_z = clock_origin * pow(4, z, q) % q
            require(clock == clock_z * (1 + y * (step - 1)) % q
                    and clock % 3 != 0, "core polynomial")
            u = 16 * clock // q
            require(u == bin_index(sbox, n, 16), "core word")
            tag = F(a, p)
            regular = heads[k] - tag - head_s
            require(regular.denominator % p != 0 and residue(p * (heads[k] - head_s), p) == a,
                    "remainder pole")
            # Add 20 terms of the actual E0 tail, bounding the rest by the full series.
            holes = set(powers3(k + 20))
            low = (regular + tag) % 1
            low += sum(F(1, (k+i) << i) for i in range(1, 21) if k+i not in holes)
            v = cert_word(low, low + F(1, (k + 21) << 20))
            require(v == bin_index(rbox, n, 16), "substituted remainder word")
            w = bin_index(x, n, 16)
            require((w - u - v) % 16 in (0, 1), "actual carry")
            if first is None and (u + v) % 16 < 4:
                first = (n, u, v, w)
            fine = bin_index(rbox, n, 16 * p)
            require(fine // p == v, "fine bin")
            rows.append((u, fine, a))
        checked += len(rows)
        if (m, p) in selected:
            actual, hits = twisted_tests(rows, p, "ln2")
            require(hits > 0, "finite protected witness")
            report(f"actual first protected (n,u,v,w)={first}")
            quantized += 225
            if m == 7:
                require(12 * actual < 1, "large actual window")
                ylo = (2 * UNIT) // 5
                proxy_box = difference((ylo, ylo + 1), sbox)
                proxy = [(u, bin_index(proxy_box, n, 16 * p), a)
                         for n, (u, _, a) in zip(indices, rows)]
                q_proxy, hits = twisted_tests(proxy, p, "2/5")
                require(4 * q_proxy >= 1 and hits == 0, "exceptional twist")
                quantized += 225
    report(f"actual prime windows={len(sampled)+len(selected)} empty={empty} "
           f"shift incidences={checked} mixed energies evaluated={quantized}")


# Bit j-41 is 1 exactly when the selected set G of W1-L2 section 5.3 contains j.
G_BITS = int(
    "7801fde5f8174fff800018018607ffffb7e5a1220fc019857fffc1b20077bffeaa7fe09ffff29287002f80df"
    "ffffe66818114619934003cc7dfc1501f6be27cc61947e8785cadec8d78affffffe0bffff9330439c9ffa205"
    "9ff87ffc1a19efffc475a42e6389f2808fc8f97ba7e1ffffa60482c095fe328a06e631faff3201a2279bdf1f"
    "80000216de7080780f987e3201801b0f5f3dd819d67fffe2627167dffded80000e2536db58001d30e7f5f503"
    "079ff77e5000227f4f481df5def280815467c9a817b8e7f1da002dafe6b0087fe6d03d02b03878019e1fd001"
    "c22f7fc3f9ff701ffe07ffffc358e091f9fda000039e5ff2265e7faff9cc865e53ffd7a9800079b01fe077fe"
    "64f0020977ffff86fd39afffe7742002054fffe26a057f90bd4001f607c027297fe7eb43fa08026427f97fe0"
    "75eaff5250160e5f4c0016532fa1f8ffffbc83802207ee7ac006fe7f491c1e0000b27fc3400652ff82400312"
    "befe689b921a7f09817ffffb8bc001f293fe000006a9cff99cc60e5bf80037fac5009dfff92d080032afb770"
    "01ed6383a0070bf7f9f86f979e1f9ffd06197fff878102c69b99000003c38fc3010455e920c607fe1e01ff1d"
    "a8005d7fe09015bffb3f40611fbfd00013d5f906197ffe0601fe03e00002733ef4660c5779fd3409fbfff9ef"
    "b06001a073ff862300ef83f0f807eff3800bb3fc274c002f821a001e37f9e1e985c07e60003999bffff8279f"
    "ff9d0d000475ffe9466f01e856ffe4184b8ffa7c11e006500781fa1fffe6d807e7e7e00002ad1ffffedee1ff"
    "efe3169bf800240e9bfd6e017dd679985787fbffe001f840000bb019847e0f7ffeea60aa47d474043fff37cf"
    "8500001a6427c618587e4d29ff868457ffe89301231bffffea8500575f9d14785fb001e453fb906bbde001e0"
    "3fa1601f80ed000813f1ef07fffe72e8675d7f3c01e04f80784bf80001d7e99520771df88ee1dfff2e1a0070"
    "177e1ae80dd9f14045aef21f615c0995a7fff5e4693e0a11a26f5f5c0607787670168cef30016b77bc787c4b"
    "c763fed1a0018aefffe01b83e57ef8c40e7ba7c93fffed2005729fb64227e7f6060023e144ffeec8e81e8b7a"
    "2222ede7c780fffe0230767e045fefe921f7929904eb8ef36f000", 16)


def subsum_checks(sbox, heads):
    chosen = {j for j in range(41, 6621) if G_BITS & (1 << (j - 41))}
    holes = set(powers3(6620))
    require(len(chosen) == 3362 and not chosen & holes and G_BITS.bit_length() <= 6580,
            "subsum mask")
    keep = (set(range(1, 41)) - holes) | chosen
    rbox = term_box(sorted(keep))
    ybox = sbox[0] + rbox[0], sbox[1] + rbox[1]
    digits = [bin_index(ybox, n, 4) for n in range(24, 3290)]
    require([digits.count(j) for j in range(4)] == [0, 1425, 498, 1343], "G word")
    for n in range(24, 3288):
        require((bin_index(sbox, n, 16) + bin_index(rbox, n, 16)) % 16 >= 4, "G protection")
    for p, wanted in ((47, False), (53, True)):
        require((p in keep) == wanted, "G tag selection")
        indices = common(27, p)
        for n in indices:
            k = 2 * n
            natural = sum(F(1 << (k-j), j) for j in keep if j <= k)
            pole = residue(p * natural, p)
            require(pole == (pow(2, k-p, p) if wanted else 0), "G canonical pole")
            require((1 << k) * ybox[1] < UNIT * heads[k], "G below anchored head")
        report(f"G p={p} n={indices.start}..{indices.stop-1} pole={int(wanted)} protected=0")

    omitted = (42, 43, 48, 56, 59, 60)
    deficit = sum(F(1, j << j) for j in omitted)
    require(residue(deficit, 61 * 67) == 0, "two natural lifts")
    sub = term_box(omitted)
    return deficit, sub


def natural_example(x, sbox, heads, denoms, deficit, sub):
    ybox = difference(x, sub)
    rbox = difference(ybox, sbox)
    yhead = F()
    for k in range(1, 133):
        yhead *= 2
        if k not in (42, 43, 48, 56, 59, 60):
            yhead += F(1, k)
        if k >= 60:
            require(yhead == heads[k] - (1 << k) * deficit, "inherited exact tail")
            for r in (61, 67):
                if r <= k < 2*r:
                    require((denoms[k] * (yhead-heads[k])) % (r*r) == 0, "natural head lift")
    for p in (61, 67):
        for n in common(27, p):
            require((bin_index(sbox, n, 16) + bin_index(rbox, n, 16)) % 16 >= 4,
                    "natural same-shift carry")
    digits = "".join(str(bin_index(ybox, n, 4)) for n in range(31, 40))
    require(digits == "123132112", "natural countermodel digits")
    report(f"cofinite subsum primes=61,67 lifted orders=60..132 digits32..40={digits}")


def band_examples(x, sbox, heads, denoms):
    p, q = 271, 277
    s, end = p - 1, 2 * q - 2
    band = [r for r in range(p, q + 1) if prime(r)]
    scale = F(prod(band), denoms[s])
    require((1 << (end-s+1)) * (end+3)**4 * scale <= 3, "band spacing")
    fixed = (2 * UNIT) // 5
    prefix = 0
    for i in range(1, BITS // 4 + 1):
        prefix = 16 * prefix + (9 if isqrt(i)**2 == i else 6)
    for name, ybox in (("2/5", (fixed, fixed + 1)), ("square-pairs", (prefix, prefix+1))):
        diff = difference(ybox, x)
        indices = [F((1 << s) * d, UNIT) * F(scale.denominator, scale.numerator) // 1 for d in diff]
        require(indices[0] == indices[1], "initial proxy determined")
        delta = indices[0] * scale
        proxy = heads[s] + delta
        rbox = difference(ybox, sbox)
        lifts = 0
        for k in range(s, end+1):
            require(proxy - heads[k] == (1 << (k-s)) * delta, "proxy recurrence")
            require((proxy * denoms[k]).denominator == 1, "integer lattice")
            lo = F(ybox[0], 1 << (BITS-k)) - proxy
            hi = F(ybox[1], 1 << (BITS-k)) - proxy
            require(F(1, k+2) < lo <= hi < F(1, k+1)-F(1, (k+2)*(k+3)), "two tail margins")
            for r in band:
                if r <= k < 2*r:
                    require((denoms[k] * (proxy-heads[k])) % (r*r) == 0, "band proxy lift")
                    lifts += 1
            proxy = 2 * proxy + F(1, k+1)
        for r in band:
            table = [0] * 256
            for n in common(243, r):
                u, v = bin_index(sbox, n, 16), bin_index(rbox, n, 16)
                w = bin_index(ybox, n, 16)
                require((w-u-v) % 16 <= 1 and (u+v) % 16 >= 4, "band proxy carry")
                table[16*u+v] += 1
            require(collision(table) >= F(1, 4 if name == "2/5" else 6), "proxy Q lower bound")
        report(f"band {name} primes={band} lifts={lifts} protected=0")


def slope_classes():
    cases = 0
    for m in range(2, 14):
        q = 3**m
        j = (m + 1) // 2
        stride, d = 3**(j-1), 3**(m-j)
        c = (pow(4, stride, q) - 1) // (3**j)
        require(c % 3 != 0, "unit slope multiplier")
        for h in (1, 2, 3, 9, 16):
            factor = gcd(h, d)
            modulus = d // factor
            if modulus == 1:
                continue
            counts = [0] * modulus
            for z in range(stride):
                slope = (h // factor) * c * 2 * pow(4, z, modulus) % modulus
                counts[slope] += 1
            require(set(counts) == {0, 3 * stride // modulus} and counts[0] == 0,
                    "slope classes and multiplicities")
            cases += 1
    report(f"nontrivial incomplete-core slope laws={cases}")


def main():
    audit()
    xlo, xhi = term_box(range(1, BITS + 1))
    slo, shi = term_box(powers3(BITS))
    x, sbox = (xlo, xhi + 1), (slo, shi + 1)
    heads, denoms = [F()], [1]
    for k in range(1, 2 * 2731):
        heads.append(2 * heads[-1] + F(1, k))
        denoms.append(lcm(denoms[-1], k))
    difference_head = heads[42] - 4 * heads[40]
    require(difference_head == F(2, 41) + F(1, 42) and difference_head.denominator % 41 == 0,
            "new cofactor at n=20")
    actual_blocks(x, sbox, heads)
    deficit, sub = subsum_checks(sbox, heads)
    natural_example(x, sbox, heads, denoms, deficit, sub)
    band_examples(x, sbox, heads, denoms)
    slope_classes()
    report("PASS")


if __name__ == "__main__":
    main()

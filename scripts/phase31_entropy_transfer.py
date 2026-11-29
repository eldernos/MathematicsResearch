"""Exact finite certificates for notes/phase31/entropy-transfer.md (standard library)."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import count, islice, product
from math import floor, prod

from phase28_applications_demo import de_bruijn, stoneham_intervals
from phase30_binary_runs import mechanical_bit
from phase30_control_comparison import (
    Stages, common_floor, endpoint_history, final_enclosure, inserted_words,
    power_series, raw_symbols, reset_checks, sparse_positions, word_paths,
)
from phase30_log_two_innovations import limit_floor, stage


def inverse(radix, marks, residues, terminal):
    phase = terminal
    for r, h in reversed(list(zip(marks, residues))):
        k = floor(r)
        correction = k + (phase < r-k)
        phase = ((h+correction) % radix + phase) / radix
    return phase


def branch_certificate(radix, marks):
    length = len(marks)
    size = radix**length
    cuts = {F(0), F(1)}
    for j, r in enumerate(marks, 1):
        cuts.add((r*radix**(length-j)) % 1)
    cuts = sorted(cuts)
    digit_fibres, residue_fibres = defaultdict(set), defaultdict(set)
    masses = Counter()
    for lo, hi in zip(cuts, cuts[1:]):
        permutations = []
        for terminal in (lo, (lo+hi)/2):
            mapping = []
            for word in range(size):
                initial = (word+terminal)/size
                residues = tuple(floor(radix**j * initial-r) % radix
                                 for j, r in enumerate(marks, 1))
                assert inverse(radix, marks, residues, terminal) == initial
                digit_fibres[word].add(residues)
                residue_fibres[residues].add(word)
                mapping.append(residues)
            assert len(set(mapping)) == size
            permutations.append(mapping)
        assert permutations[0] == permutations[1]
        for residues in permutations[0]:
            masses[residues] += (hi-lo)/size
    assert set(masses.values()) == {F(1, size)} and len(masses) == size
    assert max(map(len, digit_fibres.values())) <= length+1
    assert max(map(len, residue_fibres.values())) <= length+1
    return len(digit_fibres[0]), len(residue_fibres[(0,)*length])


def check_branches():
    profiles = 0
    for b in (2, 3, 5):
        for length in (1, 2, 3, 4):
            # A zero word has L distinct interior cuts here, attaining L+1.
            sharp = [F(j, (length+1)*b**(length-j)) for j in range(1, length+1)]
            assert branch_certificate(b, sharp)[0] == length+1
            inverse_sharp = []
            for j in reversed(range(1, length+1)):
                t = F(j, length+1)
                mark = inverse(b, inverse_sharp, [0]*len(inverse_sharp), t)
                inverse_sharp.insert(0, mark)
            assert branch_certificate(b, inverse_sharp)[1] == length+1
            for start in range(5):
                marks = [F((start+2*j) % 7 - 3, 3) + (1 if j % 2 else -1)*b
                         for j in range(length)]
                branch_certificate(b, marks)
            profiles += 7
    for b, x, a in product((2, 3, 5), range(-9, 10), range(-12, 13)):
        target, approximation = F(x, 7), F(a, 5)
        for n in range(4):
            phase = (b**n * target) % 1
            r = b**n * (target-approximation)
            assert floor(b**n*target)-floor(b**n*approximation) == floor(r)+(phase < r % 1)
    return profiles


LOG_UNIT = 10**10


@cache
def unit_log(x):
    """Integer outward bounds for LOG_UNIT * log(x), for 1 <= x <= 2."""
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    terms = 12
    partial = sum(2*z**(2*j+1)/(2*j+1) for j in range(terms))
    tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return floor(LOG_UNIT*partial), -floor(-LOG_UNIT*(partial+tail))


@cache
def log_ratio(x):
    """Natural log of a rational >= 1, enclosed in integer units of 10^-10."""
    assert isinstance(x, F) and x >= 1
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    a, b = unit_log(F(2))
    c, d = unit_log(x/2**k)
    return k*a+c, k*b+d


def entropy(hist):
    total = sum(hist.values())
    lo = hi = 0
    for multiplicity, kinds in Counter(hist.values()).items():
        if multiplicity:
            a, b = log_ratio(F(total, multiplicity))
            lo += kinds*multiplicity*a
            hi += kinds*multiplicity*b
    return F(lo, total*LOG_UNIT), F(hi, total*LOG_UNIT)


def histogram(sequence, size, length):
    assert len(sequence) >= size+length-1
    return Counter(tuple(sequence[n:n+length]) for n in range(size))


def collision(hist):
    return F(sum(c*c for c in hist.values()), sum(hist.values())**2)


def walsh(hist, length):
    spectrum = [hist[tuple((i >> j) & 1 for j in reversed(range(length)))]
                for i in range(1 << length)]
    width = 1
    while width < len(spectrum):
        for start in range(0, len(spectrum), 2*width):
            for at in range(start, start+width):
                a, b = spectrum[at], spectrum[at+width]
                spectrum[at], spectrum[at+width] = a+b, a-b
        width *= 2
    total = sum(hist.values())
    assert spectrum[0] == total
    assert F(sum(x*x for x in spectrum), total**2) == 2**length * collision(hist)
    return tuple(F(x, total) for x in spectrum)


def native_history(source, oracle, places, radix=2):
    bits_per_digit = radix.bit_length()-1
    assert radix == 2**bits_per_digit
    history = Stages(source, (places+3)*bits_per_digit, extra_step=False)
    prefixes = [history.prefix(history.at(n*bits_per_digit, bits_per_digit), n*bits_per_digit)
                for n in range(places+1)]
    certified = common_floor(oracle, places*bits_per_digit)
    assert certified is not None
    digits = [(certified // radix**j) % radix for j in reversed(range(places))]
    raw = raw_symbols(prefixes, radix)
    assert all(0 <= symbol <= radix for symbol in raw)
    return raw, digits, radix


def paired(source, places):
    bits = [source(j) for j in range(places//2+4)]
    nums = [0]
    for bit in bits:
        nums.append(4*nums[-1] + 3*(1+bit))
    prefixes = []
    for n in range(places+1):
        m = (n+3)//2
        prefixes.append(nums[m] >> (2*m-n))
    return raw_symbols(prefixes, 2), [bits[n//2] for n in range(places)], 2


def paired_energy():
    code = {(0, 0): (1, 1), (0, 1): (0, 0), (1, 0): (1, 0), (1, 1): (1, 1)}
    for m in range(1, 10):
        hist = Counter(tuple(v for pair in zip(s, s[1:]) for v in code[pair])
                       for s in product(range(2), repeat=m+1))
        assert collision(hist) == F(1, 2**(m+1)) + F(1, 2**(2*m+1))


def ln2_history(places):
    # Starts at shift 8, the actual offset-two Taylor clock, without final bits as input.
    stop = places+8
    sums = list(islice(power_series("ln2 Taylor"), stage(stop, 2)+1))
    prefixes = [floor(2**n*sums[stage(n, 2)][0]) for n in range(8, stop+1)]
    word = limit_floor(stop)
    digits = [(word >> j) & 1 for j in reversed(range(places))]
    return raw_symbols(prefixes, 2), digits, 2


def controls(places):
    for name in ("Stoneham (2,3)", "E(8)", "Sparse powers"):
        yield name, native_history(power_series(name), final_enclosure(name, places+24), places)
    alpha = final_enclosure("Stoneham (2,3)", places+24)
    yield "Stoneham square", native_history(endpoint_history(stoneham_intervals(), power=2),
                                             tuple(a*a for a in alpha), places)
    yield "periodic 1/3", native_history(inserted_words("01" for _ in count()),
                                         (F(1, 3), F(1, 3)), places)
    cycle = de_bruijn(8)
    periodic = F(int(cycle, 2), 2**len(cycle)-1)
    yield "de Bruijn period", native_history(inserted_words(cycle for _ in count()),
                                             (periodic, periodic), places)
    for label, source in (("doubled mechanical", mechanical_bit),
                          ("doubled Thue-Morse", lambda j: j.bit_count() % 2)):
        yield label, paired(source, places)
    concat = list(islice((int(bit) for n in count(1) for bit in f"{n:b}"), places//2+4))
    yield "doubled Champernowne", paired(concat.__getitem__, places)
    # GF-80 uses radix four. Construct the oracle from the known powers of two.
    prefix = sum(4**(places-p) for p in (2**j for j in range(places.bit_length())) if p <= places)
    lower = F(prefix, 4**places)
    yield "GF-80 radix four", native_history(sparse_positions(4, (2**j for j in count())),
                                              (lower, lower+F(1, 2*4**places)), places, 4)
    yield "log(2) Taylor +2", ln2_history(places)


def measure(raw, digits, radix, n, length):
    residues = [a % radix for a in raw]
    h = histogram(residues, n, length)
    d = histogram(digits, n, length)
    joint = Counter((tuple(digits[i:i+length]), tuple(residues[i:i+length])) for i in range(n))
    hj, hd, hh = entropy(joint), entropy(d), entropy(h)
    conditional = hj[0]-hd[1], hj[1]-hd[0]
    fibres = defaultdict(set)
    for word, residue in joint:
        fibres[word].add(residue)
    k = max(map(len, fibres.values()))
    assert collision(d) <= k*collision(h)
    # Exponentiate Shannon >= collision entropy to check even the equality cases.
    assert sum(c*c for c in h.values())**n >= n**n * prod(c**c for c in h.values())
    size = radix**length
    tv = sum(max(F(c, n)-F(1, size), 0) for c in d.values())
    if tv:
        assert F(log_ratio(F(size))[0], LOG_UNIT)-hd[1] >= 2*tv**2
    max_walsh = "-"
    if radix == 2:
        spectrum = walsh(h, length)
        max_walsh = max(map(abs, spectrum[1:]))
        # Test an actual arithmetic coefficient directly against signed raw floors.
        mask = (1 << (length-1)) | 1
        positions = [j for j in range(length) if mask & (1 << (length-1-j))]
        direct = sum((-1)**(sum(raw[i+j] for j in positions) % 2) for i in range(n))
        assert spectrum[mask] == F(direct, n)
    forced, possible = Counter(), Counter()
    unresolved = neutral = 0
    for i in range(n):
        words = word_paths(raw, i, length, 3, radix)
        assert "".join(map(str, digits[i:i+length])) in words
        assert len(words) <= 2
        possible.update(words)
        if len(words) == 1:
            forced.update(words)
        else:
            unresolved += 1
        neutral += all(a == radix-1 for a in raw[i+length:i+length+3])
    assert unresolved <= neutral and sum(forced.values())+unresolved == n
    for word, num in d.items():
        key = "".join(map(str, word))
        assert forced[key] <= num <= possible[key]
    def bracket(interval):
        return f"[{floor(10**6*max(0, interval[0]))},{-floor(-10**6*interval[1])}]"
    renyi = tuple(F(x, LOG_UNIT) for x in log_ratio(1/collision(h)))
    return (collision(h), collision(d), bracket(hh), bracket(renyi),
            bracket(conditional), unresolved, neutral, k, max_walsh)


def check_finite_entropy():
    # Six-cycle attains the rational quadratic certificate at both endpoints.
    for cycle in ("000111", "001011"):
        counts = histogram(cycle+cycle, 6, 2)
        assert collision(counts) == F(5, 18)
        assert counts["0", "1"] == counts["1", "0"]
    # Missing-list and endpoint examples with strict slack, tested with outward logs.
    digits = [0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1]
    residues = [0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1]
    n, length, q = 13, 5, 2
    joint = Counter((tuple(digits[i:i+length]), tuple(residues[i:i+length])) for i in range(n))
    rows = defaultdict(Counter)
    for (a, b), number in joint.items():
        rows[a][b] += number
    outside = n-sum(max(row.values()) for row in rows.values())
    assert 0 < outside < n
    eps = F(outside, n)
    penalty = entropy(Counter({0: n-outside, 1: outside}))[0]
    penalty += eps*log_ratio(F(2**length-1))[0]/LOG_UNIT
    assert entropy(joint)[1]-entropy(histogram(digits, n, length))[0] < penalty
    sub = entropy(histogram(digits, n, q))[0]
    endpoint = entropy(Counter({0: n-q, 1: q}))[0]
    endpoint += F(q, n)*log_ratio(F(2**q-1))[0]/LOG_UNIT
    assert entropy(histogram(digits, n, length))[1] < 2*sub + endpoint + F(log_ratio(F(2))[0], LOG_UNIT)


def hidden_mark_certificate():
    bits = list(islice((int(bit) for j in count(1) for bit in f"{j:b}"), 128))
    x, previous = F(1, 3), None
    for n in range(256):
        bit = bits[n//2] if n % 2 == 0 else 0
        error = F(1, 3) + (2*bit-1)*F(1, 2**(n+5))
        a = x - error/2**n
        assert 0 <= error <= F(1, 2) and (previous is None or previous <= a)
        assert floor(2**n*x)-floor(2**n*a) == bit
        previous = a


def stoneham_corrections():
    """Check the whole-tail prefix claims against independent certified final floors."""
    tested = 0
    for b, c in ((2, 3), (2, 5), (2, 7), (3, 2), (3, 4), (5, 7)):
        stop = 1100
        total, p = F(0), c
        stages = []
        while True:
            next_term = F(1, p*b**p)
            stages.append((p, total, 2*next_term))
            if 2*next_term*b**(stop+1) < F(1, b**16):
                break
            total += next_term
            p *= c
        low, high = total, total+2*next_term
        # Refine when the closed enclosure meets two prefix cells.
        while floor(low*b**stop) != floor(high*b**stop):
            low += F(1, p*b**p)
            p *= c
            high = low+F(2, p*b**p)
        oracle = floor(low*b**stop)
        for margin in (1, b):
            m, scale = 0, 1
            for n in range(stop+1):
                while stages[m][2]*margin*scale > 1:
                    m += 1
                omitted, partial, _ = stages[m]
                correction = oracle//b**(stop-n) - floor(scale*partial)
                assert correction in (0, 1)
                if n <= omitted or (b, c) == (2, 3):
                    assert correction == 0
                if correction and c in (2, 3, 5, 7):
                    assert b**(n-omitted) > omitted//c
                if (b, c) == (2, 7) and m:
                    k = n-omitted
                    expected = k > 0 and k % 2 == 1 and 2*(omitted//7) < 2**k
                    assert correction == int(expected)
                tested += 1
                scale *= b
    return tested


def seven_prime_carries(stages):
    # For the first omitted exponent 7*q, the entire scaled tail is between
    # 2^k/(7*q) and 2^k/(6*q), strictly at the upper endpoint.
    q, carries = 1, 0
    for _ in range(stages):
        q *= 7
        residue = (q-1)//6
        for k in range(q.bit_length(), (7*q//2).bit_length()):
            shifted = (2**k*residue) % q
            gap = F(q-shifted, q)
            lower, upper = F(2**k, 7*q), F(2**k, 6*q)
            if k % 2 and 2**k > 2*q:
                assert gap <= lower
                carries += 1
            else:
                assert upper <= gap
    return carries


def main():
    profiles = check_branches()
    paired_energy()
    check_finite_entropy()
    hidden_mark_certificate()
    print(f"Signed inverse profiles: {profiles}; sharp L+1 attained; paired energies m=1..9 checked.")
    print(f"Stoneham whole-tail floor comparisons: {stoneham_corrections()}.")
    print(f"Natural binary Stoneham parameter 7: {seven_prime_carries(1000)} carries over stages m=1..1000.")
    print("source | N L | Q_h Q_d | Shannon collision H(h|d) [millionths of a nat] "
          "| unresolved neutral-guard max-fibre max-nontrivial-Walsh")
    for name, (raw, digits, radix) in controls(1034):
        for n, length in ((64, 3), (256, 5), (64, 6), (256, 6), (1024, 6)):
            values = measure(raw, digits, radix, n, length)
            print(f"{name} | {n} {length} |", *values)
    for name, row in reset_checks().items():
        if name.startswith("GF-47"):
            assert row["local_frontier"]["neutral_runs"]["same_censored_run"]
            print(f"{name} | {row['positions']-5} internal starts L=6 | Q_h=1")


if __name__ == "__main__":
    main()

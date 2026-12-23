"""Finite certificates for the Phase 84 transfer estimates."""

from fractions import Fraction
from itertools import combinations
from math import ceil, factorial, floor, isqrt


def require(condition, description):
    if not condition:
        raise SystemExit(f"FAIL: {description}")


def floor_even(value):
    return 2 * floor(value / 2)


def shell(q, r, width):
    size = q**r
    first = size + (size % 2 == 0)
    slots = (q - 1) * size // 2
    full, rest = divmod(slots, width)
    return size, first, rest, min(first + 2 * full * width, q * size)


def cuts(x, r, k):
    center = floor_even(x - r)
    return center, center - 2 * k, center + k


def stride(alpha, k):
    return ceil((3 * k + 2) / alpha)


def exponent_constant(q, alpha):
    return 3 * alpha**2 / (16 * (q + 2) * (5 + alpha)**2)


def check_shell(q, alpha, r, k):
    width = max(1, k // 3)
    size, first, rest, end = shell(q, r, width)
    require(first % 2 == 1, "first slot parity")
    require((first + (q - 1) * size - 2) < q * size, "last slot below end")
    require((first + (q - 1) * size) >= q * size, "all odd slots included")
    require(q ** (4 * k) <= size, "square-root window budget")
    require(2 * width - 1 <= k, "complete block in window")

    start = ceil(size / alpha)
    stop = ceil(q * size / alpha)
    left = ceil((size + r + 2 * k + 2) / alpha)
    right = ceil((q * size - 2 * rest - k) / alpha)
    probes = {
        n for anchor in (start, left, (left + right) // 2, right, stop)
        for n in range(anchor - 4, anchor + 5) if start <= n < stop
    }
    stride_length = stride(alpha, k)
    require((3 * k + 2) <= alpha * stride_length, "stride lower bound")
    require(stride_length <= (5 + alpha) * k / alpha, "stride upper bound")
    require(
        ceil(Fraction(stop - start, stride_length)) <= Fraction((q + 2) * size, 3 * k),
        "progression length",
    )
    coefficient = exponent_constant(q, alpha)
    require(
        coefficient * size / k
        <= Fraction(size**2, 16 * stride_length**2 * ceil(Fraction(stop - start, stride_length))),
        "Azuma exponent",
    )
    retained = 0
    for n in sorted(probes):
        x = alpha * n
        center, lower, upper = cuts(x, r, k)
        require(0 <= x - r - center < 2, "even-center error")
        require(upper <= cuts(alpha * (n + stride_length), r, k)[1], "exposure gap")
        if lower < size or upper >= end:
            require(
                x < size + r + 2 * k + 2 or x >= q * size - 2 * rest - k,
                "safe-start exclusion",
            )
            continue
        retained += 1
        first_window_slot, parity = divmod(lower + 1 - first, 2)
        require(parity == 0 and first_window_slot >= 0, "slot offset")
        block = ceil(Fraction(first_window_slot, width)) * width
        odds = [first + 2 * (block + j) for j in range(width)]
        exponents = [(center - m - 1) // 2 for m in reversed(odds)]
        require(lower < odds[0] <= odds[-1] <= center < upper < end, "complete fresh block")
        require(exponents == list(range(exponents[0], exponents[0] + width)), "moving interval")
        require(all(0 <= i < k for i in exponents), "interval in window")
    require(retained > 0, "interior observations covered")


def log_ratio_interval(q, b, denominator):
    """Enclose log_q(b) by comparing integer powers."""
    target = b**denominator
    low, high = 0, b.bit_length() * denominator + 1
    while high - low > 1:
        middle = (low + high) // 2
        if q**middle <= target:
            low = middle
        else:
            high = middle
    require(q**low <= target < q**high, "exact logarithm enclosure")
    return Fraction(low, denominator), Fraction(high, denominator)


def check_logarithms():
    for q, alpha, r, k in (
        (2, Fraction(1), 24, 6), (2, Fraction(3), 36, 9),
        (4, Fraction(1, 2), 36, 9), (5, Fraction(2), 24, 6),
        (2**64, Fraction(1, 64), 64, 16),
    ):
        check_shell(q, alpha, r, k)
        for m in (3, 5, 19, 83):
            previous = Fraction(2, (m - 2) * q ** (m - 2))
            current = Fraction(2, m * q**m)
            ratio = Fraction(q**2 * m, m - 2)
            require(previous / current == ratio, "odd geometric ratio")
            require(q**2 < ratio <= 3 * q**2, "odd geometric ratio bounds")

    require(exponent_constant(2, Fraction(1)) == Fraction(1, 768), "binary exponent constant")
    alpha = Fraction(1, 64)
    k = 16
    require(stride(alpha, k) == 3200, "large-radix exact exposure stride")
    require(cuts(alpha * (10_000 + 8 * k), 64, k)[0] - cuts(alpha * 10_000, 64, k)[0] == 2,
            "old stride fails at large radix")
    low, high = log_ratio_interval(10**12, 2, 4096)
    require(Fraction(1, 41) < low < high < Fraction(1, 39), "small irrational spacing enclosure")
    require(8 * high < 3, "old stride fails throughout irrational interval")
    p = stride(low, k)
    require(low * p >= 3 * k + 2, "interval-certified safe stride")
    require(exponent_constant(10**12, low) > 0, "positive interval-certified exponent")
    print("ok: logarithm ratios, shell parity, ln 3 schedule, and large-q binary stride")


def check_mesh():
    q, b, r = 5, 2, 5
    size = q**r
    cap = isqrt(size)
    low, high = log_ratio_interval(q, b, 4096)
    candidates = []
    for k in range(1, cap + 1):
        nearest_even = 2 * floor((k * low + 1) / 2)
        error = max(abs(k * low - nearest_even), abs(k * high - nearest_even))
        if error <= Fraction(2, cap):
            candidates.append((k, error))
    require(candidates, "interval-certified Dirichlet mesh")
    k, error = candidates[0]
    require(high * k / size + error <= (high + 4) / cap, "mesh variation cost")
    print("ok: exact interval enclosure for the real-frequency counting mesh")


def check_machin():
    require(Fraction(5, 239) < min(Fraction(1, 32), Fraction(1, 25)), "m0 = 1")
    require(
        (Fraction(120, 119) - Fraction(1, 239)) / (1 + Fraction(120, 119 * 239)) == 1,
        "Machin tangent identity",
    )
    for m in range(1, 52, 2):
        rho = Fraction(5, 239)**m / 4
        require(rho <= min(Fraction(1, 128), Fraction(1, 4 * 5 ** (2 * m))), "secondary bound")
        primary = Fraction(16, m * 5**m)
        secondary = Fraction(4, m * 239**m)
        require(secondary == rho * primary, "secondary relative amplitude")
        sign = (-1) ** ((m - 1) // 2)
        require(sign == (1 if m % 4 == 1 else -1), "Machin sign split")
        if m >= 3:
            older_rho = Fraction(5, 239)**(m - 2) / 4
            ratio = Fraction(25 * m, m - 2) * (1 - older_rho) / (1 - rho)
            require(25 < ratio <= Fraction(25 * m, m - 2), "paired magnitude ratio")
            require(older_rho < Fraction(2, m), "strict lower ratio threshold")

    q, r, k = 5, 2, 6
    size = q**r
    tail_constant = Fraction(16, q - 1)
    rho_size = Fraction(q, 239)**size / 4
    require(3 * k <= 2 * size, "secondary absorption threshold")
    for x in range(42, 119):
        center, lower, upper = cuts(Fraction(x), r, k)
        if lower < size:
            continue
        theta = x - r - center
        actual_secondary = sum(
            (Fraction(4 * q**x, m * 239**m) for m in range(lower + 1, upper + 1, 2)),
            Fraction(0),
        )
        require(actual_secondary <= tail_constant * q ** (2 + 2 * k) * rho_size,
                "fresh-window secondary budget")
        require(actual_secondary <= tail_constant * q**2 / (4 * q**k), "absorbed error")
        frequencies = set()
        for i in range(k):
            m = center - (2 * i + 1)
            parity_sign = (-1) ** (center // 2 - 1) * (-1)**i
            require(parity_sign == (-1) ** ((m - 1) // 2), "window sign offset")
            model = Fraction(16 * q**(theta + 1 + 2 * i) * size, x)
            paired = Fraction(16 * q**(x - m), m) * (1 - Fraction(q, 239)**m / 4)
            error = 16 * q**(3 + 2 * i) * (Fraction(r + 2 * k + 2, size) + rho_size)
            require(abs(model - paired) <= error, "denominator and secondary phase error")
            frequencies.add(16 * q * (-1)**i * q ** (2 * i))
        require(len(frequencies) == k, "distinct signed frequencies")
    print("ok: paired Machin identity, sign classes, phase errors, and secondary absorption")


def check_sampling():
    values = (1, 1, 1, -1, -1, -1)
    width = len(values)
    mean = Fraction(sum(values), width)
    for size in range(1, width + 1):
        subsets = list(combinations(values, size))
        measured = sum(Fraction(sum(subset), size)**2 for subset in subsets) / len(subsets)
        predicted = mean**2 + Fraction(width - size, size * (width - 1)) * (1 - mean**2)
        require(measured == predicted, "averaged subset second moment")
    require(Fraction(sum(values[:3]), 3) == 1 and mean == 0, "single exposure control")
    print("ok: finite sampling second moment and single-exposure control")


def check_factorial():
    for k in (3, 19, 100, 1000):
        for t in (1, 2, 5, 13):
            ratio = Fraction(factorial(k + t - 1), factorial(k))
            require(ratio >= (k + 1)**(t - 1), "factorial count inequality")
    for k, radix, window_width in ((100, 2, 16), (1000, 5, 40), (2000, 10, 50)):
        allowed_ratio = radix**window_width
        bound = 1
        while (k + 1)**bound <= allowed_ratio:
            bound += 1
        require(bound < window_width // 2, "factorial slot count too small")
        require(factorial(k + bound) > factorial(k) * allowed_ratio, "window excludes next slot")
    print("ok: factorial fixed-radix obstruction fixtures")


def main():
    check_logarithms()
    check_mesh()
    check_machin()
    check_sampling()
    check_factorial()
    print("PASS (Finite certificate)")


if __name__ == "__main__":
    main()

"""Exact replay of the Phase 48 Stoneham cross-clearance models (Python 3)."""

from hashlib import shake_256
from itertools import product


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def ceiling_log6(number):
    low, high = 0, number.bit_length()
    while low < high:
        mid = (low + high) // 2
        if 6**mid < number:
            low = mid + 1
        else:
            high = mid
    return low


def digits(numerator, denominator, start, stop):
    remainder = numerator * pow(6, start, denominator) % denominator
    word = bytearray()
    for _ in range(start, stop):
        digit, remainder = divmod(6 * remainder, denominator)
        word.append(digit)
    return bytes(word)


def gap_value(word):
    value = 0
    for digit in word:
        value = 6 * value + digit
    return value


def realize(q, a, g, r, skeleton):
    """Invert the triangular parity law and then the numerator dictionary."""
    check(len(skeleton) == g - r, "wrong skeleton length")
    modulus = 6**g
    xi = ((2**q * a) // q) % modulus
    residual, frozen, power3 = xi, xi, 1
    word = bytearray(g)
    for place in range(g):
        if place < r:
            frozen, digit = divmod(frozen, 6)
        else:
            digit = (residual & 1) + 2 * skeleton[g - 1 - place]
        check((residual - digit * power3) % 2 == 0, "triangular parity")
        residual = (residual - digit * power3) // 2
        power3 *= 3
        word[g - 1 - place] = digit
    xp = gap_value(word)
    check((xp - xi) % (2**g * 3**r) == 0, "matched residue class")
    m = 3**(g - r)
    z = ((xp - xi) // 3**r * pow(2**q, -1, m)) % m
    ap = a + q * 3**r * z
    check(((2**q * ap) // q) % modulus == xp, "inverse dictionary")
    check(bytes(d // 2 for d in word[:g-r]) == bytes(skeleton), "projection")
    return bytes(word), z, ap


def binary_de_bruijn(order):
    """Lexicographic Lyndon-word construction used in the Phase 47 replay."""
    cycle, prefix = [], [0] * (order + 1)

    def extend(t, period):
        if t > order:
            if order % period == 0:
                cycle.extend(prefix[1:period + 1])
            return
        prefix[t] = prefix[t - period]
        extend(t + 1, period)
        if prefix[t - period] == 0:
            prefix[t] = 1
            extend(t + 1, t)

    extend(1, 1)
    return cycle


def repeat(word, first_count, last_second, width):
    """Relative starts 0 <= i < first_count, i < j <= last_second, overlaps allowed."""
    check(0 < width and last_second + width <= len(word), "incomplete repeat scan")
    seen = {}
    for j in range(last_second + 1):
        window = word[j:j + width]
        if window in seen:
            return seen[window], j
        if j < first_count:
            seen[window] = j
    return None


def exact_prefix(q, a, ap, s, end):
    """Use level k+1 and bound its omitted positive tail at the last endpoint."""
    den = 5 * q * 3**(5*q)
    scale = 5 * 3**(4*q)
    check(end >= 5*q and 2 * 6**end * (5*q) < 25*q * 3**(25*q),
          "level k+2 guard at final endpoint")
    # The scaled rational at 'end' has denominator dividing 5q. Its distance
    # to the next strictly larger integer is at least 1/(5q).
    true_word = digits(1 + scale*a, den, s, end)
    model_word = digits(1 + scale*ap, den, s, end)
    return true_word, model_word


def projection(word):
    return bytes(d // 2 for d in word)


def finite_dictionary():
    q = 25
    a = 1 + 5 * 3**20
    g = q - ceiling_log6(q * 3**q)
    for r in (0, 1, g):
        recovered = set()
        for skeleton in product(range(3), repeat=g-r):
            _, z, _ = realize(q, a, g, r, skeleton)
            recovered.add(z)
        check(recovered == set(range(3**(g-r))), "small-level bijection")


def overlap_counts():
    # All 64 free words, including d=1 overlaps, crossings, and targets
    # outside the alphabet. Count completions independently of the proof.
    free, width = 6, 4
    tail = bytes((0, 1, 0, 1, 2, 0, 0, 0, 0, 0))
    words = [bytes(bits) + tail for bits in product((0, 1), repeat=free)]
    for i in range(free-width+1):
        for j in range(i+1, len(words[0])-width+1):
            matches = sum(w[i:i+width] == w[j:j+width] for w in words)
            check(matches * 2**width <= len(words), "overlapping skeleton count")


def historical_example(q, a, s, g):
    bits = binary_de_bruijn((g-1).bit_length())
    word, z, ap = realize(q, a, g, 0, [2*b for b in bits[:g]])
    true_word, model = exact_prefix(q, a, ap, s, 5*q + 1)
    check(model[:g] == word and model[g:] == true_word[g:], "r=0 clearance")
    check(repeat(word, g-3, g-4, 4) is not None and
          repeat(word, g-4, g-5, 5) is None, "DB02 within-gap maximum")
    first, second, length = 124-s, 149-s, 62
    check(word[-1] == 5 and model[first:first+length] == model[second:second+length],
          "historical length-62 crossing repeat")
    # Exact maximal agreement of copies starting at shifts 124 and 149 is 237 digits
    # (ending at shift 385, mismatching at shift 386, just before s_4 = 387).
    exact_len = 237
    check(model[first:first+exact_len] == model[second:second+exact_len],
          "historical exact length-237 crossing repeat")
    check(model[first+exact_len] != model[second+exact_len],
          "historical length-237 terminating mismatch at shift 386")
    rho = 2**q * a % q
    t = rho * pow(6, -1, q) % q
    previous = (6*t - rho) // q
    check(previous == 5 and previous % 2 == rho % 2 and ap % 3 == 0,
          "periodic predecessor at r=0")
    check(word[-1] != true_word[g-1], "true last digit must break this extension")
    for c in range(3):
        w, _, other = realize(q, a, g, 0, [0]*(g-1) + [c])
        check(w[-1] == 2*c + rho % 2 and (other % 3 == 0) == (w[-1] == previous),
              "one clearing and two nonclearing choices")
    print(f"DB02 k=3 r=0 last=5 z={z} within=4 crossing=(124,149,62; exact=237)")


def zero_depth_variant(k, q, a):
    """Finite check of Theorem part (b): r=0, full-gap omission, reserved last digit != v."""
    s = ceiling_log6(q * 3**q)
    g = q - s
    h = (q**4 - 1).bit_length()
    end, last_second = 5*q + h, 5*q - s
    rho = 2**q * a % q
    t = rho * pow(6, -1, q) % q
    previous = (6*t - rho) // q
    seed = f"Stoneham-W1-C-r0/{k}".encode("ascii")
    stream = shake_256(seed).digest((g - 1 + 7) // 8)
    bits = [(stream[i // 8] >> (i % 8)) & 1 for i in range(g - 1)]
    for alphabet in ALPHABETS:
        last_choices = [c for c in alphabet if 2*c + rho % 2 != previous]
        check(len(last_choices) >= 1, "at least one non-periodic last choice")
        skeleton = [alphabet[b] for b in bits] + [last_choices[0]]
        word, z, ap = realize(q, a, g, 0, skeleton)
        true_word, model = exact_prefix(q, a, ap, s, end)
        check(ap % q == a % q and ap % 3 != 0, "r=0 non-clearing matched numerator")
        check(word[-1] != previous, "r=0 last digit avoids periodic predecessor")
        check(model[:g] == word and model[g:] == true_word[g:], "r=0 freeze from shift q")
        check(set(projection(model[:g])) <= set(alphabet), "r=0 full-gap omission")
        check(repeat(model, g, last_second, h) is None, "r=0 all-start digit avoidance")
        low, high = 0, h
        while high - low > 1:
            mid = (high + low) // 2
            if repeat(model, g, last_second, mid) is None:
                high = mid
            else:
                low = mid
        print(f"  r=0 k={k} skeleton={alphabet} last={word[-1]} max={low}")


ALPHABETS = ((0, 1), (1, 2), (0, 2))


def finite_models(k, q, a):
    s = ceiling_log6(q * 3**q)
    g, r = q-s, k
    if k == 3:
        historical_example(q, a, s, g)
    h = (q**4 - 1).bit_length()
    end, last_second = 5*q+h, 5*q-s
    free = g-r
    starts = max(0, free-h+1)
    pairs = starts * (5*q-s) - starts*(starts-1)//2
    check(pairs == sum(5*q-n for n in range(s, s+starts)), "exact pair count")
    check(3*pairs < 2**h and 2**(h-1) < q**4 <= 2**h, "union bound")
    seed = f"Stoneham-W1-C/{k}".encode("ascii")
    stream = shake_256(seed).digest((free+7)//8)
    bits = [(stream[i//8] >> (i%8)) & 1 for i in range(free)]
    print(f"k={k} s={s} g={g} r={r} h={h} pairs={pairs} per-alphabet bound={pairs}/{2**h}")
    for alphabet in ALPHABETS:
        word, z, ap = realize(q, a, g, r, [alphabet[b] for b in bits])
        true_word, model = exact_prefix(q, a, ap, s, end)
        check(ap % (q*3**r) == a % (q*3**r) and ap % 3 == 1, "matched numerator")
        check(6**(q-r)*(ap-a) == (2**(q-r)*z)*(q*3**q), "integral freeze shift")
        check(model[:g] == word and model[free:] == true_word[free:], "true orbit digits")
        check(digits(ap, q*3**q, s, q) == word, "section gap digits")
        check(set(projection(model[:free])) <= set(alphabet), "omitted pair")
        check(repeat(projection(model), starts, last_second, h) is None,
              "free-start skeleton avoidance")
        check(repeat(model, g, last_second, h) is None, "all-start digit avoidance")
        low, high = 0, h
        while high-low > 1:
            mid = (high+low)//2
            if repeat(model, g, last_second, mid) is None:
                high = mid
            else:
                low = mid
        witness = repeat(model, g, last_second, low)
        check(witness is not None, "missing maximum witness")
        i, j = witness
        check(model[i:i+low] == model[j:j+low], "maximum witness words")
        # The exact recurrence extends the translate, leaving the next gap
        # actual. Test the quintic both on that actual pair and on the model.
        rho = 2**q * a % q
        a_next = 1 + 5*3**(4*q)*a
        rho_next = 2**(5*q) * a_next % (5*q)
        modulus = 6**g
        xi = gap_value(true_word[:g])
        next_suffix = gap_value(model[5*q-g-s:5*q-s])
        for input_gap in (xi, gap_value(word)):
            mapped = ((pow(q*input_gap+rho, 5, modulus)-rho_next)
                      * pow(5*q, -1, modulus)) % modulus
            check((mapped == next_suffix) == (input_gap == xi), "quintic rigidity")
        check(word != true_word[:g], "witness is a nontrivial translate")
        # M2 check: disclose leftward prefix alteration before shift s
        den_s = 5 * q * 3**(5*q)
        scale_s = 5 * 3**(4*q)
        true_pref = digits(1 + scale_s * a, den_s, 0, s)
        model_pref = digits(1 + scale_s * ap, den_s, 0, s)
        first_diff = next((idx for idx in range(s) if true_pref[idx] != model_pref[idx]), None)
        check(first_diff is not None, "nontrivial translate alters prefix before shift s")
        c_delta = (xi + 2**q * 3**r * z) // (6**g)
        check(1 <= c_delta <= 2**s, "exact prefix floor jump in [1, 2^s]")
        print(f"  skeleton={alphabet} max={low} starts=({s+i},{s+j}) horizon={5*q} first_prefix_diff={first_diff}")
    if k in (3, 4):
        zero_depth_variant(k, q, a)


def main():
    finite_dictionary()
    overlap_counts()
    q, a = 5, 1
    for k in range(1, 6):
        if k >= 3:
            finite_models(k, q, a)
        a = 1 + 5*3**(4*q)*a
        q *= 5
    print("PASS")


if __name__ == "__main__":
    main()

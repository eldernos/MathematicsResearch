"""Exact suffix replay of the two Phase 49 binary Lambert chains."""

from dataclasses import dataclass
from fractions import Fraction


LAST_LEVEL = 30
HANDOFF = {"A": (327680, 106757), "B": (414720, 135365)}


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def multiplier(chain, i, trailing):
    if i < 4:
        return (2, 2, 5)[i - 1]
    if chain == "B" and i < 8:
        return (2, 3, 3, 2)[i - 4]
    if i % 4 == 3:
        return 17 * (trailing - 1) - (9 if chain == "A" else 1)
    if i % 4 == 0:
        return 2 if chain == "A" else 18
    return 4


@dataclass(frozen=True)
class State:
    length: int
    weight: int
    pairs11: int
    width: int
    suffix: int

    @property
    def trailing(self):
        # The lowest zero of s becomes the highest changed bit in s xor (s+1).
        return (self.suffix ^ (self.suffix + 1)).bit_length() - 1

    @property
    def pairs(self):
        mixed = self.weight - self.pairs11
        return (self.length - 2 * mixed - self.pairs11, mixed, mixed, self.pairs11)

    @property
    def freq11(self):
        return Fraction(self.pairs11, self.length)

    @property
    def residual(self):
        return 10 * self.length - 17 * self.weight


def carry_change(state):
    t = state.trailing
    if t + 1 == state.length:
        left = state.suffix & 1  # Last bit of the preceding copy.
    else:
        check(t + 1 < state.width, "carry escaped the retained suffix")
        left = (state.suffix >> (t + 1)) & 1
    return left - max(0, t - 1)


def advance(state, m, guard):
    check(m >= 2, "invalid multiplier")
    a = state.length
    if a < guard:
        copies = min(m, (guard + a - 1) // a)
        width = copies * a
        repunit = ((1 << width) - 1) // ((1 << a) - 1)
        suffix = state.suffix * repunit + 1
    else:
        width = state.width
        suffix = state.suffix + 1
    return State(m * a, m * state.weight + 1 - state.trailing,
                 m * state.pairs11 + carry_change(state), width, suffix)


def suffix_replay(chain, horizon):
    guard = (horizon + 2).bit_length() + 4
    states = {1: State(2, 1, 0, 2, 1)}
    steps = {}
    for i in range(1, horizon):
        state = states[i]
        steps[i] = multiplier(chain, i, state.trailing)
        states[i + 1] = advance(state, steps[i], guard)
    return states, steps


def integer_oracle(chain, states):
    # The finite Lambert sum has numerator sum_k (2^a-1)/(2^{a_k}-1).
    # Rebuild each numerator from its divisors. No repeated-word update.
    lengths = [2]
    for i in range(1, 12):
        a = lengths[-1]
        mask = (1 << a) - 1
        word = sum(mask // ((1 << old) - 1) for old in lengths)
        t = 0
        while (word >> t) & 1:
            t += 1
        first = word >> (a - 1)
        last = word & 1
        successor = ((word << 1) & mask) | first
        zero = word ^ mask
        next_zero = successor ^ mask
        pairs = tuple(bits.bit_count() for bits in
                      (zero & next_zero, zero & successor, word & next_zero, word & successor))
        s = states[i]
        check((a, word.bit_count(), first, last, t, pairs) ==
              (s.length, s.weight, 0, s.suffix & 1, s.trailing, s.pairs),
              f"{chain}{i}: full-word statistics disagree")
        check(word & ((1 << s.width) - 1) == s.suffix, f"{chain}{i}: suffix mismatch")
        if i < 11:
            lengths.append(a * multiplier(chain, i, t))


def verify(chain, states, steps):
    for i, s in states.items():
        check(sum(s.pairs) == s.length and min(s.pairs) >= 0, "invalid pair counts")
        check(abs(s.residual) <= 9, "one-frequency error")
        if i >= 8:
            predicted = (9 if chain == "A" else 1, 1, 4, -1)[i % 4]
            check(s.residual == predicted, "residual cycle")
        if i in steps:
            d = states[i + 1].pairs11 - steps[i] * s.pairs11
            check(d == carry_change(s) and abs(d) <= max(1, s.trailing - 1),
                  "one-step pair defect")
    handoff = states[11]
    check((handoff.length, handoff.pairs11) == HANDOFF[chain], "handoff mismatch")
    for j in range(2, LAST_LEVEL):
        bound = Fraction(j, states[j].length)
        check(all(abs(states[k].freq11 - states[j].freq11) <= bound
                  for k in range(j + 1, LAST_LEVEL + 1)), "forward drift")


def report(chain, states, steps):
    print(f"Chain {chain}")
    print("m[1..19]", *(steps[i] for i in range(1, 20)))
    print("c[1..4]", *(states[i].trailing - 1 for i in (7, 11, 15, 19)))
    print("i a W C00 C01 C10 C11 t delta11 residual")
    for i, s in states.items():
        print(i, s.length, s.weight, *s.pairs, s.trailing,
              carry_change(s) if i in steps else "-", s.residual)
    print("j abs(Fj-F11) 2(j+2)/aj abs(F30-Fj) j/aj")
    for j in range(12, 26):
        s = states[j]
        print(j, abs(s.freq11 - states[11].freq11), Fraction(2 * (j + 2), s.length),
              abs(states[LAST_LEVEL].freq11 - s.freq11), Fraction(j, s.length))


def main():
    for chain in ("A", "B"):
        states, steps = suffix_replay(chain, LAST_LEVEL)
        integer_oracle(chain, states)
        verify(chain, states, steps)
        report(chain, states, steps)
    lower = Fraction(106757 + 26, 327680)
    cut = Fraction(163, 500)
    upper = Fraction(135365 - 26, 414720)
    check(lower < cut < upper, "separation failed")
    print("cut minus A upper bound:", cut - lower)
    print("B lower bound minus cut:", upper - cut)


if __name__ == "__main__":
    main()

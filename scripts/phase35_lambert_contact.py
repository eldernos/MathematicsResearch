#!/usr/bin/env python3
"""Exact power-of-three contact checks for the normalized Lambert coefficients."""

from phase34_reciprocal_modular import recip_coeff


def lifted_root_and_geometry(precision):
    """Return the lifted root, geometric amplitude and ratio modulo 3**precision."""
    lags = []
    index = 1
    while True:
        degree = (3 ** index - 1) // 2
        weight = degree - index
        if weight >= precision:
            break
        lags.append((degree, 3 ** weight))
        index += 1

    root, modulus = 2, 3
    for _ in range(1, precision):
        next_modulus = 3 * modulus
        value = (1 + sum(coeff * pow(root, degree, next_modulus)
                         for degree, coeff in lags)) % next_modulus
        assert value % modulus == 0
        # The reduction of the derivative modulo 3 is one.
        root = (root - value) % next_modulus
        modulus = next_modulus

    derivative = sum(degree * coeff * pow(root, degree - 1, modulus)
                     for degree, coeff in lags) % modulus
    ratio = pow(root, -1, modulus)
    amplitude = -ratio * pow(derivative, -1, modulus) % modulus
    return root, amplitude, ratio


def companion_counts(residue, modulus, bound):
    """Count positive and negative representatives with magnitude at most bound."""
    assert 0 < residue < modulus
    positive = (bound - residue) // modulus + 1
    negative = (bound - (modulus - residue)) // modulus + 1
    return positive, negative


def main():
    powers = [3 ** exponent for exponent in range(1, 7)]
    h = recip_coeff(powers[-1])
    for r in powers:
        m = r // 3
        t = 2 * m + 3
        modulus = 3 ** (t + 1)
        root, amplitude, ratio = lifted_root_and_geometry(t + 1)
        lambert = -sum(3 ** (r - d) * h[d] for d in range(1, r + 1)
                       if r % d == 0 and (r // d) % 3 != 0)
        assert lambert == -h[r]
        assert abs(lambert) <= 3 ** r
        geometry = amplitude * pow(ratio, r, modulus)
        unit = ((m + 2) * (m + 3) // 6) * pow(root, m + 4, 3) % 3
        assert unit != 0
        assert (lambert + geometry) % modulus == unit * 3 ** t

        if r >= 9:
            expected_per_sign = 3 ** (r // 3 - 3)
            residue = -geometry % (3 ** t)
            assert companion_counts(residue, 3 ** t, 3 ** r) == (expected_per_sign,) * 2
        if r >= 27:
            expected_per_sign = 3 ** (r // 3 - 4)
            assert companion_counts(lambert % modulus, modulus, 3 ** r) == (expected_per_sign,) * 2
        elif r == 9:
            positive, negative = companion_counts(lambert % modulus, modulus, 3 ** r)
            assert positive + negative == 1
        print(f"r={r}: exact contact precision {t}, first error digit {unit}")


if __name__ == "__main__":
    main()

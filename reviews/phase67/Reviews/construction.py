from bisect import bisect_right
from hashlib import sha256

word = "1"
ell = [1]
for t in range(1, 12):
    word = word + "1" + "0" * t + "1" + word
    ell.append(len(word))
N = len(word)
allowance = [2 * (j + 1).bit_length() + 8 for j in range(N)]
best = [0] * N
excess = 0
for d in range(1, N):
    k = bisect_right(ell, d) - 1
    match = 0
    for j in range(N - 1, d - 1, -1):
        match = match + 1 if word[j - d] == word[j] else 0
        if match > ell[k] + allowance[j]:
            raise RuntimeError(("ceiling", j - d, j, match))
        excess = max(excess, match - d)
        best[j] = max(best[j], match)

X = ell[9]
first = [N] * (X + 1)
largest = 0
for j, height in enumerate(best):
    for n in range(largest + 1, min(X, height) + 1):
        first[n] = j
    largest = max(largest, height)

print("prefix", N, sha256(word.encode("ascii")).hexdigest())
print("pairs", N * (N - 1) // 2, "max truncated L-d", excess)
for a, b in [(1, 10), (1, 4), (49, 100), (1, 2), (3, 4)]:
    if X + (a + b) * X // b > N:
        raise RuntimeError("incomplete prefix for density check")
    actual = planted = 0
    for n in range(1, X + 1):
        cap = (a + b) * n // b
        eligible = first[n] <= cap
        guaranteed = any(5 * 2**k - 1 <= cap and n <= m
                         for k, m in enumerate(ell[:-1]))
        in_envelope = any(m <= cap and n <= m + allowance[cap]
                          for m in ell)
        if (guaranteed and not eligible) or (eligible and not in_envelope):
            raise RuntimeError(("interval coverage", a, b, n))
        actual += eligible
        planted += guaranteed
    print("delta", a, b, "X", X, "actual", actual, "planted", planted)

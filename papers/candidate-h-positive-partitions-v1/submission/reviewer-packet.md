# Reviewer packet — Theorem B (draft, not sent)

**Exact statement.** Let C > 2 log 2, L = log p, l = log L. For all sufficiently large primes p, every B in F_p^x and every integer H with exp(C L / l) <= H < p/2, every element of F_p is a sum of a subset of the entries B^m/m (H <= m < 2H, indexed by m).

**Evidence label.** Paper proof. No Lean formalization. No external input beyond the Leibniz determinant expansion, Fourier inversion on F_p, Gauss's lemma, Lagrange interpolation and the elementary divisor bound of Lemma 3.1 of the paper.

**Proof (shortest complete route).** [paper.tex](../paper.tex), Section 3, Steps 1–5, with parameters alpha in (log 2 / C, 1/2), K > 1/(alpha C), r = ceil(K l), d = ceil(l^3), J odd near 8(d + r + 1).

1. A missed target gives t != 0 with sum (y_m/p)^2 <= L/4 (Fourier inversion, log cos x <= -x^2/2); at most (L/4) H^(2 alpha) indices fail |y_m| <= p H^(-alpha).
2. At least H/(16 J) odd k have all (J + 2i) k good, 0 <= i <= d + r.
3. For such k the integers z_i = (J + 2i) y_{(J+2i)k} are congruent to c R^i with R = B^(2k). Every r x r minor of (z_{i+j}) is divisible by p^(r-1) and smaller than that by the Leibniz expansion bound, hence zero. This gives a rational recurrence Q.
4. A pigeonhole polynomial P of degree <= d and height <= p^(1/d) vanishes at R. An irreducible factor f gives an exact integer recurrence and divides Q (Bezout), so R lies in a set of exp(o(L/l)) values.
5. The integer v = J k y_{Jk} satisfies v^2 = t^2 R^J mod p, |v| <= 1.25 p H^(1-alpha) and k divides v. So v takes at most exp(o(L/l)) 8 H^(1-alpha) values, each from at most tau(|v|) values of k. This contradicts step 2 because alpha > log 2 / C.

**Steps on which review is wanted.**

- (a) Step 3: divisibility of the minors by p^(r-1) and the size comparison, including the choice K alpha C > 1.
- (b) Step 4: the Bezout argument and the ranges of starts in the two recurrences.
- (c) Step 5: that t is common to all k, which is what limits v to two residue classes per ratio, and the final inequality alpha C > log 2.
- (d) Whether known short-window exponential-sum bounds already imply the statement.

**Reproduction.** The partition construction built on Theorem B is replayed for small stages by the scripts listed in [VERIFICATION.md](../VERIFICATION.md). No replay of Theorem B at large p exists.

Cross-model review is not independent human peer review.

# Phase 40 · Wave I · Tracks G & H (`W1-GH-Sonnet`): packet resets, defect series and partial joint information

Companion verifier: [`scripts/phase40_packets_information_sonnet.py`](../../scripts/phase40_packets_information_sonnet.py) (stdlib only, exact `int`/`Fraction` arithmetic, internal AST audit; `python -B scripts/phase40_packets_information_sonnet.py` exits 0 with `SUMMARY: 294869 [exact] checks passed; zero floats; exit 0`).

This note was written independently of the Astra Tracks G & I team. It changes no registry entry, no benchmark status in `BC-01`…`BC-50`, and no existing file. Cross-model review is not independent human peer review.

## 0. Header

**Exact mathematical target.**

* **G.** (G1) Natural packet resets inside classical series, without artificial compensating end terms. (G2) A sharp theorem for *approximate* packet resets: for a packet series with packet types (q_l, P_l), defect δ_l ∈ [0,1) and length L_l, decide when radix amplification b^{L_l} preserves Dim_FS = 0 or < 1 of the structured part, and when the defect series carries its own classification. (G3) Decide whether a classical remainder reaches Dim_FS < 1 by approximate resets or delay-lattice compression, or prove a sharp phase-amplification barrier for the CR-07 / BBP-type tails.
* **H.** (H1) The GF-217 Hall inequalities as an *inverse selection principle*, with explicit remainder-dimension lower bounds for structured systems. (H2) Partial joint-information bounds: lower bounds on dim_J(Ay) from marginals plus mutual information, and their arithmetic upper counterparts. (H3) Arithmetic correlated normal heads, testing dim_FS(x) ≥ 1 − Dim_FS(x − y), or the exact bottleneck. (H4) The two GF-218 geometry problems: completeness of (ℝ/D_b, d_b), and three reals of dimension 1/2 with pairwise normal differences by a non-tiling mechanism.

**Established inputs** (cited, not reproved): GF-217 (carry recursion, Hall/contrapolymatroid, weighted greedy, base-polytope sharpness); the Phase 39 Rational Packet Theorem and phase formula (`notes/phase39/w1-partitions-states-sol.md`); CR-01 (Kernel-verified cyclotomic classification of finite combinations of the rays T_m) and CR-02; GF-216 (unique-minimum criterion); GF-218 (Hamming-cube heads, d_b non-separability, BA-99 cyclic-tiling barrier); the block-entropy characterization of finite-state dimension; the Weyl criterion for tuples; lifting the exponent; Bertrand's postulate; the prime number theorem.

**Current decisive obstruction.** The Phase 39 packet machinery needs the packet sum Π_l = Σ_{n in packet l} c_n b^{E_l − n} to be an integer, or to have a *bounded-denominator* fractional part. For a series with natural coefficients the packet sums have unbounded coprime denominators (Theorem 4.2), so the label count grows exponentially and the method degenerates. For the joint problems, GF-217 only yields *lower* bounds on Dim of the remainders; it never yields upper bounds (Proposition 5.4), so equalities and non-normality need an arithmetic input.

**Proposed method.** (a) An exact defect calculus Π_l = N_l + δ_l with the phase recursion Φ_l = {b^{L_l} Φ_{l−1} + δ_l}, splitting a defect into a transient b-adic part and a persistent coprime part. (b) A cyclotomic reset theorem (Theorem 3.1) that finds natural bounded-denominator resets inside the CR-01 rays by a Teichmüller / lifting-the-exponent argument. (c) A rank form of CR-01 for joint normality of ray tuples (Theorem 5.1), combined with reset upper bounds to obtain two-sided partial joint-information bounds (Theorem 5.2).

**Independent alternative.** Instead of packet labels, count *distinct phase cylinders* (the finite measurement in §4) or use the Hall polymatroid alone. Both are included only as comparisons; neither proves anything about a classical constant.

**Weakest sufficient new theorem.** For G: a reset criterion of the form "some u has Φ_d | P_u" together with a bound Dim_FS ≤ p(u − c_min) / ((p − 1)u), giving *quantitative* sub-unit dimension for explicit natural ray sums (Theorem 3.1). For H: the pair (T_1, T_2) in base 2 has joint dimension in [1, 5/4] although both marginals are normal (Theorem 5.2).

**Evidence classification.** Every claim below carries one label: *Kernel-verified* (registry, cited), *Lean-supported paper proof* (not used for new results here), *Paper proof* (new, proved in this note by hand, not formalized in Lean), *Finite certificate* (exact check in the verifier on a stated finite range), *External input*, or *Open*. Finite digit statistics and finite checks are never used as proofs of asymptotic statements.

### Summary of results

| # | Result | Label | Verifier |
|---|---|---|---|
| 2.1 | Exact defect decomposition Π_l = N_l + δ_l and phase recursion | Paper proof | §A, 3 defect families to l = 24 |
| 2.3 | Bounded-label stability and free-support bound Dim_FS ≤ upper support density | Paper proof | §N, §B |
| 2.5 | Universality: every real is a defect series | Paper proof | §X (116 digits) |
| 3.1 | Cyclotomic bounded-denominator reset criterion for rays T_m | Paper proof (p-adic) | §N |
| 3.2 | T_1 + 2T_2: 1/3 ≤ dim ≤ 1/2, 3/5 ≤ Dim ≤ 3/4 | Paper proof | §N, §N2 |
| 3.3 | T_1 + (2/3)T_2 and 3T_1 + 2T_2: dim ≤ 1/4, Dim ≤ 1/2 | Paper proof | §N |
| 3.4 | T_20 + T_28 + T_35 in base 2 (CR-06 flagged non-normal): dim ≤ 7/10, Dim ≤ 7/8 | Paper proof | §N |
| 4.1 | No positional reset of consecutive blocks of Σ 1/(n b^n) | Paper proof | §D (57,256 blocks) |
| 4.2 | Exact phase-denominator law, ln den ~ N (log₂ den ~ N / ln 2) | Paper proof modulo PNT (External input) | §D (43,258 pairs) |
| 4.3 | Delay-lattice coverage ≤ A (log_b(AN) + 1) | Paper proof | §D |
| 5.1 | Rank criterion for joint normality of ray tuples; r ≤ φ(d) | Paper proof from CR-01 + Weyl | §H |
| 5.2 | dim_J(T_1, T_2) ∈ [1, 5/4], mutual information rate ≥ 1/2 (≥ 3/4 along a subsequence) | Paper proof | §H, §N |
| 5.3 | Hall inverse-selection deficit polymatroid and greedy bound | Paper proof, Finite certificates | §P |
| 5.4 | Direction obstruction: Hall bounds are up-closed | Paper proof | none needed |
| 5.4b | d_b(T_1 + 2T_2, N_2) ≥ 1/2, d_b(3T_1 + 2T_2, N_2) ≥ 3/4, d_b(T_20 + T_28 + T_35, N_2) ≥ 3/10 | Paper proof (via GF-218 bound) | §N |
| 5.5 | Necessary information budget for three dimension-1/2 reals | Paper proof | §P |
| 5.6 | Multiscale counting barrier (combinatorial relation only) | Paper proof | §M |
| — | Completeness of (ℝ/D_b, d_b); non-tiling triple | **Open** | — |

## 1. Conventions and cited inputs

Throughout, b ≥ 2, p is an odd prime with p ∤ b, d = ord_p(b), and T_m = Σ_{j≥0} 1/(m p^j b^{m p^j}) (CR-01). For a real x, H_L(x; N) is the Shannon entropy of the empirical distribution of the overlapping length-L base-b windows starting at positions n ≤ N. Then

```math
dim_FS(x) = inf_L liminf_N H_L(x;N) / (L log b),
Dim_FS(x) = inf_L limsup_N H_L(x;N) / (L log b).
```

For a tuple x = (x_1,…,x_r) the windows are r-tuples of windows, and dim_J(x) = inf_L liminf_N H_L(x;N) / (L log b) ∈ [0, r]; x is jointly normal iff dim_J(x) = r (Weyl criterion for tuples: iff every nonzero integer combination is normal).

**Carry lemma (GF-217, Kernel-verified).** For an integer matrix A with rows a_k, the digits of (A x)_k are determined by the window of x and a carry κ in a set of at most ‖a_k‖₁ values, so

```math
H_L((Ax)_K) ≤ H_L(x) + Σ_{k∈K} log ‖a_k‖₁ .
```

In particular, for a unimodular matrix U, H_L(Ux) = H_L(x) + O(1) uniformly in L and N.

**Hall form (GF-217).** If A y is jointly normal (A of full row rank r), then Σ_{i∈V} Dim_FS(y_i) ≥ r − rk_A(V^c) for every V ⊆ [m], where rk_A(V^c) is the rank of the columns of A outside V.

**CR-01 (Kernel-verified).** F = Σ_{m∈M} a_m T_m (a_m ∈ ℚ) is normal in base b iff Φ_d divides none of P_u(X) = Σ_m a_m X^m / (m p^{j_m(u)}), S ≤ u < pS, where S ≥ max M and j_m(u) = max{j : m p^j ≤ u}.

**Evidence conventions.** "Paper proof" below means a complete hand proof from the stated inputs. Where a proof sketch compresses a standard step, the step is named.

## 2. Defect calculus (G1, G2)

Let z = Σ_n c_n b^{−n} with bounded rational c_n, let 0 = E_0 < E_1 < … be packet ends, L_l = E_l − E_{l−1}, and

```math
Π_l = Σ_{E_{l−1} < n ≤ E_l} c_n b^{E_l − n} = N_l + δ_l,   N_l = ⌊Π_l⌋ ∈ ℤ,  δ_l ∈ [0,1).
```

**Theorem 2.1 (exact defect decomposition; Paper proof).** z = z̃ + Δ with z̃ = Σ_l N_l b^{−E_l} and Δ = Σ_l δ_l b^{−E_l}. The past phase θ_n = {Σ_{m≤n} c_m b^{n−m}} satisfies, at packet ends,

```math
Φ_l := θ_{E_l} = { b^{L_l} Φ_{l−1} + δ_l },   Φ_0 = 0,
```

and Φ_l is the fractional part of b^{E_l} (δ_1 b^{−E_1} + … + δ_l b^{−E_l}). Inside packet l, θ_n = {b^{n−E_{l−1}} Φ_{l−1} + (partial packet sum)}.

*Proof.* Π_l is the scaled packet sum and N_l is an integer, so reducing mod 1 gives the recursion; the formula for Φ_l follows by induction. ∎

*Finite certificate (verifier §A).* The recursion reproduces the directly computed θ_{E_l} exactly for all l ≤ 24, for three defect families on a square-packet series of types (v₂(l), v₃(l)) with q = b(j+1)+1, P = 4(2j+3): exact reset (δ_l = 0; all den(Φ_l) = 1), b-adic (δ_l = 2^{−l}; max den(Φ_l) = 16,777,216 = 2^24), and coprime growing (δ_l = 1/(2l+1); max den(Φ_l) = 96,845,140,757,687,397,075).

**Proposition 2.2 (transient vs persistent defects; Paper proof).** Write δ_l = u_l / (b^{m_l} w_l) with gcd(w_l, b) = 1 and gcd(u_l, b w_l) = 1. Decompose Φ_l = Φ_l^{(b)} + Φ_l^{(c)} by the partial fractions of the denominator b^m w.

1. *Transient b-adic part.* Multiplication by b^{L_l} kills any b-power denominator b^m with m ≤ L_l: a b-adic defect is *forgotten* after one packet unless its delay m_l exceeds the next packet length.
2. *Persistent coprime part.* On (1/W)ℤ/ℤ with gcd(W, b) = 1 the map x ↦ b^{L} x is a *bijection*. Hence a coprime phase is never forgotten: it evolves by the affine permutation x ↦ b^{L_l} x + δ_l^{(c)} of ℤ/W. If the w_l | W are bounded, the coprime state space has ≤ W states. If the w_l are unbounded, the state space is unbounded.

*Proof.* (1) is multiplication of a b-adic fraction by a sufficiently high power of b. (2): b is a unit mod W, so x ↦ b^{L} x is a permutation of ℤ/W. ∎

**Lemma 2.3a (free-support bound; Paper proof).** Suppose the digit string of x vanishes outside a set S ⊆ ℕ that is a union of intervals (a_k, e_k] with e_k − a_k → ∞ and #{k : e_k ≤ N} = o(N/L) for each fixed L. Then

```math
Dim_FS(x) ≤ limsup_N |S ∩ [1,N]| / N,   dim_FS(x) ≤ liminf_N |S ∩ [1,N]| / N.
```

*Proof.* Fix L. All but o(N) windows lie entirely inside S or entirely outside S. Windows outside S are the all-zero word. The empirical window distribution is a mixture of the all-zero word (weight 1 − w_N − o(1)) and a distribution on b^L words (weight w_N + o(1)), where w_N = |S ∩ [1,N]| / N. By the mixing-entropy bound H(Σ λ_i P_i) ≤ Σ λ_i H(P_i) + H(λ), H_L ≤ w_N L log b + log 2 + o(1). Divide by L log b, take limsup / liminf in N, then L → ∞. ∎

**Theorem 2.3 (bounded-label stability; Paper proof).** Let z = Σ_l Π_l b^{−E_l} with Π_l ≥ 0, Π_l < C b^{λ_l}, and suppose there is Q_0 with Q_0 Π_l ∈ ℤ for all large l. Put N_l = ⌊Π_l⌋, so N_l has at most λ_l + log_b C + 1 digits, and let S = ∪_l (E_l − λ_l − C', E_l] with constants C' = O(1). If S satisfies the hypotheses of Lemma 2.3a (in particular, the sets (E_l − λ_l − C', E_l] are eventually disjoint), then Dim_FS(z) and dim_FS(z) are at most the upper and lower densities of S respectively.

*Proof.* δ_l ∈ (1/Q_0)ℤ ∩ [0,1). Hence Φ_l ∈ (1/Q_0)ℤ/ℤ, a set of at most Q_0 elements. In a gap (E_l, E_{l+1} − λ_{l+1} − C'] the digits of z coincide with the digits of b^{n−E_l} Φ_l, i.e. a deterministic sequence determined by Φ_l: either terminating (Φ_l b-adic) or purely periodic with period ≤ Q_0. A tail of size < b^{−(R+L)} cannot alter an L-window unless the digits of Φ_l contain a run of R digits equal to b − 1; but the expansion of a rational non-b-adic number has runs of length ≤ Q_0, and a b-adic Φ_l has a terminating (zero) expansion. So outside S, an L-window is a function of the label (Φ_l, offset), which takes O(Q_0²) values: the entropy contributed per window is O(log Q_0), and O(log Q_0) / (L log b) → 0 as L → ∞. Inside S an L-window has entropy ≤ L log b. Carries from the integer parts N_l b^{−E_l} into the preceding gap are confined to R = O(Q_0) digits. The same mixing argument as Lemma 2.3a then gives the claim with S thickened by O(Q_0) positions per block, which does not change the density. ∎

**Proposition 2.4 (sparse b-adic defects; Paper proof, Finite certificate).** If δ_l = ν_l / b^{m_l} with 1 ≤ ν_l ≤ A < b^w, then Δ has at most w · #{l : E_l + m_l ≤ N} nonzero digits among the first N, and nonzero digits occur only within w places of E_l + m_l. If the number of packets up to N is o(N) and carry ripples from adding Δ to z̃ have total length o(N), then Dim_FS(z) = Dim_FS(z̃) and dim_FS(z) = dim_FS(z̃), since finite-state dimensions are invariant under modifications on a set of density zero (entropy is continuous on b^L symbols).

*Finite certificate (verifier §B).* b = 3, ν_l ≤ 5, 29 packets with delays m_l = l + (l² mod 7): 41 nonzero digits among the first 900, bounded by w · (#packets) = 2 · 29 = 58. Disjoint free-digit blocks in base 2 reproduce their padded numerators exactly (support 99 of 349 positions).

**Proposition 2.5 (universality; Paper proof, Finite certificate).** Every real x ∈ [0,1) is a defect series. Take c_n = 0 except at the packet ends, where the free end coefficient is the finite b-adic number c_{E_l} = δ_l = 0.x_{E_l+1} … x_{E_l+L_{l+1}} ∈ [0,1) (the digits of the *next* packet). Then Π_l = δ_l, N_l = 0, and Σ_l δ_l b^{−E_l} = x exactly, since the blocks of digits are disjoint. Consequently no classification of *arbitrary* defect series by (q_l, P_l, δ_l, L_l) exists; any structure theorem must restrict the defect class, as Theorem 2.3 does. (Verifier §X: a prescribed 116-digit string is reproduced exactly.)

**Corollary 2.6 (answer to G2).** Radix amplification b^{L_l} preserves Dim_FS < 1 of the structured part in two situations:

* *Bounded coprime memory:* all denominators of the packet sums divide a fixed Q_0, and the integer packets have support S of upper density d̄ < 1 (Theorem 2.3). Then Dim_FS ≤ d̄(S) and dim_FS ≤ lower density of S.
* *b-adic defects with o(N) support:* Proposition 2.4: Dim_FS and dim_FS of z equal those of z̃.

The mechanism fails once the coprime denominators of Φ_l are unbounded (Proposition 2.2(2)): the label set grows without bound, and Proposition 2.5 shows that this is sharp, since defects with unbounded information (b-adic with unbounded numerators and delays, or unbounded coprime denominators) can encode an arbitrary real. The defect series admits its own classification exactly when z̃ + Δ lies in a classified family; for the ray family this is CR-01 (§5), where the whole F, not the defect alone, is classified.

## 3. Natural cyclotomic resets (G1)

**Theorem 3.1 (cyclotomic reset; Paper proof).** Let F = Σ_{m∈M} a_m T_m with a_m ∈ ℚ, S = max M, and suppose u ∈ [S, pS) satisfies Φ_d | P_u. Put c_m = m p^{j_m(u)} (so c_m ≤ u < p c_m), c_min = min_m c_m, and J' = max_m (−v_p(a_m / c_m)). Take the packets (u p^{k−1}, u p^k] (k ≥ 1), with initial block positions ≤ u, and let

```math
Π_k = Σ_{m∈M} a_m b^{(u − c_m) p^k} / (c_m p^k).
```

(The terms of F in packet k are exactly the positions n = c_m p^k.) Then, for every k ≥ 1:

1. Q_0 Π_k ∈ ℤ, where Q_0 = p^{max(J'−1, 0)} · lcm of the prime-to-p parts of the denominators of a_m / c_m.
2. If all a_m ≥ 0 then 0 ≤ Π_k < C b^{(u − c_min) p^k}, so N_k = ⌊Π_k⌋ occupies digits in (c_min p^k − C', u p^k], and if c_min p ≥ u these windows are disjoint across k.
3. If all a_m ≥ 0 and c_min p ≥ u then, with S_F = ∪_k (c_min p^k − C', u p^k],

```math
Dim_FS(F) ≤ p (u − c_min) / ((p − 1) u),   dim_FS(F) ≤ (u − c_min) / ((p − 1) c_min).
```

*Proof.* (1) The Teichmüller lift ζ ∈ ℤ_p of b mod p is a primitive d-th root of unity, and b^{p^k} ≡ ζ (mod p^{k+1}). Since d | p − 1 we have ζ^{p^j} = ζ, so ζ^{c_m} = ζ^m. Hence b^{(u − c_m)p^k} ≡ ζ^{u−m} (mod p^{k+1}), and

```math
p^k Π_k ≡ ζ^u Σ_m (a_m / c_m) ζ^{−m} = ζ^u P_u(ζ^{−1}) = 0 (mod p^{k+1−J'}),
```

because ζ^{−1} is again a primitive d-th root of unity and Φ_d | P_u. Dividing by p^k, v_p(Π_k) ≥ 1 − J'. The prime-to-p part of the denominator of Π_k divides that of Σ_m a_m / c_m. (2) is the size bound; the digits of N_k b^{−u p^k} lie below position u p^k and above c_min p^k − C'. (3) follows from Theorem 2.3 and Lemma 2.3a: the density of S_F up to N = u p^k equals Σ_{i≤k}(u − c_min) p^i / (u p^k) → p (u − c_min) / ((p − 1) u), and at N = c_min p^k it equals Σ_{i<k}(u − c_min) p^i / (c_min p^k) → (u − c_min) / ((p − 1) c_min), the minimum over a gap. ∎

*Finite certificate (verifier §N).* For k = 1…6, Q_0 Π_k ∈ ℤ on every case below; the prefix identity Σ (initial + packets) = Σ_{m ∈ M} a_m Σ_{m p^j ≤ u p^K} 1/(m p^j b^{m p^j}) holds exactly; and max_k [bit_length(N_k) − (u − c_min) p^k] = −1 for T_1 + 2T_2, −2 for T_1 + (2/3)T_2, −1 for 3T_1 + 2T_2 (k ≤ 6).

**Corollary 3.2 (T_1 + 2T_2; b = 2, p = 3; Paper proof).** Here u = 2, c = (1, 2), Π_k = (2^{3^k} + 1) / 3^k ∈ ℤ for all k (lifting the exponent: v_3(2^{3^k} + 1) = k + 1; *Finite certificate* for k ≤ 12). The binary digits of z = T_1 + 2T_2 vanish outside S' = ∪_{k≥0} (3^k, 2 · 3^k] up to position 1 (*Finite certificate*: prefix of length 1458, all ones lie in S' apart from position 1; 540 ones). Moreover:

```math
dim_FS(z) ≤ 1/2,   Dim_FS(z) ≤ 3/4,   dim_FS(z) ≥ 1/3,   Dim_FS(z) ≥ 3/5.
```

The lower bounds: block k of z consists of the digits 1…3^k of the binary expansion of 3^{−k}, except that the last digit is 1 (since N_k − 1 ≡ 3^{−k} − 1 (mod 2^{3^k}), N_k − 1 is even). The expansion of 3^{−k} is purely periodic with period t = φ(3^k) = 2 · 3^{k−1} (2 is a primitive root mod 3^k). Over the t window starts of a full period, the number of occurrences of a length-L word w equals the number of *units* modulo 3^k in an interval of length 3^k / 2^L, hence (2/3) 3^k / 2^L ± 2. So the windows from the first t offsets of each block are uniform up to relative error O(2^L / 3^k) → 0. The remaining 1/3 of a block (a half period) is unconstrained. By concavity of entropy, H_L(N) ≥ λ(N) L log 2 (1 − o(1)) with λ(N) the fraction of positions in these uniform parts, whose exact limit values are 1/3 (minimum, at N = 3^k) and 3/5 (maximum, at N = (5/3) 3^k). *Finite certificate:* for k = 2…7 and L = 1…6 the window counts over a full period equal the unit counts exactly (max deviation 39/32 < 2); densities in §N2 approach 3/4 and 1/2.

This is a **natural** exact reset: no end coefficient is adjusted. At u = 2 the polynomial is P_2(X) = (1/1)·X + (2/2)·X² = X(1 + X), and Φ_2 = 1 + X divides it: for p = 3, b = 2 the Teichmüller root is ζ = −1 and the two terms cancel at every packet through v_3(2^{3^k} + 1) = k + 1. It is *not* a sub-sum of ln 2 (the coefficient 2 on T_2 is not available there).

**Corollary 3.3 (T_1 + (2/3)T_2 and 3T_1 + 2T_2; Paper proof).** For T_1 + (2/3)T_2: u = 3, c = (3, 2), P_3(X) = (X + X²)/3, Π_k = (2^{3^k} + 1) / 3^{k+1} ∈ ℤ. Digits vanish outside ∪_k (2 · 3^k, 3^{k+1}]; Dim_FS ≤ 1/2 and dim_FS ≤ 1/4. For the integer combination 3T_1 + 2T_2 (a_1 = 3, a_2 = 2; u = 3, c = (3, 2)) the packet sums are 3 Π_k, still integers, with the same support and the same bounds. By CR-02 these two (a = 2 and a = 2/3) are the only two-term resets T_1 + aT_2 for b = 2, p = 3 (*Finite certificate*: the only solutions with |num| ≤ 12, den ≤ 12 are 2 and 2/3).

**Corollary 3.4 (T_20 + T_28 + T_35 in base 2, p = 3; Paper proof).** This unit-coefficient sub-sum of the CR-07 decomposition is non-normal by CR-06 (Phase 38). Theorem 3.1 gives a quantitative form: Φ_2 | P_u for every u ∈ {84, …, 104}; at u = 84: c = (60, 84, 35), c_min = 35, Q_0 = 140, so

```math
Dim_FS(T_20 + T_28 + T_35) ≤ 7/8,   dim_FS(T_20 + T_28 + T_35) ≤ 7/10.
```

Here u = 84 is the smallest zero in [35, 105) and the bound is not optimized over u. The packet sums are *not* integers; only Q_0 Π_k ∈ ℤ with Q_0 = 140 (*Finite certificate* for k ≤ 3; p-adic proof for all k). The bound is nevertheless valid by Theorem 2.3 (bounded labels: Φ_k ∈ (1/140)ℤ/ℤ). The statement is about a *finite* partial sum of rays, not about ln 2 or CR-07 as a whole; changes no benchmark status.

**Proposition 3.5 (two-term resets exist only for φ(d) = 1; Paper proof, Finite certificate).** For M = {1, 2} the polynomial P_u = α X + β X² is divisible by Φ_d iff ζ_d = −α / β ∈ ℚ, i.e. iff d ∈ {1, 2}, i.e. iff p | b² − 1. So for pairs such as (b, p) = (2, 5), (2, 7), (3, 5), (3, 7) there is *no* natural two-term T_1 + aT_2 reset. (Verifier: 8 pairs (b, p), grid |num|, den ≤ 9: number of resets is positive exactly when φ(d) = 1.)

**Answer to G1.** Natural exact (bounded-denominator) packet resets *do* occur inside the CR-01 ray family, through the cyclotomic coincidence Φ_d | P_u. For d ≤ 2 (p | b² − 1) already a two-term ray sum resets (T_1 + 2T_2 and T_1 + (2/3)T_2 in base 2). For d with φ(d) ≥ 2 a reset needs a ℚ-linear dependence among the values P_u(ζ_d) ∈ ℚ(ζ_d) ≅ ℚ^{φ(d)}: it is forced for more than φ(d) rays (Theorem 5.1), and for two terms T_1, T_2 it is impossible (Proposition 3.5). In none of the cases is an artificial compensating end term needed. The combinations that reset are *not* the classical constants themselves (the pattern 1, 2 is not that of ln 2); the finite unit-coefficient sub-sum of Corollary 3.4 is the nearest classical instance.

## 4. Barriers for classical tails (G3)

The classical tail is R_K = Σ_{n>K} 1/(n b^n) (a CR-07 / BBP-type remainder: ln 2 = Σ_{n≥1} 1/(n 2^n)).

**Theorem 4.1 (no positional reset; Paper proof, Finite certificate).** Let (K, K'] contain a prime q with q ∤ b and 2q > K'. Then v_q(Σ_{K<n≤K'} 1/(n b^n)) = −1; in particular the block sum is not b-adic and Q_0 · (block sum) ∉ ℤ for any Q_0 coprime to q. Every doubling block (K, 2K] satisfies this by Bertrand's postulate. Consequently *no sequence of consecutive blocks of the series Σ 1/(n b^n) with K_{l+1} ≥ 2 K_l can be a bounded-denominator packet system*: the set of primes entering Q_0 would have to grow without bound.

*Proof.* Among n ∈ (K, K'] only n = q is divisible by q (2q > K'), and q ∤ b. ∎

*Finite certificate (verifier §D).* For b ∈ {2, 3, 4, 5, 6, 10} and K' ≤ 140, v_{q'}(Σ_{K<n≤K'} 1/(n b^n)) = −1 for q' = the largest prime ≤ K' whenever q' > max(K, largest prime factor of b): 57,256 blocks.

**Theorem 4.2 (exact phase-denominator law; Paper proof modulo PNT).** Let A_N = Σ_{m≤N} 2^{N−m} / m, the past phase numerator, and for h ≥ 1 put

```math
M_h = Σ_{u=1}^{h} 2^{h−u} Π_{i≠u, i≤h} i.
```

For an odd prime p with √N < p ≤ N and h = ⌊N/p⌋: p divides den(A_N) iff p ∤ M_h. Hence for each fixed H,

```math
ln den(A_N) ≥ (1 − 1/(H+1)) N − O_H(1),
```

since primes with h ≤ H carry log mass (1 − 1/(H+1) − o(1)) N (PNT, External input) and only finitely many primes divide any of M_1, …, M_H. So ln den(θ_N) ~ N: the phase needs ≈ N / ln 2 bits.

*Proof of the law.* Only m = pu with u ≤ h has p in the denominator of 2^{N−m}/m (since p² > N); so v_p(A_N) ≥ −1, and v_p(A_N) = −1 iff Σ_{u≤h} 2^{N−pu}/u ≢ 0 (mod p). By Fermat 2^{pu} ≡ 2^u, so this is 2^N Σ_u 2^{−u}/u ≡ 2^{N−h} M_h / h! (mod p), a unit multiple of M_h. ∎

*Finite certificate (verifier §D).* For N ≤ 700: all 43,258 pairs (N, p) with √N < p ≤ N, p odd, satisfy the law; 201 of them are exceptional (p | M_h), from the (p, h) ∈ {(5, 2), (17, 11), (19, 15), (29, 13), (131, 4)}, so the law is not vacuous. Bit lengths of the odd part of den(A_N): 65, 130, 205, 287, 418 for N = 50, 100, 150, 200, 300, within 8 bits of the odd part of lcm(1..N), with bits/N rising from 13/10 to 209/150 (the limit is 1/ln 2 = 1.4427…).

**Theorem 4.3 (delay-lattice coverage; Paper proof, Finite certificate).** A coefficient 1/m lies in the lattice {a / (D b^k) : 1 ≤ a ≤ A, k ≥ 0} iff m a = D b^k for some a ≤ A, so the number of such m ≤ N is at most A (⌊log_b(A N / D)⌋ + 1) = O(A log N): coefficient 1/m is *almost never* a short b-adic multiple. (Verifier: for m ≤ 5000 and (D, A, b) ∈ {(1,1,2), (3,2,2), (7,5,3), (12,9,2)} the counts 13, 11, 6, 23 are within the bounds 13, 24, 40, 108.)

**Corollary 4.4 (phase-amplification barrier for classical tails).** For R_K and the Phase 39 packet method:

* positional packets fail by Theorem 4.1;
* packets with *delayed* defects (δ_l ∈ b^{−m}ℤ) fail because the coefficients 1/n are not in a short delay lattice (Theorem 4.3), and the coprime parts of the defects are the denominators of Theorem 4.2;
* the phase at time N has denominator with ln den(θ_N) ~ N (Theorem 4.2), so the label set is unbounded, and the bounded-label hypothesis of Theorem 2.3 fails for every Q_0.

This is a **method barrier**, not evidence of normality: it says the packet-compression approach cannot lower Dim_FS of R_K, not that R_K is normal. **Open:** whether some other transducer compresses the CR-07 tails; this note does not settle that.

*Finite measurement (not a theorem).* Among the first 600 phases θ_n of ln 2 in base 2, the top 20-digit cylinders take 599 distinct values: no recurrence of the phase at that resolution.

## 5. Joint information and the Hall principle (H1–H4)

### 5.1 Rank form of CR-01 (H3 arithmetic input)

**Theorem 5.1 (joint normality of ray tuples; Paper proof from CR-01 and Weyl).** Let F_i = Σ_m a_{i,m} T_m (i = 1,…,r; a_{i,m} ∈ ℚ) with a common S, and let P_u^{(i)} be the polynomials of CR-01. Put v_u^{(i)} = P_u^{(i)}(ζ_d) ∈ ℚ(ζ_d) ≅ ℚ^{φ(d)}. Then (F_1,…,F_r) is jointly normal in base b iff for every u ∈ [S, pS) the vectors v_u^{(1)},…,v_u^{(r)} are ℚ-linearly independent. In particular r ≤ φ(d), and the partial rank ρ(F) = min_u rank_ℚ(v_u^{(i)}) measures the failure.

*Proof.* By Weyl, joint normality iff every nonzero λ ∈ ℤ^r gives a normal Σ λ_i F_i. P_u is linear in the coefficients, so the polynomial of Σ λ_i F_i is Σ λ_i P_u^{(i)}, and by CR-01 it is normal iff Φ_d does not divide Σ λ_i P_u^{(i)} for any u, i.e. iff Σ λ_i v_u^{(i)} ≠ 0 for every u. Rational kernels are spanned by integer vectors. ∎

*Finite certificates (verifier §H).* With b = 2, nested blocks of non-multiples of p, the minimum over u ∈ [S, pS) of the rank of the block vectors is φ(d) in each of the following cases (so the tuple is jointly normal):

| p | d = ord_p(2) | φ(d) | block tuple (heads K) |
|---|---|---|---|
| 5 | 4 | 2 | (T_2, T_3) from K = (1,2,3) |
| 7 | 3 | 2 | (T_2, T_3) from K = (1,2,3) |
| 11 | 10 | 4 | 4 blocks, K = (1,…,5) |
| 13 | 12 | 4 | 4 blocks, K = (1,…,5) |
| 17 | 8 | 4 | 4 blocks, K = (1,…,5) |
| 19 | 18 | 6 | 6 blocks, K = (1,…,7) |

For p = 3 (φ(d) = 1) every tested pair of disjoint blocks has min-rank ≤ 1 < 2. Rank is bounded by φ(d), so r > φ(d) is impossible: *within a fixed prime p and base b, no more than φ(ord_p(b)) ray combinations are jointly normal.* This complements GF-225, which gives joint uniformity for rays attached to *distinct* primes p_i; here the prime is the same and the obstruction is the finite rank of ℚ(ζ_d).

### 5.2 Partial joint information (H2)

**Proposition 5.2a (Hall with partial dimension; Paper proof).** If dim_J(Ay) ≥ α for a full-row-rank A, then for every V ⊆ [m],

```math
Σ_{i∈V} Dim_FS(y_i) ≥ α − rk_A(V^c).
```

If the s = rk_A(V^c) "other" rows are chosen to complete the (r − s) rows supported on V, then, writing w for Ay, B for the V-supported rows and C for the rest, with joint window entropy H and mutual information I(·;·) at window length L and cutoff N,

```math
H(w_B) = H(w) − H(w_C) + I(w_B; w_C) ≥ H(w) − s L log b + I(w_B; w_C).
```

*Proof.* Choose r − s independent integer combinations B of the rows of A that kill the columns outside V (the left kernel of A_{V^c} has dimension r − s); they are supported on V. Complete them by s rows C of A to a ℚ-basis of the row space; then w = A y is a rational image of (w_B, w_C) of finite index, so H(w) ≤ H(w_B) + H(w_C) + O(1). The carry lemma gives H(w_B) ≤ Σ_{i∈V} H(y_i) + O(1), and H(w_C) ≤ s L log b. The displayed identity is H(X,Y) = H(X) + H(Y) − I(X;Y). If dim_J(w) ≥ α then H(w)(N) ≥ (α − ε) L log b for all large N, so Σ_{i∈V} H(y_i)(N) ≥ (α − s − ε) L log b for all large N; take limsup in N. ∎

**Theorem 5.2 (joint dimension of (T_1, T_2); b = 2, p = 3; Paper proof).**

```math
1 ≤ dim_J(T_1, T_2) ≤ 5/4,
```

and the mutual information rate between the digit streams of T_1 and T_2 satisfies I_N / L ≥ 1/2 − o(1) for all N, and ≥ 3/4 − o(1) along a subsequence of N, although T_1 and T_2 are each normal.

*Proof.* The lower bound is the normality of T_1 (CR-01). For the upper bound, complete λ = (3, 2) to the unimodular matrix U = [[3,2],[1,1]] (det 1). By the carry lemma, H(T_1, T_2) ≤ H(3T_1 + 2T_2) + H(T_1 + T_2) + O(1) ≤ H(3T_1 + 2T_2) + L log 2 + O(1). By Corollary 3.3, liminf H(3T_1 + 2T_2) / (L log 2) ≤ 1/4 and limsup ≤ 1/2; so dim_J ≤ 1 + 1/4. Since I_N = H(T_1) + H(T_2) − H(T_1, T_2) ≥ 2L log 2 − H(3T_1 + 2T_2) − L log 2 − O(1), the mutual-information claims follow with 1 − Dim ≥ 1/2 for all N and 1 − dim ≥ 3/4 along a subsequence. ∎

**Corollary 5.2b.** More generally, for r rays with a reset combination λ (Theorem 3.1), dim_J(F_1,…,F_r) ≤ r − 1 + dim(Σ λ_i F_i). If ρ(F) < r then such a λ exists (a kernel vector at the minimizing u), so the arithmetic partial rank bounds the *joint dimension from above* in terms of the reset bound.

### 5.3 The Hall polymatroid as an inverse selection principle (H1)

For a zero-row-sum integer matrix A (r × m, full row rank r) put

```math
c_A(V) = |V| − r + rk_A(V^c),   ρ_A(V) = r − rk_A(V^c),   V ⊆ [m].
```

GF-217 says: if Ay is jointly normal, the deficit vector δ_i = 1 − Dim_FS(y_i) satisfies δ(V) ≤ c_A(V) for every V.

**Proposition 5.3 (deficit polymatroid; Paper proof, Finite certificate).** c_A is a normalized monotone submodular function, ρ_A is supermodular, and c_A(i) ≤ 1 with c_A([m]) = m − r. For every weight vector θ ≥ 0 the maximum of Σ θ_i δ_i over {δ : δ(V) ≤ c_A(V)} is attained at the greedy vertex (sort θ decreasing and take increments of c_A), so

```math
Σ θ_i Dim_FS(y_i) ≥ Σ θ_i − greedy_A(θ).
```

*Proof.* Rank is submodular on column sets, hence V ↦ rk_A(V^c) is submodular; adding a modular function |V| − r preserves it; monotonicity: adding a column to V removes it from V^c, which lowers the rank by at most 1 while |V| rises by 1. Edmonds' greedy theorem for polymatroids. ∎

*Finite certificates (verifier §P).* For five systems (U(3,4) = differences of 4 heads; two disjoint pairs; the path e_1 − e_2, e_2 − e_3 with an isolated column; (1, −2, 1) with e_3 − e_4; star + pair on 5 columns), submodularity, supermodularity of ρ_A, monotonicity, c_A(i) = 1, and the total capacity c_A([m]) = m − r are verified over all subsets; and for all integer weights θ ∈ {0,…,3}^m the greedy vertex is feasible and equals the best vertex over all permutations (256, 256, 256, 256, 1024 weight vectors).

**Corollary 5.3b (explicit remainder lower bounds; Paper proof).**

* Differences of m heads: A = [e_i − e_1]_{i≥2} gives c_A(V) = 1 for every nonempty V (verified for m = 3,…,6). So if the heads y_i of a common x have jointly normal differences y_i − y_1, then the *total* deficit of the remainders is at most 1: Σ_i (1 − Dim_FS(z_i)) ≤ 1, where z_i = x − y_i. Two remainders of Dim 1/2 exhaust the whole budget, forcing all other remainders to be normal in Dim.
* Disjoint pairs A = [[1,−1,0,0],[0,0,1,−1]]: c_A(V) is the number of pairs {1,2}, {3,4} that V meets (e.g. c_A({1,2}) = 1, c_A({1,3}) = 2); the budgets are per pair and total m − r = 2.
* Path e_1 − e_2, e_2 − e_3 with an isolated column 4: c_A({1,2,3}) = 1 and c_A({4}) = 1, total 2 = m − r.

**H1 conclusion.** As an inverse selection principle, the Hall form says: *given* a structured system (a matrix A), the sets of coordinates that can simultaneously be deficient are exactly the polymatroid, and the greedy weights identify the cheapest coordinate to sacrifice. It provides necessary conditions only (Proposition 5.4).

### 5.4 The direction obstruction and arithmetic correlated heads (H3)

**Proposition 5.4a (the elementary inequality; Paper proof).** For all reals x, y,

```math
dim_FS(x) ≥ dim_FS(y) − Dim_FS(x − y).
```

In particular if y is normal, dim_FS(x) ≥ 1 − Dim_FS(x − y); this is the inequality d_b(x, N_b) ≥ 1 − dim_FS(x) already recorded in GF-218, restated through the carry lemma.

*Proof.* y = x − (x − y), so by the carry lemma H_L(y; N) ≤ H_L(x; N) + H_L(x − y; N) + O(1) for every N and L. Fix L large enough that limsup_N H_L(x − y; N) ≤ (Dim_FS(x − y) + ε) L log b, divide by L log b and take liminf in N. (The normalized entropies are asymptotically nonincreasing in L, so inf_L equals the limit as L → ∞, and the large-L choice is harmless.) ∎

**Proposition 5.4 (direction obstruction; Paper proof).** The Hall constraints Σ_{i∈V} Dim y_i ≥ ρ_A(V) define an *up-closed* region of [0,1]^m (raising any coordinate preserves them) containing (1,…,1). Hence no inequality of the form Dim y_i ≤ f(other data) is a consequence of the Hall / GF-217 / carry-lemma package. Equalities such as dim_FS(x) = 1 − Dim_FS(x − y) need an *arithmetic* upper bound on a combination, which in the CR-01 family is supplied only by a reset (Theorem 3.1) or by non-trivial rank deficiency (Corollary 5.2b).

**Corollary 5.4b (distance from the normal numbers; Paper proof).** With d_b the Rauzy–Bergelson–Downarowicz metric of GF-218, d_b(x, N_b) ≥ 1 − dim_FS(x). Hence, in base 2,

```math
d_b(T_1 + 2T_2, N_2) ≥ 1/2,   d_b(T_1 + (2/3)T_2, N_2) ≥ 3/4,   d_b(T_20 + T_28 + T_35, N_2) ≥ 3/10.
```

**Arithmetic test.** For x = T_1 and y = −2T_2 (b = 2, p = 3, both normal by CR-01), x − y = T_1 + 2T_2 has Dim_FS ≤ 3/4 (Corollary 3.2), so Proposition 5.4a only gives dim_FS(x) ≥ 1/4 while dim_FS(x) = 1: the inequality holds with large slack, and the correlated pair does not test it sharply. The informative reading is the *joint* one: Theorem 5.2 shows that the same coincidence forces mutual information ≥ 1/2 between the two normal digit streams. No pair (x, y) with y normal and dim_FS(x) = 1 − Dim_FS(x − y) is produced here.

**Exact bottleneck (H3).** To make any of these inequalities sharp one needs, for a reset combination G = Σ λ_i F_i, (i) a *matching lower bound* on dim_FS(G) and Dim_FS(G) (this note has only 1/3 ≤ dim and 3/5 ≤ Dim against the upper bounds 1/2 and 3/4 for T_1 + 2T_2), and (ii) an explicit normal y with Dim_FS(x − y) equal to 1 − dim_FS(x). **Open:** the exact values of dim_FS and Dim_FS of T_1 + 2T_2, and whether d_b(T_1 + 2T_2, N_2) = 1 − dim_FS(T_1 + 2T_2).

**Unique-minimum gap (Finite certificate, verifier §U).** GF-216's unique-minimum criterion cannot certify joint normality of two blocks for adversarial coefficients: for the consecutive blocks (0,2], (2,5] with coefficients (1, 10), and for 8 tested consecutive block pairs with coprime adversarial coefficients, *no* prime q ≠ 3 (q ≤ 400) has a unique strict minimum of v_q(a_m / m). The exact CR-01 rank test is not blind in the same situation: (T_2, T_3) for p = 7 has min-rank 2 = φ(d), so it is jointly normal. In the adversarial cases the *rank* test, not the valuation test, is the right instrument.

### 5.5 The two GF-218 geometry problems (H4)

**(a) Completeness of (ℝ/D_b, d_b). Open.** No new theorem. The known sufficient criterion is the Splice Theorem (uniform window profile) and the known obstruction to a direct completeness argument is the non-separability and non-total-boundedness of (ℝ/D_b, d_b) (GF-218). The partial-information bounds above do not bear on completeness: they restrict the *joint* behaviour of finitely many reals, not limits of Cauchy sequences.

**(b) Three reals of finite-state dimension 1/2 with pairwise normal differences.**

**Proposition 5.5 (necessary information budget; Paper proof).** Suppose x_1, x_2, x_3 have Dim_FS(x_i) = 1/2 and all pairwise differences are normal. Then the difference pair (x_1 − x_2, x_2 − x_3) is *not* jointly normal; dim_J(x_1 − x_2, x_2 − x_3) ≤ 3/2 and the mutual information rate between the two difference streams is ≥ 1/2.

*Proof.* A = [[1, −1, 0], [0, 1, −1]], r = 2, m = 3, c_A(V) = 1 for every nonempty V (§5.3). By the carry lemma, H(w) ≤ Σ_i H(x_i) + O(1) ≤ (3/2 + ε) L log 2 for all large N, with w = (x_1 − x_2, x_2 − x_3); so dim_J(w) ≤ 3/2 < 2 (Proposition 5.2a with V = [3]). Both coordinates of w are normal, so H(w_1) + H(w_2) − H(w) ≥ (2 − 3/2 − 2ε) L log 2 for all large N: the mutual information rate is ≥ 1/2. ∎

BA-99 shows that i.i.d. digit-set heads with |A_i| = √B cannot supply three pairwise tiling sets in ℤ/B. We record, as a combinatorial fact only, that this barrier does not move when the mechanism is allowed to use *all scales*:

**Proposition 5.6 (multiscale counting barrier; Paper proof for the stated relation, Finite certificate; no normality claim).** Let B = p^v with v even and let 𝒜 be a family of sets A ⊂ ℤ with |A| = √B = p^{v/2} and 0 ∈ A. Define the class set C_p(A) ⊆ ℤ/v by a′ ∈ C_p(A) iff Φ_{p^s}(X) | Σ_{a∈A} X^a for some s ≥ 1 with s ≡ −a′ (mod v); call A, A′ *multiscale-compatible* if C_p(A) ∪ C_p(A′) = ℤ/v. Then |C_p(A)| ≤ v/2 for every A, and there is **no triple** of pairwise multiscale-compatible sets.

*Proof.* Distinct Φ_{p^s} are coprime in ℚ[X] and Φ_{p^s}(1) = p, so Π_{s ∈ S_A} Φ_{p^s} | A(X) with A(1) = p^{v/2} gives |S_A| ≤ v/2 and |C_p(A)| ≤ v/2. Three pairwise compatible sets would cover each of the v classes at least twice (a class covered by ≤ 1 set is missed by the pair of the other two); that needs ≥ 2v incidences but there are ≤ 3v/2. ∎

*Finite certificate (verifier §M).* For (B, |A|, digit range): (4, 2, [0,40]): 40 sets, 364 compatible pairs; (9, 3, [0,40]): 780 sets, 3,680 pairs; (16, 4, [0,40]): 9,880 sets, 36,865 pairs; (25, 5, [0,32]): 35,960 sets, 3,528 pairs; in each case |C_p(A)| ≤ v/2 and no compatible triple exists. For B = 36 (|A| = 6): all 8,568 six-subsets of [0,18] containing 0 have at most one Φ_{2^s} and at most one Φ_{3^s} divisor.

**What Proposition 5.6 does and does not say.** It is a statement about the combinatorial relation defined above. We do not claim that this relation is *necessary* for pairwise normality of differences of non-i.i.d. constructions. It shows that a mechanism whose pairwise compatibility is read off from cyclotomic divisibility at *any* collection of scales has the same ≤ 2 ceiling as BA-99; a triple would have to use non-cyclotomic information (for instance joint structure between digit sets and the carries of the differences). **Open:** three reals of dimension 1/2 with pairwise normal differences.

## 6. Scope, limits and what is not claimed

* **No classical constant is decided.** Nothing here proves or refutes normality of ln 2, π, e, ζ(3) or any `BC-01`…`BC-50` constant; no benchmark status changes. Corollary 3.4 is about a *finite* sub-sum of CR-07 rays (already non-normal by CR-06); Corollary 4.4 is a barrier for one *method*.
* **Finite measurements** (the 599 distinct phase cylinders; the digit support counts; the finite window counts in §N2) are finite measurements, not evidence of any asymptotic property.
* **Numerical smallness vs information smallness.** The defect series of Theorem 2.3 has |δ_l| < 1 and tiny contribution numerically, yet Proposition 2.5 shows that such defects can carry full information; the packet bound Dim_FS ≤ d̄(S) depends on the *label count* (Q_0), not on the size of δ_l.
* **Individual vs collective determinism.** A single ray T_m is normal while a combination can be determined by a bounded-label rule (Theorem 3.1); Theorem 5.2 quantifies the gap: each of T_1, T_2 is individually "random" (normal), yet the pair has ≥ 1/2 mutual information.
* **Lean.** None of the new results is formalized. Theorem 3.1 and Theorem 5.1 would be natural next Lean targets (the p-adic congruence and the Weyl reduction are the only non-routine steps).
* **Registry.** The new results have not been registered (no file other than this note and the verifier was modified, per the task); candidate entries: Theorem 3.1 + Corollaries 3.2–3.4 (topic `resonance`/`discrepancy`), Theorem 5.1–5.2 (`resonance`), Propositions 5.3–5.6 (`discrepancy`).
* **Review status.** Cross-model review is not independent human peer review; the proofs in §2–§5 have been checked only by their author and the exact verifier.

## 7. Reproduction

```
python -B scripts/phase40_packets_information_sonnet.py
```

Sections of the verifier, with the claims they certify: **0** AST audit; **N** Theorem 3.1 cases (Q_0 Π_k ∈ ℤ for k ≤ 6, prefix identities, support densities, bit-length slack, CR-02 exceptional set {2/3, 2} on the rational grid, T_20 + T_28 + T_35, two-term table); **N2** window equidistribution of 3^{−k}, support and density limits for T_1 + 2T_2; **A** defect recursion and labels (233 labels ≤ 1,932 = Σ qP for l ≤ 24); **B** sparse b-adic defects and free-digit blocks; **X** universality; **D** Theorems 4.1–4.3 and the 599-cylinder finite measurement; **H** CR-01 rank tests (§5.1 table); **P** Hall polymatroid and greedy; **U** unique-minimum gap; **M** multiscale census. All arithmetic is exact (`int`, `Fraction`); the AST audit rejects float and complex literals, `float()`, `eval()`, true division, negative exponents, and imports other than `ast`, `itertools`, `sys`, `fractions`.

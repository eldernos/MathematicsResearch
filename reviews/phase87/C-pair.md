# Phase 87 C2–C3 · Independent review of the paired reciprocal construction

**Verdict: ACCEPT.** Under the stated late-pool premise, the algorithm produces two computable orders that keep a prescribed natural prefix, stay within a prescribed tolerance of the natural decimal sum, and change only first pairs inside aligned million-wide pools. Both values are transcendental, their difference is a positive Liouville number, and the union of changed slots can obey any prescribed computable nondecreasing unbounded budget. The published reciprocal paper supplies almost-sure transcendence for the six-digit random model. It does not supply this deterministic construction. Cross-model review is not independent human peer review. Finite computations establish only the finite facts they print.

| Item | Value |
| --- | --- |
| Reviewed commit | `d7e902ed937824f14c1d97e4b713819df2557387` (tree `17e19e9a0941b70f3efae2981f136162b9b1d053`) |
| Reviewed parent | `fb8d7fbefbe091c517bdfbc01f02783171a3085d` |
| Opening commit verified | `90e2b497e79f985eae9718085112eb0fa12d9626` (tree `73474434db33eda8664c182ddb5f3aca87d7ee5a`) |
| Review base | `0388501808fe20e580b2a7bb9b78ce9fa4882be5` |
| Reviewed files | [Construction.md](../../notes/phase87/Reciprocal/Construction.md) · [construct.py](../../notes/phase87/Reciprocal/construct.py) · [expected.txt](../../notes/phase87/Reciprocal/expected.txt) |
| Blobs | Construction `2d18a66d1b480249af2b652c61f6b917b23f9a2f` · construct.py `d0d2d6e94c613f12587277622c1cf51b29567835` · expected.txt `466cc5a15a52a591c40499bd3240050764806391` |
| Instructions | [AGENTS.md](../../AGENTS.md) · [dispatch C2–C3](../../docs/phase87-dispatch.md#c2--construct-a-deterministic-transcendental-number) |
| Published paper | [Reciprocal-prime expansions](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations), PDF SHA-256 `ebf1dc118afb3f38bec5dbce35d75fc29e48e26ad41045c9d66e9e376f760252` |
| Write scope | This file only |

The construction commit is a sibling of the Phase 87 opening commit: both have parent `fb8d7fbe`. The files were read with `git show` from `d7e902ed`. They are absent from the review worktree.

## 0. Challenge table

| Obligation | Verdict | Evidence |
| --- | --- | --- |
| C2 · total algorithm, prefix, tolerance, six free digits | Pass, conditional on late nonsingleton pools | Paper reconstruction; first D uses `W(s)<ε` |
| C2 · isolating enumeration and certified exclusion | Pass | Derivative test, strict enclosure test, reserved tails |
| C2 · later choices preserve exclusions | Pass | Absolute tail `W(s)` after a frozen cut |
| C2 · actual change budgets and forced swaps | Pass | Union count, monotone `L` and `B`, stage F |
| C3 · both-coordinate avoidance | Pass | Separate X and Y tests; common later swaps |
| C3 · residual, irrationality, unbounded denominators | Pass | Tail difference at the cut before the next D; no assumed growth of `Q_i` |
| C3 · positive Liouville difference | Pass | `|Δ-R_i|<Q_i^{-i}` for late i |
| Absolute tail enclosures | Pass | `(10/9)10^{-s}<W(s)=2·10^{-s}` |
| Exact finite controls | Pass | Hail replay and independent arithmetic |
| Published paper scope | Pass as a limitation | Theorem 2 is almost-sure, not a computable order |
| Bounded-gap premise | Pass as an external input | Polymath Theorem 1.4(ii) and the paper’s three-to-two argument |
| Natural-order irrationality, normality, one free digit | Not claimed | Note limits |

## 1. Objects, pools and the external premise

Write `p_j` for the increasing primes, `k_j` for decimal length and `S_j=k_1+⋯+k_j`. A pool is a maximal consecutive block of primes with the same pair `(k_j, ⌊p_j/10^6⌋)`. For length at most six this is the whole length class. For longer primes the first `k-6` digits are frozen. An order permutes each pool and keeps one copy of each prime. The continuing sum is

```math
U(z)=\sum_{j\ge1}10^{-S_{j-1}}10^{k_j-1}/z_j.
```

The published paper uses the same pools for the schedule `s_k=max(0,k-6)`. Its Theorem 2 says that the random within-pool law is atomless exactly when infinitely many pools have size at least two, and that `10^d>398130` therefore gives almost-sure transcendence on a set of box dimension zero. In decimal, `d=6` is allowed. The paper leaves irrationality of the increasing-order sum open, and it does not construct a computable transcendental neighbour.

The construction takes from C1 only the consequence needed for termination: after every starting point there is a later pool of size at least two. That premise is the right one for a deterministic search. An almost-sure theorem would not by itself name a computable order.

The bounded-gap input is [D. H. J. Polymath, Theorem 1.4(ii)](https://arxiv.org/pdf/1407.4897): unconditionally, `H_2≤398130`, so `liminf(p_{n+2}-p_n)≤398130`. The published paper’s Section 7 argument is the correct conversion. A triple of diameter at most 398130 meets at most two consecutive intervals `[u·10^6,(u+1)·10^6)`. Two of the three primes therefore share an interval. For primes larger than `10^6`, every length boundary is a multiple of `10^6`, so those two primes have equal length and occupy one pool. Pairs alone could straddle a boundary. This review checked that published conversion and the Polymath clause. It does not replace a dedicated C1 source audit, and it uses no effective onset.

## 2. Absolute tails and swap gains

After `s=S_J` digits, every normalized reciprocal is at most one, and each later slot decreases the remaining weight by a factor at most `1/10`. The tail therefore lies in `(0,(10/9)10^{-s})`, hence in the closed interval of length `W(s)=2·10^{-s}` used by the note. The published paper records the coarser bound `2·10^{-s}`. Both bounds depend only on the digit cut. Within-pool permutation preserves every length, so the same `W(s)` applies to every continuation.

If `p<q` are the first two primes of a pool of length `k` starting after `s` digits, reversing them lowers the sum by

```math
d=(10^k-1)(q-p)/(10^{s+1}pq)>0.
```

Later weights stay put. Common swaps therefore cancel in `X-Y`, even when the two heads already differ. The first certificate gain is `3/20`.

## 3. Algebraic targets and one exclusion

The enumerator keeps a rational bracket only when the endpoint values have opposite signs and `|f'(a)|` dominates a uniform second-derivative bound. Then `f'` cannot vanish on the bracket, so there is exactly one real root. Every real algebraic number is a simple root of its minimal polynomial, and a sufficiently small rational bracket passes the test. Endpoint roots are rejected. A zero midpoint freezes a singleton. The first twenty enumerated triples passed the isolation test on Hail. The prepended quadratic `10^7 t^2-2868329` is isolated on `[1/2,3/5]`.

At a fresh eligible pool the algorithm compares the natural orientation with the reverse of the first pair, applies that same choice to both orders, and freezes further natural pools until `4W(s')<d`. The two closed enclosures then have left endpoints `d` apart and length `W(s')`, so their separation exceeds `3d/4`. Bisection of the current algebraic bracket eventually produces an interval shorter than that gap, hence an interval that cannot meet both boxes. Contact at an endpoint is inconclusive. The code also tests coarser prefixes, starting at slot one, and prefers the natural orientation when both candidates survive. A coarse success still excludes the target, because every continuation of that prefix remains inside the coarse enclosure.

The first X stage swaps 11 and 13 after 13 bisections. Independent endpoint signs put the first target strictly between the two complete boxes at digit 46. After the first Y stage, both completed enclosures miss that root: the quadratic has one strict sign on each enclosure. The first Y stage keeps 101 and 103.

## 4. Both coordinates, budgets and forced change

Each target is treated in four fresh pools: D, X, Y, F. Stage X diagonalizes the first coordinate. Stage Y diagonalizes the second, using the already updated past of `y`. Both stages apply a common orientation, so they do not change `X-Y`. A later common change occurs after the reserved cut of every earlier exclusion, and the absolute tail bound keeps the earlier value inside its frozen enclosure. The first F stage reverses 1009 and 1013 in both orders, decreases both completed heads relative to the natural orientation of that pool, and leaves the head difference equal to `3/20`.

A swap changes two slots. Before a swap with current union count `c`, the search requires first slot `n>max(m,L(c+2))` and `B(n)≥c+2`. Monotonicity of `L` gives `n>L(c+1)` and `n+1>L(c+2)`. Monotonicity of `B` carries the budget through the second changed slot and every later cut. Counting a D swap in the union is necessary: only `y` moves, but both slots enter the union list. Stage F forces infinitely many genuine swaps in both orders, including on a branch whose natural orientation already avoids every algebraic target. The sparse run with prefix 5, tolerance `10^{-4}`, `L(r)=2r` and `B(n)=⌊n/10⌋` changes the union slots 26, 27, 9593 and 9594 through slot 78498. Each of the four constraints separately delays the first D until slot 26.

The first D wait until `W(s)<ε`. Before that cut both orders agree with natural order, so `U_*-Y<W(s)<ε`. Positivity of every swap loss and the forced F stages give `Y<X<U_*`.

## 5. Difference residual and denominators

Between D stages the two orders receive identical slotwise contributions. After D stage `i`, the reduced head difference is `R_i=P_i/Q_i`. At the cut immediately before D stage `i+1`, that head difference is still `R_i`, and every later difference contribution has the same positive sign. The two remaining tails differ by less than `W(S_{n-1})`, and the next D is admitted only when that width is strictly below `min(2^{-i},Q_i^{-i})`. Bounding only the next swap would miss later D gains. The written residual is the whole tail difference.

The rationals `R_i` are strictly increasing and lie in a bounded interval. For each denominator bound only finitely many such rationals exist, so `Q_i→∞` with no monotonicity assumption. A unit denominator is harmless: the guard still contains `2^{-i}`, and eventually `Q_i≥2`. The certificate records `Q_1=20`, then denominators of 15706 and 4744436 bits. Those finite denominators illustrate the reductions. They do not prove the limit.

If `Δ=A/C`, then `Δ≠R_i` and `|Δ-R_i|≥1/(C Q_i)`, while the guard gives `|Δ-R_i|<Q_i^{-i}`. For large `i` this is impossible, so `Δ` is irrational. For every fixed exponent `h`, late stages with `i>h` give `|Δ-R_i|<Q_i^{-h}`. Thus `Δ` is Liouville. A transcendental difference would not make either coordinate transcendental. The separate X and Y exclusions do that work.

## 6. Computability and effectivity

Prime pools are produced by finite sieves of aligned intervals. Isolation, bisection, gains and tails use rational arithmetic. The late-pool premise makes every search terminate. Frozen pool ends tend to infinity, so any queried slot is decided after finitely many stages. A Cauchy name is obtained from a head with `W(S_J)<2^{-t}`. Digit extraction in a radix `g` continues until both enclosure endpoints give the same floor after scaling by `g^r`. That search terminates because a transcendental value is not a grid point. No practical runtime bound is claimed.

The functions `L` and `B` are used as programs satisfying the stated promises. The algorithm does not test those promises.

## 7. Hail replay and independent controls

On Hail, in the isolated directory `/tmp/p87_Cpair.srAOT5`, Python 3.14.4 ran

```sh
python3 -I -B construct.py > normal
python3 -I -B -O construct.py > optimized
cmp expected.txt normal
cmp expected.txt optimized
```

Both processes exited 0. The three files were byte-identical: 994 LF bytes, SHA-256 `dcb965f7cbe0131ebc693d4bae1a1c86848566b90c768c01f80e9617384085a4`. The source hashes were Construction.md `7dcc60f514f9770b6c4d93dcbda12172c45673332ed5fe20a96fbc9493d9ecd7`, construct.py `720822483f2c70f3d582ac88849b08cfb8c8c0878c05a876efaf418217d7682e`. The checker uses `require` rather than `assert`, so `-O` does not drop the tests.

An independent Eratosthenes sieve below 4,000,000 produced 283146 primes, last prime 3999971. Those primes rebuilt the first nine pools, with sizes 4, 21, 143, 1061, 8363, 68906, 70435, 67883 and 66330. Direct two-term arithmetic recovered `R_1=3/20` and the three printed denominator hashes:

| Stage | Bits | SHA-256 of the reduced denominator |
| --- | --- | --- |
| Q1 | 5 | `83891d7fe85c33e52c8b4e5814c92fb6a3b9467299200538a6babaa8b452d879` |
| Q2 | 15706 | `400e95f052e03d4b4a953f6264dde02c3e3265f4d7dd6152dbbfa78d56703727` |
| Q3 | 4744436 | `ba3b63f54af6bb2b6502ff9a750f07e584f2ea71775fb7fc99c61cc72072005b` |

The same independent script checked the tail comparison, the gain identity, endpoint rejection, the short-pool buffer, denominator cancellation, the `Q=1` guard, both D width tests, the first-target boxes, both-coordinate avoidance of that target, cancellation of common swaps, the sparse union list, and the four binding constraints. It passed under `python3 -B` and `python3 -B -O`. These runs certify only the printed finite controls.

The documented import `from construct import slots` fails under `python3 -I`, because isolated mode does not put the script directory on `sys.path`. The required certificate invocation does not use that import.

## 8. Corrections

No mathematical repair is required for the stated C2–C3 claims.

Optional documentation: replace the isolated-mode import example by an invocation that does not rely on `sys.path`, or state that the example is for ordinary interpreter mode.

## 9. Limitations

The late-pool premise remains an external input. This review checked the published paper’s Theorem 2 statement, the hosted PDF hash, and Polymath Theorem 1.4(ii). It did not re-prove the sieve theorem, and it did not audit C1 as a separate package. The construction does not decide irrationality of the natural-order sum, does not prove normality of either constructed value, and does not treat one free decimal digit. Finite pool lists and denominator hashes are not asymptotic evidence. Cross-model review is not independent human peer review.

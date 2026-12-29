# Independent Adversarial Mathematical and Code Review: Phase 96 Package F (`notes/phase96/Coupled/`)

- **Audited commit:** `8bd27fbb693483776266c28aab17f8e7875c0530` (`Prove coupled record laws via lift translations and exhibit entropy loss under feedback`)
- **Audited files:** `notes/phase96/Coupled/README.md` (732 lines, 38,211 bytes), `notes/phase96/Coupled/verify.py` (410 lines, 15,277 bytes), `notes/phase96/Coupled/expected.txt` (4,271 bytes, SHA-256 `2e4daeb8b8c7b04a8ba435ec329135c632cbbf6b4192ce2b0b6a452db6551b30`), `notes/phase96/Coupled/.gitattributes`
- **Cross-checked prerequisites:** `docs/phase96-dispatch.md` (§F), `notes/phase95/Coupled/README.md` (`GF-691`), `notes/phase94/Coupled/README.md` (`GF-681`), `notes/phase93/Coupled/README.md` (`GF-668`), `notes/phase92/Partners/README.md` (`GF-659`) and `notes/phase92/Partners/Controls.md`, `notes/phase95/Hidden/README.md` (`GF-687`)
- **Reviewer scope:** Independent cross-family adversarial review of a Codex build. Every pair criterion, triple claim, translation identity, floor-loss construction and finite check was reconstructed from first principles and attacked for falsification before acceptance.
- **Verdict:** **`ACCEPT WITH MINOR NOTES`**
- **Finding counts:** **0 Blocker / 0 Major / 1 Minor**

> **Standing Disclaimers.** Finite computations and replay scripts certify only the finite inputs actually evaluated; they never establish infinite cut limits, stationary laws, asymptotic concentration, or benchmark status changes. Cross-model review is not independent human peer review. Evidence classes remain **Paper proof** for the limit theorems and obstructions and **Finite certificate** for `verify.py` / `expected.txt`. No Lean 4 formalization is claimed. Nothing in Package F makes any claim about the Collatz conjecture or individual positive-integer orbits.

---

## 1. Component Verdicts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **Pairs** | Unrestricted return classification, shared-power floor and frequency tests, both parity directions of `(3,1),(-81,1)` at floor `1/4`, signs/cosets/negative multipliers, resonant open boundary | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Triples** | Moving-flip translation lemma, pivot change, finite-family theorem, product-Haar slopes for `(3,5,7)` and `(3,5,15)` in all four sampling directions, competing mixed-character subgroup | **ACCEPT** | 0 | 0 | 0 |
| **FloorLoss** | Causal feedback process, genuine cut limits, past-only floor `1/4`, fair one-letter parity marginals, joint slope entropy `r+O(1)` | **ACCEPT** | 0 | 0 | 0 |
| **Verifier** | Static integer/Fraction checker, isolated dual-mode replay, hash match, deliberate corruptions | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Phase 96 Package F (`notes/phase96/Coupled/`) | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **1** |

No benchmark status, roster identity, or named-constant normality claim is altered. The four package files are pure LF (0 CR bytes). Finite residue tables, stationary cut limits, concentration, and pointwise orbits remain separated in the note.

---

## 2. Hostile Mathematical Audit

### 2.1 Model, sampling directions, and evidence boundary (`README.md:8-102`)

The continuing recurrence is the Phase 95 inverse transducer: a sampled letter determines the common digit by the current carry XOR, then every partner updates by the same digit. Prefix maps remain 2-adic isometries, including for negative odd multipliers. The relative coordinates `(T,R)` and the warning that a fixed-precision carry chain is not closed were checked against `GF-691`. Random-cut limits are taken only after padding and a uniform cut; stationarity is the usual telescoping bound. Fixed incoming slope cosets are separated before mixing. The note never upgrades a finite residue digest to a limit theorem (`README.md:731-732`).

The opening biased-driver example states the sampling rule, the retained carries, and the limiting product law without claiming a pointwise integer orbit.

### 2.2 Pair classification and the shared-power extension (`README.md:104-177`)

**Unrestricted returns.** Independent enumeration reproduced the transcript lists through precision 16. For `(3,5)` and `(-3,-5)` the minima grow, reaching 164 at `r=16`. Shared absolute powers freeze the return: `(3,-81)` stays at 8 once `3^8=(-81)^2=6561`, `(3,9)` stays at 2, and `(3,-3)` stays at 2. The sketched determinant argument is the `GF-691` calculation and remains valid for signed multipliers because a primitive ray with `z=a^{x_0}/d^{y_0}=±1` forces equal absolute powers. Exponential growth of `L_r` on a subsequence is therefore equivalent to the absence of equal positive powers of `|a|` and `|d|`.

**Floor test for shared powers.** Write `|a|=g^u`, `|d|=g^v`. The inequalities `uδ>v(1-δ)` or `vδ>u(1-δ)` force nonzero drift because both limiting frequencies lie in `[δ,1-δ]`. For `(3,-81)`, `u=1`, `v=4`, `δ=1/4`: the first inequality fails and the second holds (`1>3/4`). The swapped driver `(-81,3)` has `u=4`, `v=1` and again passes. Thus the claimed both-direction application at floor `1/4` is correct, even though the unrestricted return is bounded.

**Frequency form.** For i.i.d. driver bias `1/4`, the partner frequency remains in `[1/4,3/4]`. For `(3,9)` driven by the first parity, `p_a=1/4` and `2 p_d≥1/2`, so the drifts cannot cancel. The reverse driver is not claimed: `2·(1/4)=1/2` can meet a partner frequency `1/2`. That matches the note’s one-sided wording.

**Entropy supply under test 2.** After restarting `Z` at a visit, a return of the relative slope forces the exponent combination to be divisible by the order `Q_r` of `g^2`. In a window of length about `Q_r/max(u,v)` one has `|ΔZ|<Q_r`, so a return forces `Z=0`. On the positive-mass event that the nonzero drift keeps `Z` away from 0 after `K` steps, marked returns are spaced by that window except for at most `K` early visits. Stationarity then gives mass `O(K/Q_r)` per residue on the marked set, and `H_A(R)≥Pr(G|A) H(R|A,G)` yields (1). Restriction does not need a new floor. See Minor 1 for the write-up gap.

**Signs, cosets, negatives.** Digit sampling still uses `GF-681`: distinct multipliers may share cosets; equal multipliers need disjoint normalized cosets. The coincidence criterion is the Controls classification. Negative multipliers keep odd units, and the order formula depends on `a^2-1`. Independent order checks for `3,5,7,9,15,-3,-5,-81,81` matched `2^{r-h+1}` for `r≥h`.

**Open resonant boundary.** For `3` and `-3`, equal frequencies give zero drift and the nonfair parity case is left Open. For unequal shared powers the first unresolved implication is (1) on a positive-mass resonant component. Short arithmetic returns alone are not treated as collapse. That is the correct remaining gap.

### 2.3 Translation lemma, finite families, and the two triples (`README.md:179-425`, `530-563`)

The moving-flip lemma upgrades the `GF-691` one-bit test to a vector of lift bits. A flip at position `i` changes the pivot argument by valuation `i`, so the prefix through time `t-1` depends only on `V mod 2^n`. Formula (4) rescales the changed future argument by the prefix counts. Independent regrouping on the actual coupled dynamics confirmed that the residual in (4) is constant on each disclosed field `G_n`, for digit and parity drivers, for `(3,5)` and `(3,-81)`. Omitting the count rescaling fails on a positive fraction of the same groups, matching the note’s control. The information estimate, Pinsker transfer, change of measure, and ergodic averaging are the natural vector form of `GF-691`. Positive entropy rate of the lift vector, rather than a predetermined bit, is enough to force some primitive translation direction. Nested compact direction sets then give one 2-adic direction, and a unit coordinate permits a pivot change with density one.

The finite-family induction is sound. Size one is the translation lemma with a single active row. Later pivots inherit (1) from pair returns or, for two fair nonsampled parities with unequal shared powers, from drift `(v-u)/2`. Distinct absolute multipliers are required among nonsampled parities so that `3` and `-3` cannot sit together at frequency `1/2`. Digit sampling reuses `GF-681` only to supply slope-ratio uncertainty on pair projections; the two-partner subsystem is closed, so that citation is legitimate. The terminal fair row may depend on the component; the omission argument closes the product law.

**`(3,5,7)` and `(3,5,15)`.** Every pair in either triple has no equal absolute powers, so test 1 applies in every parity direction. Digit sampling sees three distinct multipliers. At `r≥5` the orders are `2^{r-2},2^{r-2},2^{r-3}` for 7 and `2^{r-2},2^{r-2},2^{r-4}` for 15, hence entropies `3r-7` and `3r-8` on the product cycles.

The relation `3·5=15` does not create a slope-product invariant. From the origin, six digit steps already produce 42 distinct exponent triples, including non-diagonal triples and triples with `J_3+J_5≠J_15`. A one-letter advance of a single exponent changes the mixed character `X_1+X_2-X_3`. Independent enumeration of the kernel at `r=5` for `(3,5,15)` recovered full pair projections, kernel size `64` of `128`, and deficit `log_2 Q`. The same pair-projection phenomenon as `GF-687` is used only as a warning: correct pair marginals do not give the triple law. The kernel is a rejected candidate. The dynamical exclusion is the finite-family theorem, not a transferred digit-power statement. Different parity-triggered step counts therefore do not hide a modular lock between `3^{k_1} 5^{k_2}` and `15^{k_3}`.

Carry correction after the product law is a consistency check. With the `±1` versus `e-1/2` normalization, independent biased-digit squares at `p=1/4` stayed below `(5/8)^{(t-2)_+}/16`, and the relative parity norms reproduced `(5/8)^t/16`.

### 2.4 Floor loss on genuine cut limits (`README.md:603-671`)

The feedback rule is causal: agreement of intercept parities takes a fresh fair digit; disagreement moves `Z=J_E-J_F` toward zero with probability `3/4`. Every letter then has both conditional chances at least `1/4` given the past and state. Independent traversal to length 12 reproduced the transcript disagreement mass `5973635/12582912`, the edge balances, the geometric visit inequalities, the three-step charging bound, and the residue identity `X_E-X_F ≡ Z (mod 32)`. The mod-8 escape table has no failures on all 1,024 starts. Tightness of `Z`, continuity of the feedback rule on cylinders, and telescoping therefore produce actual invariant cut limits, not a non-stationary surrogate.

In those limits the one-letter parity means are `1/2` by symmetry and the disagreement balance. Joint slope entropy is at most `r-2+H(Z)` because the exponent difference is `Z`, while one cycle already has entropy `r-O(1)`. The loss is linear. The two-sided floor of §1 cannot hold, and the parity words cannot be independent fair streams, because a stationary tight `Z` keeps the count difference tight. Finite cuts at length 12 already show one-letter frequencies near `1/2` and slope-pair entropy well below the product value; those finite numbers are diagnostics only.

The separate inverse-floor example is the `GF-691` calculation: under i.i.d. parity bias `1/4`, the chance of first digit one given a zero suffix is `1/(1+3^{ceil(N/2)})`, equal to `1/6562` at `N=16`. A past-only bound or a fair cut marginal does not restore the two-sided floor.

### 2.5 Collatz and scope (`README.md:527-528`, `603-608`)

The only Collatz sentence is a disclaimer. Concentration is a random-input statement. No individual integer trajectory, normality of a classical constant, or conjecture claim is made.

---

## 3. Independent Verifier Audit

Static AST inspection found stdlib imports only (`collections`, `fractions`, `hashlib`, `itertools`, `sys`), no `assert`, no float or complex literals, and no true division. Arithmetic uses integers and `Fraction`. Isolated scratch replay of a sole copy of `verify.py` under `python -I -B verify.py` and `python -I -B -O verify.py` exited 0 with empty stderr. Both transcripts equalled `expected.txt` byte for byte: 4,271 bytes, 0 CR, SHA-256 `2e4daeb8b8c7b04a8ba435ec329135c632cbbf6b4192ce2b0b6a452db6551b30`.

The script’s own six corruptions rejected with the stated reasons. Additional mutations of a scratch copy — disabling the mass corruption, breaking the order formula, and shifting the mixed-character kernel — each raised and exited nonzero. Those mutations are checker tests, not extra mathematical evidence.

The finite tables compare direct itineraries with the updating recurrence, check Haar carry transport and slope-cycle permutations, record unrestricted returns, compare product cycles with a common-exponent measure, and inspect triple kernels and lift ranks through precision 7. They certify those finite identities only.

---

## 4. Findings

### Minor 1. Test 2 entropy paragraph does not restart the exponent counter at the visit

- **Locator:** `notes/phase96/Coupled/README.md:160-171`
- **Issue:** The paragraph sets `Z_n=v J_d(n)-u J_a(n)` and marks visits by the event that `Z_n≠0` for all `n≥K`. If `J` is read from a fixed origin, a later return of the relative residue need not force `Z=0`, and the claimed spacing fails. The argument works after restarting the counts at the marked visit: a return then forces `ΔZ ≡ 0 (mod Q_r)`, the short window forces `ΔZ=0`, and the drifted event forbids `Z=0` after `K` steps. The phrase “at the visit time” suggests that restart, but the displayed definition of `Z_n` does not say it.
- **Resolution test:** Insert one sentence that `J_d` and `J_a` are counted from the marked visit, and that a return of the relative residue forces the restarted combination to vanish modulo `Q_r`. Recheck that the window length still yields `|ΔZ|<Q_r` and that (1) follows from the positive mass of the restarted event.

No Blocker or Major defect was found. The pair theorem, both-direction `(3,-81)` application, triple product laws including `(3,5,15)`, and feedback entropy loss survive the attempted falsifications above.

---

## 5. Standing limits

Finite replay, independent small-precision arithmetic, and this review do not replace a human refereeing of the paper proofs. No Lean kernel check is supplied. Cross-model review is not independent human peer review. Package F does not change any classical-constant benchmark and does not address the Collatz conjecture.

# Independent adversarial review: Phase 97 Package G (`notes/phase97/Coupled/`)

- **Audited base commit:** `4f095d61c62bd2fcb9045bbc36dfdea4517a0bdc`
- **Package:** `notes/phase97/Coupled/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `AGENTS.md`, `docs/phase97-dispatch.md` (§G), `notes/phase93/Coupled/README.md` (`GF-668`), `notes/phase94/Coupled/README.md` (`GF-681`), `notes/phase95/Coupled/README.md` (`GF-691`), `notes/phase96/Coupled/README.md` (`GF-701`), and `notes/phase92/Partners/README.md` (`GF-659`, Lemma 2.6)
- **Review type:** Fresh independent cross-family adversarial proof and code review (authoring family: Codex GPT-6.3 Astra; reviewing family: Grok 4.7)
- **Verdict:** **ACCEPT**
- **Finding counts:** **Blocker: 0 · Major: 0 · Minor: 0**

> **Standing disclaimers.** The resonant selected-carry theorem, the subgroup and directional-return criterion, and the correction/scope memo in `notes/phase97/Coupled/README.md` are **Paper proof**, using the cited earlier Coupled notes as inputs. No Lean 4 formalization is claimed and no benchmark status changes. The **Finite certificate** (`verify.py`, `expected.txt`) and the independent finite recomputations below certify **only their stated finite inputs**. They do not prove a cut-limit law, an entropy rate, or any statement about an individual integer orbit. This is an automated cross-model review; **cross-model review is not independent human peer review**. Finite checks are finite measurements only.

---

## 1. Component verdicts and finding ledger

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **Theorem map** (§1) | Driving-row hypotheses from `GF-668`, `GF-681`, `GF-691`, `GF-701`; separation of random-cut limit, future-stream product, concentration, and individual realizations | **ACCEPT** | 0 | 0 | 0 |
| **Resonant pair** (§2) | Parity 9 driving parity 3 at bias 1/4; zero-drift averaging law; length-two return; multi-step inverse carry; selected fixed intercept; relative entropy `r-2` and joint entropy `2r-5` on every positive invariant restriction; `t=0` left Open | **ACCEPT** | 0 | 0 | 0 |
| **Subgroup criterion** (§§3–4) | Projection-kernel accounting; directional-return test; signed pair `(5,3,-3)`; triples `(3,5,7)` and `(3,5,15)`; competing subgroup deficit; past-only floor `1/4` collapse to `r+O(1)`; no pairwise-to-joint inference | **ACCEPT** | 0 | 0 | 0 |
| **Sequel memo** (§5) | Scope of the four cited theorems; sufficient versus necessary tests; selected initialization; signed later pivots; zero individual Collatz-orbit claims | **ACCEPT** | 0 | 0 | 0 |
| **Verifier** (§6, `verify.py`, `expected.txt`) | Isolated `-I -B` and `-I -B -O` replay; AST audit; fail-closed corruptions; independent finite reconstruction | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Phase 97 Package G (`notes/phase97/Coupled/`) | **ACCEPT** | **0** | **0** | **0** |

### Blocker (0) · Major (0) · Minor (0)

None. The theorem map, resonant selection argument, signed multi-partner criterion, sequel memo, and finite certificate survived independent reconstruction and deliberate falsification attempts. The exact zero-intercept start `t=0` is stated as **Open** and is not used as a selected start.

---

## 2. Pin, files, and evidence labels

`git rev-parse HEAD` returned `4f095d61c62bd2fcb9045bbc36dfdea4517a0bdc` before the audit. The four package files are LF-only. The note labels the limit theorems **Paper proof** and the replay **Finite certificate**, and it states that there is no Lean claim.

The four conclusions in §1 remain distinct:

1. A random-cut weak limit is a distributional statement.
2. Product describes whole futures in that limit, with no independence claim at a fixed deterministic start time.
3. Exponential word concentration needs a class closed under block-past conditioning and product in every cut limit of that class, via `GF-659` Lemma 2.6.
4. Summable prefix bounds give almost-sure word laws for one random experiment. No deterministic endpoint rate and no specified integer orbit follows.

---

## 3. Theorem map by driving row (§1)

The table matches the cited notes on the points that later arguments use.

- **`GF-668`.** Fresh fair digits, or either fresh fair parity by prefix bijection. Distinct signed multipliers, or equal multipliers with separation. The length-`k` unequal-count escape, the `2r-26` block lower bound for `(3,5)` at `r\ge4`, and the insufficiency of marginal balance are recorded as sufficient inputs, not as a resonant-pair theorem.
- **`GF-681`.** Digits with a floor, including independent varying biases. Same pair condition. Carry-prediction centering and fair comparison give `2r-o(r)` and then product, with no exponential relative-return hypothesis.
- **`GF-691`.** Either parity with a floor. Product when `\limsup_r(\log_2 L_r)/r>0`. For fresh bias `1/4` on `(3,5)` the corrected count is `2J_E-J_F`; the unweighted difference has mean `-n/4`.
- **`GF-701`.** Finite families. Digit floor uses the `GF-681` pair test. Parity floor uses the exponential or drift test against each other parity, and distinct **absolute** multipliers among nonsampled parities. Digit versus parity uses one cycle order.

The shared-power tests are recorded as sufficient. For `|a|=g^u` and `|d|=g^v`, the note keeps the frequency test `u p_E \ne v p_F` separate from the unrestricted return length `L_r`. The carry-prediction paragraph warns that the joint relative Haar law is available only after product, and that using it to seed entropy in a resonant case would be circular. Section 2 follows that warning: it does not assume a stationary slope law at the start.

`L_r` is the least `\max(x,y)` for nonnegative counts, not both zero, with `a^x \equiv d^y \pmod{2^r}`. Shared absolute powers give a short exact return after signs are cleared. The later resonant example is exactly such a case.

---

## 4. Resonant shared-power pair (§2)

### 4.1 Model, inverse carry, and the averaging law

The theorem takes `(a,d)=(9,3)`, constants `1`, start `(C_E,M_E,C_F,M_F)=(0,1,t,1)`, and independent driver bits of bias `1/4`. Conditional on a driver word, the first intercept `0` and slope `1` fix the digit word. The partner itinerary is that of `t+q_E(E^N)` modulo `2^N`. As `t` runs through the residues, `F^N` runs once through all words. This uses the full inverse recurrence, including carries across several steps.

Independent reconstruction of the displayed length-two path at `t=0` gives digits `1,1`, partner letters `1,1`, physical states `(5,9,2,3)` then `(7,9,8,9)`, and relative states `(T,R)=(1/3,1/3)` then `(1,1)`. The same physical/relative comparison, inverse checks, and resonant exponent identity held on all `65536` length-eight paths with six retained bits.

Under Haar `t` independent of the driver, `F^N` is uniform and independent of `E^N`. The increments of `Z=J_F-2J_E` then have masses `3,3,1,1` out of `8` at `1,0,-1,-2`. The mean is `0`, and a two-step return has probability `15/64`. The relation `9=3^2` gives `L_r=2` for every `r\ge4`. Both `GF-691`/`GF-701` tests fail on this pair at bias `1/4`: the unrestricted return is short, and the shared-power frequencies satisfy `2\cdot(1/4)=1\cdot(1/2)`. The floor comparisons `2\delta>1-\delta` and `\delta>2(1-\delta)` both fail at `\delta=1/4`.

These averaging-law increments are not transferred to a fixed intercept. After `t` is frozen, `F` is a deterministic function of `t` and the driver.

### 4.2 Selection of one fixed intercept

For fixed `k,h` and `N\ge4k`, the bad-frequency probability `P_{k,h,N}(t)` is integrated against Haar `t`. Conditional on `E^N`, the digit word is fixed. Residue classes modulo `k` make the width-`k` windows disjoint, so the `F`-indicators are independent. Each class has at least `N/(2k)` terms. One-sided Hoeffding at deviation `1/h` contributes `e^{-N/(k h^2)}`; two sides, `k` classes, and `8^k` triple words give the stated integral bound `2k\,8^k e^{-N/(k h^2)}`.

With `L=2kh^2` and `j=\lfloor N/L\rfloor`, one has `N/(k h^2)\ge2j`, hence `2^j e^{-N/(k h^2)}\le2^{-j}` because `e^2>4`. Each `j` occurs at most `L` times, so `\int A_{k,h}\le4k\,8^k L`. The normalized series `A(t)` therefore has integral at most `1`. Finite `A(t)` forces exponential driver tails for every frequency test, with onset depending on `t`.

The pair `(E,B)` does not depend on `t`. The one-partner parity case of `GF-701` supplies its concentration. Combining the two frequency bounds and marginalizing words gives the three-row concentration. Expectations give product row laws in every cut limit, and `p_E=1/4`, `p_F=1/2` almost surely from each selected start. Zero drift of `Z` is then a consequence of those frequencies, not of the averaging-law increment table.

The effective cylinder choice is consistent. Cylinder means of `A` are finite because the global integral is finite. Geometric tails in `k,h,j` make a truncated mean a finite rational sum. Choosing the child of smaller estimated mean, with approximation `2^{-l-3}`, keeps the child mean at most the parent mean plus `2^{-l-2}`. Finite partial sums of `A` are eventually constant on the nested cylinders, so they are bounded at the intersection point by the same path bound. Monotonicity gives finite `A(t)` there. No efficiency claim is made.

The argument does **not** cover every fixed `t`. At `t=0` the first letters satisfy `F_0=E_0`, so the averaging-law independence is unavailable at the initial time. The note leaves this start **Open**.

### 4.3 Invariant restrictions and entropy

In a selected cut limit the future rows are i.i.d. in time: `E` Bernoulli(`1/4`), and `B,F` fair, all independent. The two-sided extension of that row law is ergodic. An invariant event of the joint system is independent of the row factor, so restriction to a positive invariant event preserves the row law.

The conditional block-entropy argument is the standard one: entropy given a finite slope tuple `U` is subadditive, at least the unconditional block entropy minus `H(U)`, and the unconditional entropy is linear, so the rows remain fresh given `U`. The slopes then perform independent hold-and-advance walks. The unique stationary law is uniform product on the cycles. Here `h_9=4` and `h_3=3`, so `o_9(r)=2^{r-3}` and `o_3(r)=2^{r-2}` for `r\ge4`. Also `H_9\subset H_3`. Independent uniform slopes therefore give

```math
H(R\bmod 2^r)=r-2,\qquad H((M_E,M_F)\bmod 2^r)=2r-5.
```

The same Bernoulli row law gives zero drift on every such restriction. No intercept-unconstrained drift is inserted, and the relative Haar law is not used to start the argument.

### 4.4 Failed resonance and the diagonal obstruction

For `(3,-3)` with constants `1` and fresh bias `p\ne1/2`, `f-e=I(1-2e)` when `I` indicates odd incoming `T`. Independent exhaustion of all `32` relative starts modulo `8` found both signs of `J_F-J_E` among the eight length-three driver words, with at least two unequal-count words. A length-three block that produces both signs must visit odd `T`. Disjoint blocks therefore give positive lower density of odd `T`, at least `\min(p,1-p)^3/3`. The identity `p_F-p_E=(1-2p)\lim n^{-1}\sum I_i` is then nonzero, so the `GF-701` drift test applies. Equal multipliers with identical constants and starts keep `T=0`, `R=1`, and `F=E`. That diagonal is a realized zero-entropy obstruction and is not a distinct-multiplier model.

---

## 5. Multi-partner subgroup and directional-return criterion (§§3–4)

### 5.1 Kernels and the return test

On a surviving group `K`, the fibres of `\pi_{i,J}` have size `|N|` with `N=K\cap\{x:x_j=x_i\ (j\in J)\}`. The entropy bounds `H(Y)\ge H(X)-\log_2|N|` and `H(Y)\le\log_2[K:N]` follow. For one parity target from a parity pivot on the full product, the kernel size is the order of the cycle intersection times every omitted order. Retaining every other row, including the digit, leaves trivial kernel because the digit fixes the scale. A rank count alone is not used as a lower bound for a nonuniform law.

The directional-return test is quantitative. If marked visits to each projected residue have expected count at most `b_r` in a window `W_r`, stationarity gives conditional atom masses at most `b_r/(\eta W_r)`, hence `H_A(\pi X)\ge\eta\log_2(\eta W_r/b_r)` when the logarithm is positive. The arithmetic tests of §1 are recovered by marking pivot ones (`W_r=L_r`, `b_r=1`) or by the drift window of length comparable to `o_{g^2}(r)`. In the resonant restriction law of §2, uniformity gives `W_r=2^{r-2}` and `b_r=1` in expectation. Causal floor frequencies remain in `[\delta,1-\delta]` on positive invariant restrictions, so the marks keep positive mass.

### 5.2 Finite-family theorem and signed later pivots

The theorem tests each direction from the sampled row to one other row, on every positive invariant restriction. Distinct **signed** nonsampled multipliers replace the older distinct-absolute-value hypothesis. Tied multipliers need positive upper entropy of the ratio on almost every component. Digit driving obtains that extra condition from `GF-681` on separated normalized cosets.

The proof uses the `GF-701` translation lemma in conditional form. Entropy of one original direction supplies entropy of the ratio vector by projection. After passage to a component, a later pivot between opposite signs is handled by an independent Haar translation: each argument becomes a delayed fresh-digit record, and `GF-668` applies to the distinct signed pair. Unequal delays are absorbed into enlarged windows. This step does not transport a two-sided floor through a change of driver. Pair product, fresh slope increments, and the block-entropy argument then give ratio entropy `r-O(1)` at later pivots.

The induction finishes by terminal independence plus the smaller product law on each omission. That is the step that excludes a collective dependence. Pair laws alone are not used. After product, `GF-701` §4 and the Fourier argument on `(U,P)` give componentwise slope uniformity and `K_r=G_r`. Group size is not used to deduce uniformity.

### 5.3 Named tests

- **`(3,5,7)` and `(3,5,15)`.** Every pair has no equal positive powers. All four driving rows work, with the recorded orders and entropies `3r-7` and `3r-8` for `r\ge5`. The relation `3\cdot5=15` constrains multipliers, not independently advanced exponents.
- **`(5,3,-3)` driven by parity 5.** The directions from `5` to `3` and from `5` to `-3` have no shared absolute powers. The later pair `3,-3` has return `(2,2)` and equal fair frequencies, so neither old arithmetic test applies at that pivot. Section 3 supplies the missing direction and entropy `3r-6` for `r\ge3`. Independent order computation gives `o_5(r)=o_3(r)=o_{-3}(r)=2^{r-2}` for `r\ge3`.
- **Competing subgroup.** The kernel of `X_1+X_2-X_3 \bmod Q` has index `Q`. Every pair projection remains complete, while the Haar law loses `\log_2 Q` bits. Independent counting at `r=5` for `(3,5,7)` recovered full pair laws on the locked set, and exactly four of eight binary lifts survived. A single-coordinate advance leaves the kernel. This static law is not a cut law of the proved dynamics.
- **Past-only feedback.** The `GF-701` §7 rule keeps a causal floor `1/4` in each driving row and loses the two-sided floor. Independent traversal at lengths `8` and `12` recovered the level identity, three-step charge, and crossing-flux balances, including the length-`12` move mass `95578160`. Tight `Z` forces pair entropy `r+O(1)`. The relative slope may still have large entropy: on the diagonal, `5/3` has order `o/2` for `r\ge4` because `v_2((5/3)^2-1)=4`, with kernel size `2`. The missing hypothesis is bounded recomputed flips.

---

## 6. Coupled sequel memo (§5)

The memo proposes no correction to the four cited note theorems. It keeps `GF-668` biased collapse at the level of relaxed balance, records the distinct floors and return hypotheses of `GF-681`, `GF-691`, and `GF-701`, and refuses to treat the `GF-701` drift test as necessary. The resonant theorem selects the second intercept. The signed extension concerns later pivots. Neither result is promoted to arbitrary resonant starts. The feedback example fails the two-sided floor. The four quantifier layers of §1 are restated. The memo makes **zero** claims for individual positive-integer Collatz orbits or for the Collatz conjecture. The only Collatz sentences in the package are those denials.

---

## 7. Isolated verifier replay and AST audit

Only `verify.py` and `expected.txt` were copied into a fresh directory outside the repository. Captured raw stdout, not a text-mode console redirect, was compared with `expected.txt`.

| Command | Exit | stdout | stderr | SHA-256 of stdout |
| --- | ---: | --- | --- | --- |
| `python -I -B verify.py` | 0 | 2453 bytes, LF, matches `expected.txt` | empty | `9123473bf07a722d52a4ffdbf7d0957ec1ba18cb2e23cd22487dd24d348f8813` |
| `python -I -B -O verify.py` | 0 | 2453 bytes, LF, matches `expected.txt` | empty | `9123473bf07a722d52a4ffdbf7d0957ec1ba18cb2e23cd22487dd24d348f8813` |

`expected.txt` itself is 2453 bytes, 0 CR, 43 LF, and has the same SHA-256.

AST and source audit of `verify.py`: `0` float constants, `0` complex constants, `0` `/` or `/=` operators, `0` `assert` statements, `0` slash characters, `0` CR bytes. Imports are `collections.Counter`, `hashlib.sha256`, `itertools.combinations`/`product`, `math.prod`, and `sys`.

Independent finite reconstruction, without importing the package checker, recovered:

- the length-eight prefix return masses `[6291456, 3932160, 3538944, 3207168, 2889216, 2647296, 2462400, 2311983]`, weighted mass `16777216`, mean `Z=0`, and inverse-trace SHA-256 `5593cb855f7d95bc7f923491a6d86c47258c3cf589534e387458a3d015d12bc1`;
- the printed `L_r` tables for `r=5,\ldots,16`, including `L_r=2` on `(9,3)` and `(3,-3)`, and the same values already at `r=4`;
- `3072` delayed `-3` identities;
- the `(3,-3)` escape signs on all `32` mod-8 starts;
- four surviving lifts above each collective-kernel point in the checked `(3,5,7)` and `(3,5,15)` cases;
- the length-`12` feedback balances.

These agreements are finite certificates only.

### Fail-closed corruptions

Each mutation below was run under both `-I -B` and `-I -B -O`. Every run exited nonzero with `ValueError`. Optimization did not silence any check.

| Corruption | Observed rejection |
| --- | --- |
| Driver weight `3^{n-J}` replaced by `2^{n-J}` | `return mass` |
| Resonant partner multiplier `3` replaced by `5` | `resonant exponent` |
| Carry-permutation target reduced by one | `carry permutation` |
| Relative numerator sign flipped | `carry lift` |
| Zero-drift target changed from `0` to `1` | `zero drift` |
| Escape pair `(3,-3)` replaced by `(3,3)` | `escape signs` |
| Delayed multiplier `-3` replaced by `-5` | `delayed input` |
| Shared-power length set changed from `{2}` to `{3}` | `shared powers` |
| Product-order loss increased by one | `product order` |
| Crossing-flux identity shifted by one | `crossing flux` |
| Precision witness target changed | `precision witness` |
| Discarded-carry negative control forced to succeed | `accepted discarded carry bit` |

The built-in negative controls already raise the specified `ValueError` labels on the uncorrupted checker: discarded carry bit, frozen exponent, long resonant return, shifted kernel, pairs imply product, free projection, and crossing flux.

---

## 8. Resolution tests

No Blocker or Major finding was recorded, so no repair pin is required. Any later revision of this package should keep `t=0` Open unless a new argument covers that start, keep the averaging-law increment table separate from fixed-intercept drift, and keep pairwise laws from being used as a substitute for the collective induction in §3.

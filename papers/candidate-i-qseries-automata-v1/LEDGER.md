# Claim-to-source ledger — Candidate I

Manuscript: [paper.tex](paper.tex) (12 pages). Pinned source revision: **`b4c8865f9730b58d84492848d8964e804d87f74b`** (verified Phase 41 baseline; receipt commit `343979cae3cd25d5fc50e4895a34ef37505b59a2`). Registry entries: `GF-254`, `GF-255`, `GF-256` (context only), `GF-257`; barrier `BA-124`. [Verification receipt](VERIFICATION.md) · [Priority and readiness](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** No human specialist has read this manuscript. Every proof below is a written argument produced and reviewed by language models.

## Evidence labels

`Kernel-verified` (Lean kernel, `ArithmeticSynthesis.lean`), `Paper proof` (written argument), `Finite certificate` (exact finite computation; a finite measurement, never evidence for a limit), `External input` (a published theorem used as a black box), `Open`. No benchmark constant changes status.

## Theorem and proof dependency map

```
Lemma 2.1 (periodicity of heads and signs)  ─┐
Lemma 2.2 (next term dominates)              ├─> Lemma 2.3 (reading a word at a site) ─> Thm A(a) word law, irrationality
Definition 1.1 (admissible series)           ─┘                                           │
                                                                                          ├─> Thm A(b)  dimension 0   [External: block entropy]
                                                                                          ├─> Thm A(c)  extreme discrepancy
                                                                                          └─> Thm B(a)  b^k <= d+1  [finite core: Lean oriented_residue_word_ceiling]
Thm B(b) sharp series d = b^k-1  [finite core: Lean sharp_head_cycle, sharp_oriented_word_uniformity]
Thm B(c) Jacobi dilation  <- de Bruijn cycles (classical) + Thm A(a)
Lemma 4.1 (Weyl equidistribution of (sqrt t)-phases) ─> Thm C(a)
Thm A proof applied to common rows               ─────> Thm C(b)
Thm C(a) + Lean triangular_pentagonal_*  ───────────> 9/16 pair
Thm C(b) + finite table (24 jumps)       ───────────> 5/9 pair
```

## Claim table

| # | Claim (manuscript location) | Label | Source and dependencies | Formal scope / caveat |
|---|---|---|---|---|
| C1 | Admissible series, residue-and-sign data eventually periodic (Lemma 2.1) | Paper proof | `GF-255`, Phase 41 note §1 step 1; elementary: integer-valued polynomials are periodic mod `d` | Generalizes the single-`Q` statement of Phase 41 Theorem 1 to rows with `s` interleaved quadratic progressions of equal leading coefficient (needed for the pentagonal series). See *Unresolved issues* U1. |
| C2 | Next nonzero term dominates sign and size (Lemma 2.2) | Paper proof | Phase 41 §1 proof paragraph | Polynomial coefficient growth in the exponent and linear gap growth are used; stated with explicit sum bound. |
| C3 | Digits of `{b^t Y}` at a non-exceptional shift are `J_L(site)` (Lemma 2.3) | Paper proof | Phase 41 §1; uses `gcd(b,d)=1` to separate `z/d` from `b`-adic cylinder boundaries | — |
| C4 | Thm A(a): exact word law, error `O(log N / sqrt N)`; `Y` irrational | Paper proof | C1–C3 + row/segment counting | Kernel-verified only for the finite site tables of the examples. |
| C5 | Thm A(b): at most `d+1` words per length; `dim_FS = Dim_FS = 0`; `Y` not normal | Paper proof + External input | C4 + Fano bound + Bourke–Hitchcock–Vinodchandran block-entropy theorem | The extension of the binary statement to a `b`-letter alphabet is the standard one but was **not rechecked** against the publisher's text. U2. |
| C6 | Thm A(c): `lim D_N` equals the arc-excess formula | Paper proof | Thickening argument; Phase 41 §1 "Extreme discrepancy" | Lean checks only the finite theta-five instance (`theta_five_interval_discrepancy`, `2/5`). |
| C7 | Thm B(a): `b^k <= d+1` | Paper proof (transfer) over a Kernel-verified finite core | C4 + `oriented_residue_word_ceiling`, `word_count_le_states`, `pure_residue_word_ceiling` | The Lean statement is purely finite: an emission map from `d+1` sites with equal weights `1/b^k` onto `b^k` words. It says nothing about series. |
| C8 | Thm B(b): the series with `Q = k n^2`, coefficients `-d,1,...,1`, has uniform `nu`, exact order `k`, discrepancy `2 b^{-k}` | Paper proof over Kernel-verified finite core | C4 + `sharp_head_cycle` (heads `0,1,...,d-1,0`, last site `d`), `sharp_oriented_word_uniformity` (`floor(b^k i / d)` bijection) | Discrepancy `2 b^{-k}` is derived here from Thm A(c); not separately in Lean. Finite certificate: `independent_check.py` brute-forces `(b,k)=(2,2),(2,3),(3,2)` to 40,000 digits and reproduces `1/2, 1/4, 2/9`; Phase 41 verifier replays 32,768 digits for `(2,3),(3,2)`. |
| C9 | Thm B(c): every exact order `k` occurs for `(a/d) phi(-b^{-b^k})` | Paper proof | de Bruijn cycles (classical) + C4; both signs of the head give `w` and its complement, both de Bruijn | Not Lean-checked. Finite certificate: Phase 41 verifier compares 65,536-bit enclosures for `23 phi(-2^-8)/255` (order 3) and `phi(-2^-4)/5` (order 2). |
| C10 | Example: `phi(-2^-4)/5` has exact order 2, discrepancy `2/5`; word `0011` | Paper proof; finite law Kernel-verified | `theta_five_residues/pairs/triples/interval_discrepancy` (denominator 5, sites `{1,2,4,3}`) | — |
| C11 | Example: `phi(-2^-4)/15` has exact order 3, discrepancy `7/30`, periods `0001` and `1110` | Paper proof | C9 pattern with `a = 1`, `d = 15`: the word and its complement jointly contain all eight 3-words | Value `7/30` computed by `independent_check.py` from the site set `{1,2,4,7,8,11,13,14}/15` with weight `1/8`; **not in the Phase 41 verifier** and not Lean-checked. The Phase 41 registry (`GF-257`) states the order and the periods but not `7/30`. Finite digit check to 200,000 bits within noise. |
| C12 | Example: `23 phi(-2^-8)/255` exact order 3, discrepancy `46/255` | Paper proof; Finite certificate | Phase 41 verifier prints `theta order 3 D 46/255` | Quoted from the verifier output, not rederived independently. |
| C13 | Thm C(a): irrational `A_1/A_2` gives the clock-averaged product law | Paper proof | Lemma 4.1 (Weyl; first-order Euler–Maclaurin for `e(lambda sqrt t)`), Phase 41 §4 Theorem 3 | Phase 41 states a more general jump schedule; the manuscript states it for the admissible class. Both series must have infinitely many nonzero terms (otherwise `sigma` and `nu` are undefined); Lemma 4.1 is stated for `0 <= u < O` and summed from `m = 1` (R4 findings `I-M2`). |
| C14 | Thm C(b): common exponent polynomials give a lockstep law | Paper proof | Proof of Thm A on common rows | Immediate. |
| C15 | Rectangle discrepancy formula (closed boxes `nu(B)-|B|`, open boxes `|B|-nu(B°)`) | Paper proof | Phase 41 §4 last paragraph | The manuscript's argument is a sketch of the thickening proof. U3. |
| C16 | `(Psi/3, U/3)` at `q=1/2`: pair masses `(2,3,1,2)/8`, discrepancy `9/16`, positive mutual information | Kernel-verified finite tables + Paper proof (transfer) | `triangular_pentagonal_heads`, `triangular_pentagonal_joint_pairs`, `triangular_pentagonal_rectangle_discrepancy` (`486/864`); Thm C(a) with `A_1/A_2 = 1/3` | Neither marginal is simply normal (one-frequencies `3/8` and `5/8`). The pair is therefore not jointly uniform in base 2. Mutual information formula is symbolic and positive by strict relative entropy. |
| C17 | `(DE(1/2)/3, V(1/2)/3)`: 12-row grid `/72`, digit masses `(4,3,2,3)/12`, discrepancy `5/9` | Paper proof + Finite certificate | Thm C(b); Phase 41 cross-track verifier prints the matrix and `5/9`; independently recomputed in `independent_check.py` | Not Lean-checked. Table 1 of the manuscript lists the 24 jumps. First marginal not simply normal (zero-frequency `7/12`); second is simply normal. |
| C18 | Remark: real periodic coefficients break the theorem | Paper proof (trivial) | Phase 41 §1 "Coefficient scope" | — |
| C19 | Remark: `5/12 + sqrt(3)/72` is *not* proved in this paper | Scope statement | `GF-256`; Phase 41 Euler note §2 | Assigned to Candidate G; see `PRIORITY_AND_READINESS.md`. |

## Lean declaration inventory (`NormalityChecker/ArithmeticSynthesis.lean` at `b4c8865`, lines unchanged on the Phase 42 branch)

Lean 4.36.0 on Hail; axioms `propext`, `Classical.choice`, `Quot.sound` only (registry scope for `GF-254`). Line numbers are of the declaration.

| Declaration | Line | Exact formal statement (informal) | Used for |
|---|---|---|---|
| `word_count_le_states` | 267 | A surjection-by-positive-weight from a finite set `sigma` onto `Fin m` forces `m <= card sigma` | C7 |
| `pure_residue_word_ceiling` | 280 | Unoriented `d`-state graph: `b^k <= d` | context |
| `oriented_residue_word_ceiling` | 287 | `d+1` sites, equal weights `1/b^k` on every word: `b^k <= d+1` | C7 |
| `sharp_oriented_word_uniformity` | 317 | `d = b^k - 1`: each word bin of `gridWord` receives exactly weight `1/b^k` | C8 |
| `sharp_head_cycle` | 326 | heads `(-d + j) mod d = j mod d`; the last site is `d` | C8 |
| `theta_five_residues` / `_pairs` / `_triples` / `_interval_discrepancy` | 348 / 354 / 360 / 373 | denominator-5 doubling orbit, pair counts one each, triple counts `(0,1,0,1,1,0,1,0)`, interval-score bound `8/20 = 2/5` attained | C10 |
| `euler_seventeen_parameters` / `_head_weights` / `_pairs` / `_triples` / `_aligned_quaternary` | 428 / 399 / 409 / 415 / 422 | Euler derivative at denominator 17 (context only; not used in the main theorems) | Remark 5.3 |
| `triangular_pentagonal_heads` | 463 | heads close after 12 rows; weights `(1,2,1,0)` and `(1,5,2,4)` up to factor 3 | C16 |
| `triangular_pentagonal_joint_pairs` | 475 | binary joint pair masses `(2,3,1,2)` with grid weight 96 | C16 |
| `triangular_pentagonal_rectangle_discrepancy` | 492 | all 100 grid rectangles score `<= 486`; the open unit square attains 486 (`486/864 = 9/16`) | C16 |

**What the Lean module does not contain:** any infinite series, any limit, any gap-weight or tail estimate, any equidistribution statement, the Jacobi dilation construction, the dimension statement, the `5/9` pair, or the `7/30` and `46/255` discrepancies.

## References

All eleven entries in [references.bib](references.bib) are cited. Checked against an independent listing during Phase 42: Niven–Zuckerman (Pacific J. Math. 1, 103–109), Good (J. London Math. Soc. 21, 167–169), de Bruijn (Proc. 49, 758–764 = Indag. Math. 8, 461–467), Schnorr–Stimm (Acta Inform. 1(4), 345–359). **Recalled, not rechecked:** Borel 1909, Dai–Lathrop–Lutz–Mayordomo (TCS 310, 1–33), Bourke–Hitchcock–Vinodchandran (TCS 349(3), 392–406), Weyl 1916, Kuipers–Niederreiter 1974. **Unverified and not relied on:** Andrews–Berndt, *Ramanujan's Lost Notebook, Part I*, Springer 2005, §6.2 eq. (6.2.48) and Entry 9.4.7 as recorded in repository notes. The manuscript cites that book only as background and does not repeat those section numbers. No DOI is given for any entry.

## Unresolved issues

- **U1 — generalization from one progression to interleaved rows.** Phase 41 Theorem 1 is written for a single `Q(n) = An^2 + Bn + C`; the pentagonal series (two progressions `P_n^+`, `P_{n+1}^-`) are covered there only by the sentence "normalized increments, period translation, and boundary estimates are unchanged". The manuscript states and proves the multi-jump version (Definition 1.1, Lemma 2.1–2.3). The proof is a routine extension but has had AI review only.
- **U2 — finite-state dimension input.** The dimension statement uses the block-entropy characterization for a `b`-letter alphabet. The cited paper treats binary sequences; the extension by dividing by `log b` is stated but not rechecked. The proof of `dim = 0` therefore rests on an unverified external input. (Theorem A(b)'s first sentence, at most `d+1` words per length, is unconditional.) [`notes/phase42/s0-audit-automata-ray-lambert-sol.md`](../../notes/phase42/s0-audit-automata-ray-lambert-sol.md) §3 independently reconstructed `GF-254`, `GF-255` and `GF-257` as *sound* (AI review only, not independent human peer review) and cites Bourke–Hitchcock–Vinodchandran Theorems 5.4 and 5.10 (<https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf>) for the finite-alphabet normalization. Primary publisher verification of U2 remains a pre-release gate.
- **U3 — rectangle discrepancy.** The two-coordinate thickening argument is a sketch; the specific `4 x 4` grids are checked exactly (Lean for `9/16`, replay for `5/9`).
- **U4 — non-minimal examples.** `phi(-2^-4)/15` uses `d = 15`, not the minimal `d = 7`; the discrepancy `7/30` is new to this paper and has no Phase 41 certificate beyond `independent_check.py`.
- **U5 — gaps in prior art.** No source for the first statement of "every finite order is realized by periodic decimals" was located beyond the Good and de Bruijn papers; priority is unassessed by a human. See `PRIORITY_AND_READINESS.md`.
- **U6 — unproved extension excluded.** The two-series Euler sum with the irrational frequency `5/12 + sqrt(3)/72` is not part of this paper. It belongs to Candidate G ([outline](../../notes/phase42/p2-candidate-g-outline-sonnet.md)); the Stage 0 reconstruction of `GF-256` ([`s0-audit-automata-ray-lambert-sol.md`](../../notes/phase42/s0-audit-automata-ray-lambert-sol.md) §4) restricts its zero-drift step to `E` and `E^3` at odd prime powers, which does not affect any statement here.
- **U7 — build.** The PDF has no overfull boxes and four cosmetic underfull boxes (one in the byline and three in the kernel-verified item list). The PDF is not byte-reproducible by the stated command without `SOURCE_DATE_EPOCH`; its SHA-256 is recorded in `VERIFICATION.md`.

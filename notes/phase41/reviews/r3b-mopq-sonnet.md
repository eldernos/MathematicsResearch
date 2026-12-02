# Phase 41 R3b cross-provider review (`phase41-r3b-mopq-sonnet`)

Base commit reviewed: `8a5c56fb2813c36e23e86c9645ab8cc7f9837525`. Reviewer: Sonnet 5.5. Reviewed deliverables: `W1-MOP-Sol` ([note](../w1-stoneham-classical-sol.md), `scripts/phase41_stoneham_classical_sol.py`) and `W1-Q-Wildcard-Astra` ([note](../w1-qseries-automata-wildcard-astra.md), `scripts/phase41_qseries_automata_wildcard_astra.py`). No reviewed file was edited.

**Cross-provider AI review is not independent human peer review.** Nothing below changes an evidence label, a benchmark status or a registry entry. No Lean artifact was touched, so no `lake build`, `leanchecker` or `scripts/verify.sh` run was made. All replays ran locally with Python 3.13; `mpmath` and `pdftotext` were used only for the reviewer's own cross-checks and are not dependencies of the reviewed scripts.

## 0. Verdict

| Deliverable | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| `W1-MOP-Sol` | **accept with repairs** | 0 | 2 | 6 |
| `W1-Q-Wildcard-Astra` | **accept with repairs** (no mathematical defect found) | 0 | 1 | 4 |

No Critical finding. Every theorem I re-derived or re-computed survived. The two Moderate findings in `W1-MOP-Sol` concern the mixed-product claim (hidden inputs, over-strong scope against ST-35, and a vacuous finite check) and certificate counts that overstate content. The Moderate finding in `W1-Q-Wildcard-Astra` is a citation that can no longer be verified because the cited domain was taken over.

## 1. Replay and numeric hygiene

| Check | MOP script | Q script |
|---|---|---|
| `python -B <script>` exit code | 0 (1.8 s) | 0 (8.8 s) |
| Independent AST scan (float/complex/bytes literals, `/`, augmented `/`, `float`/`complex`/`Decimal`/`sqrt`/`log`/`exp`/`math.*` calls, two-argument `pow`, negative `**` exponents) | 0 violations | 0 violations |
| Imports | `fractions`, `functools`, `itertools`, `math.{comb,gcd,isqrt,prod}`, `pathlib`, `ast` | `fractions`, `collections`, `itertools`, `math.{gcd,isqrt,lcm}`, `pathlib`, `ast` |
| Every numeric claim in the note matches script output | yes (list below) | yes (list below) |

My AST scan was a separate script (`ast.walk` over both files), not the scripts' own `audit` functions. Negative exponents occur only in three-argument `pow(x, -1, p)`, which is modular and exact.

MOP numbers confirmed against the printed output: orbit sizes 1270 / 67643 / 42454; 3,360 shell separations; 30 reciprocal starts; 126 model correlations; 21,138 cube cuts with 19,682 at full depth; shell tests 9536 + 320 + 4736 = 14,592; 83 Vacca cancellations; 26 Bessel checks; 18 Padé cases; 510 "packets" (see M-2); 486 Fibonacci identities with 164 full-pole instances.

Q numbers confirmed: the 50 ordinary, 2 dilated, 2 sharp-denominator prefixes and 6 paired checks; 2,384,413 interior words; maximum ordinary error 319/4095; every printed mass vector and discrepancy (`5/12, 1/2, 1/3, 1/3, 5/12`; `2/5`; `55/147`; `9/16`; the `(1,1,1,1)/4`, `(1,0,1,0)/2`, `(1,0,0,1)/2` vectors). The counts 1296 and 100 for the box enumerations follow from `d + 1` cut values (8 and 4) giving 36² and 10² intervals.

`python scripts/portal.py check` printed `Portal verified: 424 registered results, 300 Markdown files, links, anchors, identifiers, topics and figures.` at the base commit. I re-ran it after adding this file and the output was identical (still 300 Markdown files), so the portal's scope evidently excludes `notes/phase41`; that is why it does not flag the broken anchor in MOP m-4.

## 2. Independent verification performed by the reviewer

Everything in this list was computed outside the reviewed scripts, except where a reviewed function is named.

- **Descent lemma (MOP M1).** With the reviewed `mass` recursion: `M_2(y) = 0` on `[3/2, 2)`. The congruence `M_{ep^r}(t; z=2) ≡ M_e(t/p^r; z=2^{p^r}) (mod p)` held in 280/280 random cases for `r = 1`, `(e,p) ∈ {(2,3),(2,5),(3,3),(3,5),(4,3),(2,7),(3,7)}`, and 90/90 for `r = 2`. A brute-force scan of `M_e(y) mod p` over all dyadic cuts `y ∈ [1,2)` with at most `e` binary ones (depth ≤ 16 for `e = 3`, ≤ 9 for `e = 4`) found no zero for `(3, 2731)`, `(4, 43691)`, `(4, 262657)`. This agrees with the closed-orbit certificates by a different route. The third-order data match Phase 17 Theorem 4 at `k = 3`: `r ≥ 2k − 2 = 4`, cut `t/3^{r-2}`, twist `2^{3^m} mod 27` constant `= 2^9` for `m ≥ 2`, degree `2·3^2 = 18`.
- **Reciprocal packets (M3).** Re-derived `a = U/(tB)`, `gcd(U,6) = 1`, `a ≥ 1/24`, the coefficient `c_3 = −1/(9ta²) − 1/(27t³a⁴)`, the ternary leading term and the parity of the factor count (three equal powers merge into one, so `s → s − 2`), the Cauchy remainder, and the phase argument (`θ ∈ [1/4,1/3)` forces `2θ ∈ [1/2,2/3)`, and `2 sin(πθ) ≥ √3` on both ranges).
- **Cubic signs (O1).** Downloaded Tao–Teräväinen, *Algebra & Number Theory* 13 (2019), and read Corollary 1.8. Its hypothesis is that the product `g_1⋯g_k` of 1-bounded multiplicative functions does not weakly pretend to be any `χ(n)n^{it}`. Weak pretension means `D(f,g;X)² = o(log log X)`. Part (ii) gives one logarithmic-density-zero set `X_0` outside which the unweighted correlation tends to 0 for all shift vectors. This matches the note's use. The note's verification of non-pretension (real part at most `2/3` at `θ = 0`; bounded `Σ p^{-1-iθ}` over a progression for `θ ≠ 0`) gives `D² ≥ c log log X`, which is stronger than needed. The barrier model is correct: `E[σ_n I_{n+1}] = (−1)^{⌊log₂ n⌋}/4`, and at `X = 2^m − 1` the ordinary mean is `−(−1)^m/12 + o(1)`.
- **Cube depths (O2).** `c_m = Σ 3^{-v_3(xyz)}` (Phase 39), so the script's weights `3^{9−depth}` are correct and no unit-part issue arises. The thresholds `3·27^a, 29·27^a, 55·27^a`, the exchange inequality, the orbit-of-three cancellation, and the diagonal count (`w ∈ {1,2}`, so 1 or 2 diagonals) all check. The script covers `a ≤ 2` only.
- **BBP rows (P1, P2).** Evaluated `G`, `T`, `W` at 60 digits with `mpmath`: `G − π²`, `T − 672ζ(3)`, `W − 672ζ(3)` are all below `4·10⁻⁵⁸`. Equation (5.7) holds to `4·10⁻⁶²`, the `log²2` substitution to `3·10⁻⁶¹`, the row `D` to `4·10⁻⁶⁰`, and the Adegoke (6.16) combination equals `672ζ(3)` exactly at working precision. In the arXiv PDF I located (5.1), (5.7) and (6.16) with the weights `16/7, 32/7, −48/7, −92/7` (times 672 gives `1536, 3072, −4608, −8832`). Every normalized coefficient quoted in §5 matches: `B, E', D = 144, 288, −96` at `2p` and `−432, −288, −864` at `4p`; `T = ±2048`, `V = (3/4)T`, `T(2p) = −22528`, `V(2p) = 0`, `W(2p) = 67584`. Shell non-vanishing holds for all 64 class/sign pairs for `H ≤ 400` (the script stops at 149/5/74). The asymptotic exponents `2/5, 3, 3/2` follow from the bands.
- **Fibonacci (BC-42).** Re-derived the matrix identity, the valuation lift `v_p(F_{ℓr}) = v_p(F_r) + v_p(ℓ)` for odd `p` (the `j = 1` term has valuation `v+1`; all others have at least `v + 2`), the `u⁴ = 1` reduction through Cassini, and the positivity of `S_h(u)` at `u ∈ {±1, ±i}`. I also re-derived the Lambert coefficient formula for `ψ/√5`.
- **Padé, Cahen, Ridout, quadratic logs.** All rederived. Cahen's recurrence `r_{k+1} = (1 + 1/(D_kD_{k+1}))/r_k` is correct, and `1/(s_j − 1) − 1/(s_{j+1} − 1) = 1/s_j`. The norm-one parameters give `i`, `(1+√−3)/2`, `(1+√2)²`, `2+√3`. The roster entries BC-01–07, 22–26 and 42 match `docs/benchmarks/classical-constants.toml`.
- **Q note (all of it).** Re-implemented the series independently (Python big integers, `END = 2N` truncation) and counted words. At `N = 2^19` the largest deviation over the 15 `d = 3` tables (`j = 0, 1, 2`; `1/24` and `1/72` units) is `0.015`; it falls `0.053 → 0.025 → 0.015` at `N = 2^14, 2^17, 2^19`, consistent with `O(log N/√N)`. Joint `(Ψ(q³,q)/3, U/3)` at `N = 2^19`: digit pairs `(0.2496, 0.3754, 0.1248, 0.2502)` against `(2,3,1,2)/8`; open unit square mass `0.4359` against `7/16` (so deficit `9/16`). `(DE/7, D(E³)/7)`: pairs within `0.003` of `1/4`, open square `0.6264` against `92/147 = 0.6259`. The `d = 1` joints match. Dilated `a/d = 3/15` (`k = 2`) and `23/255` (`k = 3`) have uniform `k`-words to `±3·10⁻⁴` and the claimed zero `(k+1)`-words. Sharp denominators `d = 7` (`b = 2`) and `d = 8` (`b = 3`) give `d + 1` equal-mass words. I derived `U = Σ q^{P_n^+}(1 − q^{2n+1})` and `V`, `E` from the two-variable definition and checked the sign lists `(+,−,+,−)`, `(+,+,−,−)`, `(+,−,−,+)`. I also verified numerically that `U = Σ_{n≥0} (−1)^n q^{T_n}/(−q;q)_n` (Rogers–Fine form) to 30 digits at `q = 0.3`.
- **Links.** All relative links resolve except one anchor (m-4 below). All HTTP links return 200 except the Ridout DOI (403, publisher bot block) and the Andrews–Berndt URL (A-M1).

## 3. `W1-MOP-Sol`

### Claim-by-claim status

| Claim | Status |
|---|---|
| Degrees `3·2731^r`, `4·43691^r`, `4·262657^r` | Survives. The descent to `M_e` modulo `p` with weight `2^{p^r} ≡ 2` is the Phase 17 mechanism; certificate and my brute-force scan agree. |
| Third-order obstruction (`M_{2·3^r} ≡ 0` mod 27, `r ≥ 4`, cut `131/128`) | Survives; matches Phase 17 Theorem 4 at `k = 3`. |
| `D^- = 0`, cluster set `[0, D^+]` for `α(2,3)α(2,5)` and the `O_ε(1 + log* log X)` bound | **Logic plausible, inputs not stated, scope exceeds ST-35, certificate vacuous** (M-1). |
| Reciprocal phase at fixed packet order (`Q_j`, `U^{j+1}`, scale `s log₂ t`) | Survives. Average-start paragraph needs a missing bound (m-3). |
| Cubic signs at almost all scales | Survives. Tao–Teräväinen Corollary 1.8 hypotheses are met; the conversion barrier is correct. |
| `C_1(3)^3` depth bands | Survives. Duplicates GF-74 without attribution (m-1). |
| Four prime bands off `π²`; halved odd exponent for `ζ(3)` | Survives; verified numerically and by independent shell scans. |
| BC-42 growth, BC-01–07 repetition bound, BC-22–26 | Survives. |
| 8-coordinate BBP head joint law | Survives as stated; remains fixed-cutoff only. |
| Euler `J ≥ 2` CRT extension | Plausible and mechanical, but sketch-level (m-5). |

### Findings

- **M-1 (Moderate). Mixed-product claim.** [Note, lines 29–51; script lines 144–154; note line 291.]
  (a) The proof imports Phase 17 D2's inequalities `v_3(L − α_3(a,d)) ≥ K − r − 1`. It needs three facts it never states: `α_3(a,d)` is one 3-adic integer for a given shape on its sheet; every same-shape shell has `L ≡ a (mod 2)`, so two shells share a sheet; and the unique root is what D2 means by "the zero". Without these the ultrametric step `v_3(L' − L) ≥ min(K,K') − R − 1` is not justified.
  (b) The registry says otherwise. ST-35 records `D^-(x) = 0`, power-tower spacing and `O_ε(log* T)` sparsity only for radices satisfying the one-sheet simple-zero hypotheses, and for `(2,3,5)` only the `4/11` equivalence. The note asserts them for `(2,3,5)` with no hypothesis. Either the argument really bypasses the simple-zero hypothesis (it seems to need only uniqueness of the root per shape and sheet) and ST-35's scope should be updated, or it needs that hypothesis for each of the finitely many shapes.
  (c) The "finite certificate" for M2 is a tautology. `check_shell_separation` asserts `v_p(2·stride·p^depth) ≥ depth` and `2·stride·p^depth ≥ p^depth` for pairs built to satisfy it; it tests none of the hypotheses. My own scan of `R_n` over all 70 plateaus up to `3^11` found no nonrectangular plateau with reduced denominator ≤ 45, which is consistent with the claim but also essentially uninformative at this range.
  **Repair.** Add a lemma listing (a) with exact citations to D2/D3. State explicitly which ST-35 hypotheses are used or avoided, and register the clarified scope. Replace the certificate with a real replay (for example, enumerate bounded-denominator nonrectangular plateaus via the Phase 17 checker and test the displayed valuation inequalities), or relabel line 291 so the 3,360 pairs are "arithmetic sanity".

- **M-2 (Moderate). Certificate counts overstate content.** [Note line 291; script lines 208–218, 339–348, 434–446.]
  The 126 "model correlations" are 126 evaluations of one local identity on at most 7 bits. The P2 check compares two lists of 8–10 integers. The 510 "positive Sylvester packets" are ordered duplicates: `Σ_{size=1}^{8} 2^{size}` counts each of the 255 distinct nonempty subsets of `{s_0,…,s_7}` more than once (and the empty subset). The 3,360 pairs are M-1(c). The M1 orbit certificates, the 30 reciprocal starts, the 21,138 cube cuts, the BBP shell tests, the Vacca/Bessel residues and the Fibonacci identities are genuine.
  **Repair.** Report distinct counts (255 subsets), split "exact certificates" from "arithmetic sanity checks" in §8, and do not describe the sanity checks as certifying the asymptotic claims.

- **m-1 (Minor). Attribution in O2.** [Note lines 8, 108–132.] The plateau theorem `e_M = 3a` on `[3·27^a, 29·27^a)` is GF-74 (registry: "68.8% of every logarithmic scale"). The established-inputs list does not cite GF-74. State what is new (`e_M ≤ E(M) − 1` for `3 ∤ E(M)` and the explicit threshold list `(3a, 3·27^a), (3a+1, 29·27^a), (3a+2, 55·27^a)`), and cite GF-74. Also extend the script past `a = 2` or note that thresholds for `a ≥ 3` follow only from the exchange argument.

- **m-2 (Minor). Auxiliary primes for `T`.** [Note line 173; script line 323.] For `T` the Bertrand prime `q ∈ (H/2, H]` can only be 5 at `H = 6`, and `5 | 120`, so "a unit class" does not literally apply. The claim (a signed power of two at `5r`) is true: the normalized coefficient is `±2048`. I verified non-vanishing through `H = 400` for all three rows. **Repair:** raise `last` for `T` to at least 12, or say that `q | 120` is handled by direct evaluation.

- **m-3 (Minor). Average-start paragraph.** [Note line 84.] "The multiplicity of each residue in the packet is bounded" needs `log₂ U ≥ t` (true since `U = atB ≥ tB/24 > 2^t` for `t > 24`) so that the lag `≥ log₂(U^{j+1}/|h|)` exceeds `3t/2`. Add the inequality. The sentence about "the unit class `Q_jU^{j+1} mod U^j` contains a lift with an almost coherent prefix" compares a lift with `Q_j`, not `Q_j` itself, and its purpose is unclear; either explain what it excludes or drop it.

- **m-4 (Minor). Links.** [Note line 201, line 136.] Anchor `../phase38/w1-classical-scan-sonnet.md#4-f3--eulers-constant-γ` does not exist; the heading is "4. F3 — Euler's γ (exploratory; outside BC-01…BC-50)", whose GitHub anchor is `#4-f3--eulers-γ-exploratory-outside-bc-01bc-50`. `portal.py check` does not catch it. Line 136 has a stray `?` between the Nagura and Bertrand links.

- **m-5 (Minor). Euler `J ≥ 2`.** [Note line 205; script lines 371–403.] The extension of the Phase 40 Sondow/CRT step from modulus `p²` to `p^J` is mechanically correct (`c_n ≡ p(A_n − T_n)(pZ_n)^{-1} mod p^J` gives `A_n − T_n − c_nZ_n ∈ p^{J−1}Z_p`). But "choose the fixed atom moduli sufficiently small for each J" leaves the constant unspecified, and the script certifies only the `J = 1` polar identity (the Frobenius congruence `M_{kp} ≡ M_k` is not tested). **Repair:** give an explicit `ρ(J)` (for example, `ρ^{2n} e^{Jn} = o(16^{-n})` holds when `ρ < exp(−(J + log 16)/2)`) and add a replay of `M_{kp} ≡ M_k (mod p)` on the Vacca rows.

- **m-6 (Minor). Normalization of `T` and `W`.** [Note line 175; script lines 305–336.] Only `G` is enclosed (Machin enclosure, interval overlap). The values `672ζ(3)` of `T`, `V`, `W` are cited, not replayed. I checked all three to `10⁻⁵⁷`; adding a small exact enclosure for `T` and `W` would close this. Also note the `π²` enclosure test is an overlap test, so state it as consistency rather than certification of the identity.

## 4. `W1-Q-Wildcard-Astra`

### Claim-by-claim status

| Claim | Status |
|---|---|
| Theorem 1 (residue automaton, side of approach, discrepancy formula, `dim_FS = Dim_FS = 0`) | Survives. Independent word counts at `N = 2^19` agree; the interior-position check (2,384,413 positions) tests the site and side structure exactly. |
| Sign conventions for `U`, `V`, `E` | Survives. Derived from the definition of `Ψ(a,z)`; `U` equals the Rogers false theta `Σ (−1)^n q^{T_n}/(−q;q)_n`. Page and entry numbers unverified (A-M1). |
| `d = 3` tables (`/24` for `j = 0`; `/72` for `j ≥ 1` by parity) | Survives. Parity reduction (`e^j mod 3`) is correct. |
| Sharp bound `b^k ≤ d + 1`, attained at `d = b^k − 1` | Survives. Heads `0,1,…,d−1,0` with opposite faces at the two zero heads; `⌊(d+1)i/d⌋ = i` for `i < d`. |
| Unbounded exact order `k` for every `b ≥ 2`, `k ≥ 1` via `(a/d)φ(−b^{-M})`, `M = b^k`, `d = b^M − 1` (for example `φ(−2^{-4})/5`) | Survives. The gap `M(2n+1)` is a whole number of periods; each `k`-word appears once per period for both the de Bruijn word and its digit complement; `0^{k+1}` is absent. Confirmed numerically for `(b,k) = (2,2), (2,3)`. |
| Theorem 3 (joint law, irrational and rational ratio) | Survives; irrationality condition `√(A_1/A_2) ∉ ℚ` is the right one. |
| `(Ψ(q³,q)/3, U/3)`: vector `(2,3,1,2)/8`, rectangle discrepancy `9/16`, mutual information formula | Survives. `p_{11} = 1/4`, marginals `3/8` and `5/8`, open-square mass `7/16`; verified empirically. |
| `(DE/7, D(E³)/7)`: `55/147`; `d = 1` joints | Survives. |

### Findings

- **M-1 (Moderate). Sign-convention citation cannot be verified through the cited link.** [Note line 57; also line 48 for context.] The URL `https://www.ramanujaninstitute.com/Lost%20Notebook/Part-1.pdf` no longer serves the book. On 2026-12-02 it redirects (301) to an unrelated site (first `floridajusticetransitions.com`, then `shukerscholarship.com`). The domain appears to have been taken over. The reviewed claim (Andrews–Berndt equation (6.2.48), pp. 157–158 of Part I, derived from Entry 9.4.7 on p. 36) therefore could not be checked at its source. I verified the mathematical content independently (the `U` expression and its Rogers–Fine series, above) but not the numbering or pagination. **Repair:** remove the link, cite the book by bibliographic data (Andrews and Berndt, *Ramanujan's Lost Notebook, Part I*, Springer, 2005, §6.2), and either re-check (6.2.48) against a copy or reword "explicitly derive" as "derive an equivalent expression". Also audit other notes for this host.

- **m-1 (Minor). Tolerances in the finite replay are loose.** [Script lines 252, 270, 281, 297; note line 127.] The ordinary comparisons allow `1/9 ≈ 0.111` and observe at most `319/4095 ≈ 0.078`; paired comparisons allow `1/25`; dilated comparisons allow `1/50`; sharp-denominator comparisons allow `1/32`. These do not distinguish the claimed laws from nearby alternatives. The strong evidence is the per-position interior check, which asserts exact equality of predicted and certified words. For the joint laws only digit frequencies are compared. **Repair:** either tie each tolerance to the proven rate `C·log(2N)/√N` with the constants used, or enlarge `N` for the joint cases. My own replay at `2^19` reached `≤ 1.5·10⁻²` for the single-series tables and about `10⁻³` for the joint vectors. Compare site pairs, not just digit pairs, so the `9/16` and `55/147` deficits are tested directly.

- **m-2 (Minor). `audit()` is weaker than described.** [Script lines 11–21; note line 125.] The note says the audit "excludes floating-point constants, constructors, and true division". The function rejects float/complex constants (via the allowed-type test), `ast.Div` and a short list of names, but it does not restrict imports or attributes, so for example `math.sqrt` would pass. My independent scan found none, so this is hygiene only. Compare the stricter audit in the MOP script.

- **m-3 (Minor). Wording in Theorems 1 and 3.** [Note line 30; lines 94–100.] The remark "for `Y < 0`, passing from `{Y}` to `{|Y|}` …" is correct but easy to misread: the digits of `x = {Y}` need no reflection for either sign, because `{b^tx} = {b^tY}`. Say that the reflection concerns `|Y|`. In Theorem 3 the sentence "If the ratio is rational" should read "if `ρ = √(A_1/A_2)` is rational". Add that Theorem 2's bound `b^k ≤ d + 1` is for `d` coprime to `b` (the non-coprime case reduces to this by the stated radix shift).

- **m-4 (Minor). Block-entropy citation.** [Note line 32.] Bourke–Hitchcock–Vinodchandran states the characterization for binary strings with aligned blocks (Theorem 5.4 for strong dimension, Theorem 5.10 for dimension). The note correctly uses disjoint blocks but applies it in base `b`. Say that the extension to a `b`-ary alphabet is standard (Huffman coding and the Ziv–Lempel argument are alphabet-independent), or cite the `b`-ary form.

## 5. Repair checklist (concise)

1. MOP M-1: state the three Phase 17 facts, reconcile with ST-35's registered scope, replace the vacuous M2 certificate.
2. MOP M-2: distinct counts (255), separate certificates from sanity checks in §8.
3. Q M-1: replace the hijacked Andrews–Berndt URL; re-verify (6.2.48) pages.
4. MOP m-1 to m-6 and Q m-1 to m-4 as listed. None blocks acceptance.

## 6. Scope and hygiene

- Evidence grades are applied consistently: both notes keep `Paper proof`, `Lean-supported paper proof`, `External input`, `Finite certificate` and `Open` distinct, and both state that cross-model review is not independent human peer review (MOP line 13, Q line 11). The one mislabel is MOP's M2 "finite certificate" (MOP M-1(c)).
- Neither deliverable changes a classical-constant benchmark status (MOP §7 and Q §7 both say so), and the finite digit statistics are treated as measurements only.
- Neither deliverable is registered in `docs/registry` or `notes/phase41/assignment-manifest.toml` at the reviewed commit. That is an integration step, not a defect.
- The `Open` scopes are honest. In particular, the reciprocal packet (`o(t)` at prescribed starts), the cubic all-scale signed law, the full BBP joint law, `γ`-denominator exclusion and `C_1(3)^3` irrationality are all left open; the Q note leaves the undilated-theta question open.

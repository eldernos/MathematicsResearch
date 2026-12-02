# Phase 40 · Stage 0 · §4 Heavyweight cross-provider audit (`S0-Audit-Sonnet`)

Auditor: Claude Sonnet 5.5 (Anthropic). Target: the Phase 39 flagship results `GF-214`, `GF-215`, `GF-221`, `GF-222`, `GF-224`, `GF-225`, `GF-226` and the §3.7 historical-attribution and benchmark-frontier text, as they stand at base commit `9ca1247bc2087d0c22e4133100c07e17d4d059a4` (Phase 40 Stage 0 precision fixes included).

**Cross-provider AI review is not independent human peer review.** This note is a mathematical audit by a language model. It is neither kernel verification nor refereeing. Where it says "confirmed", it means: re-derived or re-computed here, with the stated method, and found consistent.

Working branch note: the audit was run in worktree branch `t3/phase40-s0-cross-provider-audit` (HEAD = `9ca1247`, the Stage 0 base commit). The branch `research/phase-40-joint-arithmetic-frontiers` already carries a later commit (`dd63cf5`, `notes/phase40/s0-audit-sol.md`). I did not read that file before writing this one, so the two audits are independent. This file does not collide with it.

## 0. Verdict

| Item | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| `GF-222` critical squarefree `E*(2)` | **Confirmed.** Every constant reproduced; the multi-scale amplification, rounding directions and carry-recovery chain re-derived. | 0 | 0 | 2 |
| `GF-224` weighted signed Lambert | **Confirmed.** Floors `33/112`, `7/24`, `49/160`, `119/384`, `19/64` recomputed independently; boundary scope consistent across registry, benchmarks and README. | 0 | 0 | 3 |
| `GF-214` / `GF-215` moment-cancelling logs | **Confirmed.** Identities, positivity, minimal-support family, growing-order family re-solved in exact arithmetic. | 0 | 0 | 2 |
| `GF-221` subexponential deadline | **Mathematically confirmed; theorem number and constant verified from the primary source** (Theorem 1.6, constant 1/64). One scope-disclosure defect: the improvement is effective only at astronomically large `d`. | 0 | 1 | 1 |
| `GF-225` / `GF-226` | **Confirmed.** `π²` plane, threshold 13, Padé/Newton laws recomputed; two-prime NN-cell and cap-two arguments read through. | 0 | 0 | 3 |
| §3.7 attribution / benchmark frontier | Attributions verified against primary arXiv records. Benchmark `BF-26` is current. Two front-facing doc pages carry stale Phase 38 frontier text. | 0 | 2 | 2 |

**No Critical finding. Nothing requires immediate mathematical repair.** The three Moderate findings (§5) are scope-disclosure and stale-frontier defects. They should be repaired before any manuscript or front-page text is regenerated from these entries.

## 1. Method and evidence

1. **Replays.** All eight Phase 39 scripts behind the audited tracks were run twice: once plainly (`python -B scripts/phase39_*.py`) and once under a float-trapping harness (§1.2). Every run exited 0 and printed `PASS` or `all checks passed`. The two stdout streams are byte-identical for all eight scripts. The repository tree stayed clean (`-B`, no `.pyc`).
2. **Independent reconstructions** (Python `Fraction`, `mpmath` at 40 digits). See §2–§4.
3. **Primary source for `GF-221`:** DeVos–Goddyn–Mohar–Šámal, *A quadratic lower bound for subset sums*, Acta Arith. 129 (2007) 187–195. I read both the arXiv v2 PDF (`math/0612045`) and the published Acta PDF served by the IMPAN link in the note. Both give identical numbering.
4. **Attribution sweep:** the arXiv records for `2605.24160`, `2508.09319`, `2506.12929`, `math/9803067`, `1910.05070`, `2007.01329`, `2010.12929`, `2512.01739` were fetched and compared with how the repository cites them.
5. **Static Lean check only:** all 15 cited Lean declarations for `GF-214`, `GF-222`, `GF-224` exist in `NormalityChecker/FrontierEscape.lean`, and `fixed_support_orbit_estimate` exists at `NormalityChecker/SmoothOrbit.lean:207`. Neither file contains `sorry` or `axiom`. **`lake build` was not run** (builds belong on Hail); I read the statements of `short_arc_binary_lifts`, `discrepancy_gap_of_mixed_windows`, `carry_recovery`, `weighted_block_floors` and `weighted_block_floor_base32_opt`.

### 1.1 Replay table

| Script | Exit | Wall (plain) | stdout sha256 (12) | float-trap: `/` checked | float-trap: `**` checked |
|---|---|---|---|---|---|
| `phase39_critical_squarefree_sol.py` | 0 | 0 s | `5cda3b1d789f` | 0 | 711 |
| `phase39_squarefree_closure_sonnet.py` | 0 | 9 s | `e74dac9997fd` | 59,689 | 6,804 |
| `phase39_lambert_exploitation_sol.py` | 0 | 121 s | `b484442946b5` | 559,442 | 1,748,610 |
| `phase39_signed_lambert_sol.py` | 0 | 37 s | `0660f4702796` | 245,621 | 192,976 |
| `phase39_moment_logs_sol.py` | 0 | 1 s | `4c9423699fbc` | 2,593 | 42,553 |
| `phase39_frontier_escape_sonnet.py` | 0 | 27 s | `c967ce00f2b5` | 153 | 4,240,515 |
| `phase39_partitions_states_sol.py` | 0 | 4 s | `cd36398314b6` | 0 | 102,663 |
| `phase39_classical_general_sol.py` | 0 | 2 s | `9750688f07d8` | 0 | 44,240 |

Plain and trapped stdout are byte-identical in all eight rows. No float or complex value was produced by any checked operation.

### 1.2 Float-trap harness

The scripts' own AST audits do not all police the same thing (finding m2). To get runtime evidence of zero-float compliance, I installed an import hook that parses each `scripts/*.py` module, rewrites every `a / b`, `a ** b` and their augmented forms into a call that raises `AssertionError("FLOAT LEAK")` if the result is `float` or `complex`, and then runs the script as `__main__` via `runpy`. The mechanism, in outline:

```python
def chkdiv(a, b):
    r = a / b
    if isinstance(r, (float, complex)): raise AssertionError("FLOAT LEAK")
    return r
# ast.NodeTransformer: BinOp(Div|Pow) -> Call(__chkdiv__|__chkpow__, [l, r])
# importlib MetaPathFinder: any module found in scripts/ is compiled from the transformed AST
```

A static AST scan of the ten Phase 39 scripts found no float or complex literal and no `float(`/`eval`/`exec`. Its only true divisions are in `squarefree_closure_sonnet.py:74,79` (`fdiv`/`qdiv`, Fraction), `moment_logs_sol.py:31`, `frontier_escape_sonnet.py:69`, and the `phase39_ordinary_*` scripts (all on `Fraction` operands, as the trap confirms).

## 2. `GF-222` — critical squarefree `E*(2)`

**Identity and physical columns.** `Σ μ(n)²/(2ⁿ−1) = Σ_m 2^{ω(m)−m}` because `Σ_{d|m} μ(d)² = 2^{ω(m)}`. Each integer `m ≥ 1`, squarefree or not, contributes one unit at column `m − ω(m)`. So `A_j = #{m ≥ 1 : m − ω(m) = j}` over all `m`, as the Stage 0 fix states (`docs/registry/GF.toml:3255`; `notes/phase39/w1-critical-squarefree-sol.md:20` agrees). Confirmed.

**Replayed constants.** The final replay (`phase39_lambert_exploitation_sol.py`) prints exactly the registry values:

| Quantity | Registry (`GF.toml:3255`) | Replay |
|---|---|---|
| mixed floor, `H = 8080` | `0.000509922366` | `0.000509922366` |
| mixed floor, `H = 42620` | `0.043303009819` | `0.043303009819` |
| total transitions | `1.016049410 × 10⁻⁶` | `0.000001016049410` |
| `1 − D⁺(E*(2);2)` | `≥ 0.000019180188607` | `0.000019180188607` (scale 18) |
| each direction | `0.000000508024705` | halved, floored |
| `ε_W` at `W = 100,611,128` | `≤ 0.006497973595` | `≤ 0.006497973595` (426 trials) |
| `1 0^g 1`, `g < 2²²` | `0.000000328623259` | `0.000000328623259` |

Older Wave I replays give the secondary values: raw hole `46577/10⁹`, raw pile `191/10⁹` (registry says `> 190 × 10⁻⁹`, which is weaker and therefore safe), excess above 128 `≤ 22223/10⁹`, carry error `< 13/1000` at `W = 75,559,408`.

**Independent re-derivation of the multi-scale gap** (`w3-lambert-exploitation-sol.md` §2, `scripts/phase39_lambert_exploitation_sol.py:281-294`).

- *Run inequality.* A constant run of length `m` contributes `min(m, s−1)` mixed length-`s` starts, since the window starts among the last `min(m, s−1)` positions of its run. For `2 ≤ s ≤ H`, `min(m,s−1)/min(m,H−1) ≥ (s−1)/(H−1)` for every `m ≥ 1`. Hence `B_s = max_H δ_H·(s−1)/(H−1)`. The script also asserts this on all binary words up to length 8 (`check_arc_and_runs`).
- *Lift lemma.* For `J` consecutive hits in an arc of length `l < 1/4`, the quantities `2v_i − v_{i+1}` are integers in an interval of length `3l < 1`, so they share one value `a`. Then `v_i − a = 2^i(v_0 − a)` and `|v_0 − a| ≤ l/(2^{J−1} − 1)`. Every point of the lifted interval lies within `l/η` of `a`, `η = 1 − 2^{1−J}`. This is the same as the claim in the note. The Lean theorem `short_arc_binary_lifts` proves only the single-step bound `|u_i − a| ≤ l` and the first-digit rule, not the geometric amplification. The registry scope assigns the amplification to the paper proof, which is accurate.
- *Evaluation in exact rationals.* With `δ = 43303009819/10¹²`, `H = 42620`, `J = 32`: `17δ/42619 + η/2¹⁹ = 1.918018860759245 × 10⁻⁵`, which exceeds `19180188607/10¹⁵` by `5.9 × 10⁻¹⁶`. The minimizer of `g_s = min(1/J, B_s + η 2^{−s−1})` over `2 ≤ s ≤ 59`, taken over all four registered floors, is `s = 18`. Differences change sign at `s = 18` because `δ/(H−1) = 1.016 × 10⁻⁶` lies between `2⁻²⁰` and `2⁻¹⁹`. The factor against `13 × 10⁻¹²` is `1,475,399×`, as claimed.
- *Rounding.* `decimal(gap, 15)` floors (`upper=False`); `decimal(cost, 12, True)` ceils. The script's `assert gap >= exact_gap > F(19180188607, 10**15) > old_gap` holds.

**Carry recovery.** `carry_recovery` in Lean states `carry − V/B = if D < X then (X − D + B − 1)/B else 0`, the ceiling formula quoted in the registry. The replay selects `h + 32 ≤ 100611128` with the fourth-moment constant-word bound plus `2⁻³¹`, which dominates `2⁻ᵂ + 2^{H−W}` as the note requires. Zero-run family: `floor = transition/2 − constant/(2²² − H + 1)`, matching the long-run argument (each run of length `≥ L` hosts `≥ L − H + 1` starts of `0^H`).

**Not re-derived:** the falling-factorial/CRT moment comparisons that produce `0.000509922366`, `0.043303009819` and the 426-trial constant-word bound (Phase 37/38 inputs consumed through `critical.score_ledger`, `critical.fourth_moment_bound`). I verified their outputs and their wiring, not their internals.

Findings: **m1**, **m2** (§6).

## 3. `GF-224` — weighted signed Lambert

**Block floors, independent DP.** I wrote a separate two-state free-end borrow DP over all `2^ℓ` blocks (not the repository's code). Results:

| Weights | ℓ | Uniform expected cost / S | max block cost / S | Registry |
|---|---|---|---|---|
| `(1,2,3,4,4)` | 5 | `33/112` | `1/2` | `33/112` ✓ |
| `(1,1,2,2)` | 4 | `7/24` | `1/2` | `7/24` ✓ |
| `(1,1,2,2,2)` | 5 | `19/64` | `1/2` | `19/64` ✓ (Lean `weighted_block_floors`) |
| `(1,1,2,2,2,2)` | 6 | `49/160` | `1/2` | `49/160` ✓ |
| `(1,1,2,2,2,2,2)` | 7 | `119/384` | `1/2` | `119/384` ✓ |

**Direction of the inequality.** The block-floor theorem gives empirical mean of `c_w/S` ≤ arithmetic cost. Simple normality forces it to equal the floor. Hence a *floor strictly above the cost bound* contradicts normality: `33/112 = 0.2946428… > 0.294317477143` ✓. For base 16, `7/24 = 0.2916667 < 0.296352623731`, shortfall `0.004685957064…` (registry `0.004685957065`, rounded outward) ✓. TV bounds use `ΔE ≤ TV·(max − min) = TV/2`, so `TV ≥ 2·margin` ✓.

**Pile credit.** I patched `packed_piles` to return 0 and re-ran `radix_bounds()`. Both assertions for base 32 (`2·margin ≥ 650760001·10⁻¹²`, `cost ≤ 0.294317477143`) still pass. The registry's claim that base 32 does not depend on the `2⁻⁴⁷⁹` pile credit is **confirmed**.

**Finite sanity checks (finite measurements only, no theorem content).** For all sources `m ≤ 10⁶` of `E₊(8)`, `c_m = (1−a)τ(r)` for `m = 2ᵃr`: the phase-averaged normalized arithmetic cost is `0.293570`, `0.295607`, `0.298437`, `0.299148` for `(1,2,3,4,4)`, `(1,1,2,2)`, `(1,1,2,2,2,2)`, `(1,1,2,2,2,2,2)`. All lie *below* the certified upper bounds `0.294317`, `0.296353`, `0.299789`, `0.300487`, with slack `0.0007–0.0013`, as sound upper bounds must. The plain NAF density at `3 × 10⁶` sources is `0.30272 < 0.303438849652`. With the *actual* (not averaged) least-bit phases the finite costs differ by up to `0.01`; this is expected because phase equidistribution converges at rate roughly `1/log X`, and it is not evidence against the theorem. Halász application: restricted to fixed valuations at finitely many primes (including 2 and the primes of `ℓ`), the twist `z^{v₂(τ(n))}` has prime value `z`, and the divergence of `Σ(1 − Re(z χ(p) p^{−it}))/p` for every real `t` is argued correctly (`t = 0` via `p ≡ 1 mod Dℓ`; `t ≠ 0` via `|1 − u^d| ≤ d|1 − u|` and `ζ(σ + idt)` bounded above). Sound.

**Boundary scope.** The registry (`GF.toml:3282-3283`), `docs/benchmarks/arithmetic-families.toml` `BF-26` (`open_frontier`) and `README.md` agree: `E₊(2^k)` binary for `k ≥ 16` (open `1 ≤ k ≤ 15`), `E₊*(2^k)` for `k ≥ 15` (open `1 ≤ k ≤ 14`), `E₊(8)` in `2^ℓ` for `ℓ ≥ 5` (open `2 ≤ ℓ ≤ 4`), `E₊*(8)` for `ℓ ≥ 2`. The `k = 16` margin is `0.500169014 − 1/2 = 1.69014 × 10⁻⁴` ✓; enclosure `[0.197430484, 0.499830986]` is `1 − f₀⁻` ✓. Stretch-15 and stretch-14 upper one-frequencies `0.508107154440` and `0.508445581794` are exactly the replay output and still exceed `1/2`, so no claim is made there ✓.

Findings: **m3**, **m4**, **m5** (§6).

## 4. `GF-214` / `GF-215`, `GF-221`, `GF-225` / `GF-226`

### 4.1 `GF-214` / `GF-215`

- **Band-residue law** `pP_M ≡ P_h (mod p)`, `h = ⌊M/p⌋`: re-derived (Fermat gives `s_{jp} ≡ s_j`; `(−1)^{jp−1} = (−1)^{j−1}` for odd `p`; `p² > M` gives `v_p(n) ≤ 1`). Tail of exceptional primes dividing numerators of `P_h` is `o(M)`: for `h ≤ M^{1/3}` each band costs at most `log|num P_h| = O(h)`, for larger `h` the band has `≪ M/h²` log-weight; both sums are `O(M^{2/3})`.
- **Five-term identity.** `2 = (63/64)^{44}(15/16)^{−2}(35/32)²(7/8)^{−46}(9/8)^{−43}` holds exactly; `s₁ = 0`; `(−1)^{n−1}s_n > 0` for every `2 ≤ n ≤ 2999`. `α = Σ_{h ≥ 2} 1/(h(h+1)) = 1/2`, `κ = log₂ 8 = 3`, rate `α/κ = 1/6` nats/bit ✓. Finite check of `ln q/M`: `0.4175, 0.4945, 0.4835, 0.4817` at `M = 200, 400, 800, 1200`, consistent with `α = 1/2`.
- **`K = 1` S-unit identity** `ln 2 = −22 ln(3/4) − 19 ln(9/8) + 20 ln(27/32)`: product `= 2` exactly, `s₁ = 0`, later bands positive.
- **Minimal support** (`r + 1` nodes, `x_i = 2^{−i} − 1`, weights `(x_iQ'(x_i))⁻¹`): solved exactly for `r = 1..8`; `s_j = 0` for `j ≤ r`, `s_{r+1} ≠ 0`, normalizing constant `−Σ i w_i ≠ 0`, identity holds.
- **Growing-order family.** Built the linear system `Σ b_i G_j(t_i) = (−1/2)^j` exactly for `r = 1..8`: moments vanish, `s_{r+1} ≠ 0`, `D ≤ T_r = r!3^r 2^{(r+4)r(r+1)/2}`, `H ≤ rT_r`, greatest active index `i* = r`. The exponent bookkeeping is consistent: upper bound `M/r = N^{11/12}`, lower bound from the band `(M/(2L+1), M/L]` with `L ≍ r³` gives `N/r³ = N^{3/4}`, excluded-prime weight `O(r⁷) = O(N^{7/12}) ≪ N^{3/4}`, radix depth `KM ≈ (r/2)N = Θ(N^{13/12})`, height `O(r³)` bits ✓.
- **Clock distinction from `CC-01`/`CC-02`.** `CC-02`'s class is binary-exponent truncation on nodes `±2^{−k}`; `GF-214/215` use a common Taylor cutoff and the node `3/32` lies outside `CC-02`'s class. No conflict; see m7.

### 4.2 `GF-221` — verification of the primary-source statement

**Exact theorem as published** (Acta Arith. 129.2 (2007), PDF p. 3; arXiv `math/0612045v2`, identical numbering):

> **Theorem 1.5.** Let `A ⊆ G` and `H = stab(Σ(A))`. Then `|Σ(A)| ≥ |H| + (1/64)|A∖H|²`.
> **Theorem 1.6.** Let `a = (a₁,…,aₙ)` be a sequence of elements of `G` and `H = stab(Σ(a))`. Then `|Σ(a)| ≥ |H| + (1/64)|H|·Σ_{j∈ℕ}(ρ_j^H(a))²`, where `ρ_j^H(a)` is the number of nontrivial `H`-cosets containing at least `j` terms of `a`.

So the note's citation "Theorem 1.6" with constant `1/64` and trivial stabilizer is **correct**; "Theorem 1.5" is the set version, and the repository's earlier worry (`w2-synthesis-literature-sonnet.md:81`, "numbering must be checked") is resolved in favour of the note. No hypothesis beyond "finite abelian group" is used; the note's units, collision multiplicity and quotient arguments are its own.

**Re-derivation of Track I** (`w1-partitions-states-sol.md:126-145`).

- *Triple collision.* If `r_i ≡ r_{i+a} ≡ r_{i+c} (mod q)` with `0 < a < c < L`, then `t = ord_q(2)` divides `a(2^c − 1) − c(2^a − 1)`, which is positive (since `(2^x − 1)/x` is increasing) and `< L2^L`. With `t ≥ log₂(q+1)`, multiplicity `≤ 2` per `L`-slab whenever `L2^L < log₂(q+1)`. For `q > √d` and `2^{4L2^L} ≤ d`, `log₂(q+1) > ½ log₂ d ≥ 2L2^L` ✓.
- *Inequality chain.* `Σ_j ρ_j = J`, `ρ_j = 0` for `j > 2B`, Cauchy–Schwarz `Σρ_j² ≥ J²/(2B)`, so `|Σ| ≥ 1 + J²/(128B) ≥ 1 + BL²/512 ≥ 1 + d` with `J ≥ BL/2`, `B = ⌈512d/L²⌉`. This contradicts `|Σ| ≤ q − 1 < d`. Case `q ≤ √d` uses the generator argument with `J ≥ BL/2 ≥ 256d/L ≥ √d` ✓.
- *Slab counting.* Fewer than `4(s+1)B` of the first `6(s+1)B` slabs can be `< L/2`-available (each uses `> L/2` of at most `2(s+1)BL` excluded levels), leaving `≥ 2(s+1)B ≥ B` slabs ✓. `s ≤ i` since each stage consumes the least unused level ✓. `(i+1)d ≤ d2^i = n` ✓; `d < √n` branch gives exponent `O(√n log n)` ✓.

**Defect (Moderate, M1):** see §5.

### 4.3 `GF-225` / `GF-226`

- **`π²` plane.** `A = (16,−16,−8,−16,−4,−4,2,0)` at stride 8, radix 16, and the 3-row lift at `(L, b) = (24, 4096)`, give `π²` to 40 digits; the ladder `B = 36Li₂(1/2) − 36Li₂(1/4) − 12Li₂(1/8) + 6Li₂(1/64)` gives `π²`; `C_{2,24,4096}(E_d) = Li₂(2^{−d})` for `d ∈ {1,2,3,6}`; the `E_d` lifted vectors combine to `B`. Slot parity: `B` has support only on even slots; at a prime `p ∈ (12N, 24N]` the only multiple of `p` up to `24N` is `p` itself with odd slot, so `B` has no pole there. In `(6N, 12N]` the site `2p` has slot `2j₀` with `gcd(j₀, 12) = 1`, coefficient `144·2^{−j₀} ≠ 0`, order-two pole. So band contribution drops `24N → 12N` ✓.
- **Mixed-order BBP joint uniformity.** The ray construction (`p_i ≡ 1 mod 24`, fresh primes, least unused seeds) keeps `ℓ_{ij} = (r_ip_i^j − a_i)/L ∈ ℤ`. `m ≥ m_0` once all active slots appear is exactly what the proof uses; the Stage 0 text "finite approximants only, not the limiting constants" matches the note's own caveat (`w1-classical-general-sol.md:31`). Confirmed.
- **Threshold 13 (`GF-226`).** With `a_k = Σ_j 3^{−j}2^{−2k3^j}`, `3 ∤ k`, the exact ratio `a_k/R_k` (80-digit tails, `k < 400`) is `3.78, 12.616, 3.706, 12.600004, …` with maximum `12.616…` at `k = 2`. So `K = 13` fills `[0, KΣa_k]` and `K ≤ 12` leaves gaps at every `k ≡ 2 mod 3` ✓. `13·R_k ≥ (65/63)B^{−k} > a_k` uses `a_k ≤ B^{−k}(1 + ½B^{−2k})`; at `k = 2` the margin is `13 − 12.616`, comfortable.
- **Two-prime NN cells.** `f_w = (1−ζ_N)b^{−|w|} + ζ_Nν[w] + o(1)`; the reduced denominator in a both-active cell is `O(N²)`, within the fixed-support estimate's `H^d` hypothesis. The exclusion of equal interior dimensions follows from the Fourier-uniqueness argument `f̂(h)/(1 + 2πi h·ω)` ⇒ `f` constant ⇒ indicator. Read through; no gap found. `N^{o(1)}` seed sparsity and bounded weights are used exactly where stated.
- **Cap-two individual windows.** `M·D_T(M) ≥ min(M, L − q + 1) − Mb^{−q}` with `q = ⌊log_b M⌋ + 1` gives `L − ⌊log_b M⌋ − 1 ≥ (1/2 − θ)log_b T − O(…)` for `L ≤ M ≤ T^θ` ✓. The dependence on `GF-179`/`GF-126` (Li oscillatory estimate) is correctly labelled External input; see m10.
- **Exponential Padé / Newton.** Recomputed: `Q_{n+1} = 2(2n+1)Q_n + x²Q_{n−1}` and `P_nQ_{n−1} − P_{n−1}Q_n = 2(−1)^{n−1}x^{2n−1}` for `x ∈ {1,−1,2,3,−5}`, `n ≤ 14`; gcd `2ⁿ(1 + 1_{n≡1 (3)})` at `x = 2` for `n < 40`; prime reflection `Q_n(x) ≡ (−x)^{n−s}Q_s(x) (mod p)`: **0 mismatches in 9044 cases** (`p < 60`, 7 values of `x`, `n < 3p`). Plastic Newton `(A, C) = (2a³ + c³, c(3a² − c²))` from `31/23`: gcd alternates `1, 2, 1, 2, …`, `23 | c` persists, denominator bit-lengths `16, 49, 147, 442, 1328, 3984` (growth `≈ ×3`) ✓.
- **Ghidelli.** Theorem 1.1 of arXiv `1910.05070` reads: gaps of length `K` below `N` for `K < κ_F √(log N)/(log log N)²`. The repository's "≫" reading is correct (the arXiv abstract's `O(·)` is a typographical slip); see m9.

## 5. Moderate findings

### M1 — `GF-221`: the effective range of the improvement is not disclosed

*Where:* `docs/registry/GF.toml:3243` (scope: "the asymptotic triple-collision regime activates at `d ≥ 2⁹⁶`"), `:3238`/`:3242` ("exponentially improving the GF-204 upper bound"); `docs/results.md` (mirror); `notes/phase39/w1-partitions-states-sol.md:130,141,143`.

*Defect:* The theorem `M_N ≤ 2^{O(N/log log N)}` is correct as an asymptotic statement. But the proof's explicit constants make the large-`d` branch *worse* than the fallback generator argument (largest level `≤ (s+1)d − 1`) until `L(d)` is very large. The large-`d` group closes below level `6(s+1)BL ≈ 3072(s+1)d/L`. It beats `(s+1)d − 1` only when `3072/L < 1`, i.e. `L ≥ 3073`. `L(d)` is the largest `L` with `2^{4L2^L} ≤ d`, so this needs `d ≥ 2^{4·3073·2^{3073}} ≈ 2^{2^{3086.6}}`. The sentence "activates at `d ≥ 2⁹⁶`" is the threshold `L = 3` where the collision estimate first becomes non-vacuous (`2^{4·3·2³} = 2⁹⁶`), not where the bound improves anything. A reader will take `2⁹⁶` as the start of the improvement.

*Repair:* In `scope`, replace the `2⁹⁶` clause by: "The triple-collision estimate is non-vacuous from `d ≥ 2⁹⁶` (`L = 3`), but with the constants of the proof (`B = ⌈512d/L²⌉`, closing level `< 6(s+1)BL`) the large-`d` branch improves on the elementary `(s+1)d − 1` bound only for `L(d) > 3072`, i.e. `d > 2^{2^{3086}}`. The statement is an asymptotic existence result; it gives no improvement of GF-204 at any computationally reachable `N`." Add the same clause to `w1-partitions-states-sol.md` after line 143.

### M2 — `docs/principal-results.md:7`: stale frontier (no Phase 39)

*Defect:* the page that "holds the full statements of the principal results" carries a frontier paragraph ending at Phase 38: `k ≥ 17` for `E₊(2^k)`, `E₊(8)` in `ℓ ≥ 8`, `D⁺(E(4);2) ≤ 0.878996330` (`E(8) ≤ 0.821966245`, `E(16) ≤ 0.805660805`), `D⁺(E*(2);2) ≤ 1 − 13 × 10⁻¹²`. `grep` finds no `Phase 39`, `GF-22x` or `GF-21x` anywhere in the file. All four bounds were strengthened by `GF-224`, `GF-223`, `GF-222` (now `k ≥ 16`, `ℓ ≥ 5`, `0.873994321739`, `0.815653691167`, `0.797102919214`, `1 − 0.000019180188607`). `README.md` is current; this page is not. `AGENTS.md` requires the prose survey to be updated when a result strengthens a published conclusion.

*Repair:* append a Phase 39 sentence after the Phase 38 one (same style), citing `GF-222`, `GF-223`, `GF-224` with their exact constants and `(results.md#gf-222)` links, then run `python3 scripts/portal.py build` and `check`.

### M3 — `docs/open-problems.md:16`: understated "strongest partial results"

*Defect:* the Lambert bullet gives "Ordinary `E(4)` has upper binary discrepancy `≤ 9724401/10240000`" (`≈ 0.9497`) and "Signed `E₊(8)` … simply nonnormal in radix 256". Current statements are `D⁺(E(4);2) ≤ 0.873994321739` (`GF-223`), `E(16) < 0.80`, and `E₊(8)` simply nonnormal in every `2^ℓ`, `ℓ ≥ 5` (`GF-224`), with binary `E₊(2^k)` for `k ≥ 16`. The open-problems page defines itself as listing "the strongest partial results and where they stop"; here it stops earlier than the proved frontier, and omits the sharper still-open statements (`D⁺(E(8);2) < 0.80`, `D⁺(E(4);2) < 0.85`, `E₊(8)` in bases 4, 8, 16).

*Repair:* rewrite the bullet from `BF-26`'s `open_frontier` (`docs/benchmarks/arithmetic-families.toml:505`), which is correct.

## 6. Minor findings

| # | Where | Defect | Repair |
|---|---|---|---|
| m1 | `scripts/phase39_lambert_exploitation_sol.py:117-119`; `scripts/phase39_signed_lambert_sol.py:72-73`; `notes/phase39/w3-lambert-exploitation-sol.md:25`; `w1-signed-lambert-sol.md:61-63`; `GF.toml:3282` | Decimals are rounded outward independently: cost ceiled, margin/TV floored from the exact rational. Re-deriving from the displayed decimals does not reproduce the printed derived quantity: base 32, `33/112 − 0.294317477143 = 0.000325379999857` (printed `0.000325380000`) and `2×` that `= 0.0006507599997` (printed TV `0.000650760001`); base 128, `2(119/384 − 0.300487124) = 0.0188174186667` (printed `0.018817419`). The printed values are valid because the script uses the exact margin (and the base-32 assertion `2·margin ≥ 650760001·10⁻¹²` holds with the pile credit set to 0), but a reader replaying by hand gets a small apparent violation. | Add one sentence to the note and registry: "decimal costs are ceilings of the exact budget; margins and TV bounds are floors of exact rationals, not differences of the printed decimals." Optionally print the exact margin rational. |
| m2 | `scripts/phase39_lambert_exploitation_sol.py:555-575` (esp. `:571-572`) | The "zero-float" AST audit checks float literals/constructors in all transitive local modules but forbids `/` only in the script's own file. Eight transitive modules contain 186 `/` operators (`phase36_eplus_asymmetry` 47, `phase38_lambert_exploitation_sol` 34, `phase37_signed_descent_sol` 26, `phase38_lambert_closure_sol` 26, `phase39_ordinary_lambert_sol` 23, `phase36_lambert_ordinary_sol` 16, `phase36_w2_lambert_discrepancy` 7, `phase37_ordinary_squarefree_sol` 7). An `int / int` there would produce a float silently. The Sonnet-authored scripts police `/` with `qdiv`/`fdiv`; the Sol-authored ones do not. This audit's runtime trap (§1.2) found no float over 559,442 divisions and 1,748,610 powers, so the claim holds, but nothing in-repo enforces it. | Add an optional `--trap-float` mode (§1.2 mechanism) to `scripts/verify.sh`, or extend `audit_zero_float` to run the replay under `__chkdiv__`. |
| m3 | `GF.toml:3283` | "binary simple nonnormality for `E₊(2^k)` at `k ≥ 16` and `E₊*(2^k)` at `k ≥ 15` (GF-209)": the `(GF-209)` tag reads as covering `k ≥ 16`, but `GF-209` proves `k ≥ 17` (ordinary) and `k ≥ 15` (squarefree). The `k ≥ 16` result is `GF-224`'s own. | "`k ≥ 16` (GF-224, improving GF-209's `k ≥ 17`) and `E₊*(2^k)` at `k ≥ 15` (GF-209)". |
| m4 | `GF.toml:3079` (title) and `GF.toml` `GF-209` scope | `GF-209`'s title and open list (`E₊(8)` in `2 ≤ ℓ ≤ 7` open; `k ≥ 17`) are not annotated as partly superseded by `GF-224` (`ℓ ≥ 5`, `k ≥ 16`). `related` links exist only from `GF-224`. | Add "(strengthened in Phase 39: `GF-224`)" to `GF-209`'s scope, or a `superseded_in_part_by` note if the schema allows. |
| m5 | `notes/phase39/w1-signed-lambert-sol.md:65` | "Bases 4, 8, 16 and 32 remain open here." is correct for Wave I but base 32 is closed in Wave III (`w3-lambert-exploitation-sol.md` §1). The registry lists both notes as proof for `GF-224`. | Add "(base 32 is closed in `w3-lambert-exploitation-sol.md` §1)". |
| m6 | `docs/registry/GF.toml:3245` | "built on Theorem 1.5 for sets" misdescribes the paper's logical order: the paper proves 1.5 for `H = {0}`, deduces 1.6, and then 1.5 *from* 1.6 ("easily seen to be equivalent"). Numbering and constant are right. | "Theorem 1.6 (subsequence-sum bound `|Σ(a)| ≥ |H| + (1/64)|H|Σ_jρ_j^H(a)²`, equivalent to Theorem 1.5 for sets), Acta Arith. 129 (2007) 187–195, p. 3." |
| m7 | `docs/registry/GF.toml:3163-3164`; `docs/benchmarks/classical-constants.toml:245` (`BC-09`); `papers/CANDIDATES.md:58` | `GF-215` describes "sublinear odd denominator" as escaping "fixed-parameter `GF-60`/`GF-72` linear rates". `GF-72` D2 already gave an adaptive family with `log q_N^{sh} = O(N/log N)`, and `w1-moment-logs-sol.md:479-482` says the growing family "does not strengthen that combined-cost result". The caveat is in the note, not the registry. `BC-09` says "rate 1/2 is optimal among finite dyadic logarithm identities (CC-02)" without noting that `CC-02` is binary-exponent truncation on nodes `±2^{−k}` while `GF-214/215` use a common Taylor cutoff (`GF-215`'s `3/32` node is outside `CC-02`'s class). | Add to `GF-215` scope: "Does not improve GF-72 D2's adaptive combined cost; the sublinear odd cost is traded for superlinear radix depth." Add to `BC-09` notes: "(common-cutoff dyadic identities of `GF-214/215` are outside this class)". |
| m8 | `papers/CANDIDATES.md:33`, `:36` | Phase 37 snapshot bullets read "now holds for every `k ≥ 20`" and "`D⁺(E(4);2) ≤ 0.9` remains open"; the same list later reports `GF-210`, `GF-209`, `GF-224`, `GF-223`. The section is dated, but the present-tense phrasing contradicts later bullets on the same page. | Prefix with "(as of Phase 37)". |
| m9 | `notes/phase39/w1-classical-general-sol.md:255`; `GF.toml:3311` | Ghidelli is cited generically; the arXiv abstract writes `O(√log N/(log log N)²)` for gap size. The correct statement is Theorem 1.1 (`K < κ_F√(log N)/(log log N)²`, i.e. a lower bound on the gap, as the note uses it). | Cite "Ghidelli, Theorem 1.1". |
| m10 | `w1-classical-general-sol.md:228` vs `GF.toml:3309` | The note says the "numerical onset remains **Conditional** on the GF-179 calibration"; the registry scope labels the individual-window bound "Paper proof … External input" without repeating the conditional onset. | Add the one-line conditional-onset clause to `GF-226` scope. |
| m11 | `w1-classical-general-sol.md:259`; `GF.toml:3308` ("caps direct CRT blocks at length 2") | The phrase is terse. Locally representable residues mod 9 are `{0,1,2,3,6,7,8}`, so *consecutive representable* blocks can have length 7; the length-2 cap applies to *consecutive integers forced non-representable by a local obstruction* (residues 4, 5). | Rephrase: "local obstructions force non-supported blocks of length at most 2 (m ≡ 4, 5 mod 9)". |

## 7. §3.7 — attributions and benchmark frontier

- **Primary records confirmed.** Campbell `2605.24160` (*On the binary digits of the Erdős–Borwein constant*, 22 May 2026, "submitted for publication", solves Crandall's `11` problem, AI-assisted) ✓ as cited in `papers/CANDIDATES.md`. Manai `2508.09319` ✓. Bergelson–Downarowicz `2506.12929` ✓. Broadhurst `math/9803067` ✓. Ghidelli `1910.05070` ✓ (see m9). Cullinan–Scheel `2007.01329` studies Galois groups of Padé approximants to `exp`; it does not pre-empt the mod-`p` reflection or gcd laws of `GF-225`. Tao–Teräväinen `2512.01739` ✓ (cited as unrefereed). Selberg–Delange link `2010.12929` is de la Bretèche–Tenenbaum ✓.
- **Mira Cult attribution.** `notes/phase33/mira-audit.md:3` credits the ordinary fixed-word theorem to Mira Cult (pinned commit `1498319`, unrefereed) and keeps the signed embedding as the repository's own deduction; the Campbell `11`-infinitely-often citation is a strictly weaker statement and is used as such. Consistent.
- **Benchmarks.** `BF-26` (`docs/benchmarks/arithmetic-families.toml:500-505`) registers `GF-209/210/222/223/224`, recounts Phases 36–39 correctly, and its `open_frontier` matches `GF-224`'s boundary exactly. `GF-214/215/221/225` appear in no benchmark file, consistent with `GF-225`'s "changes no benchmark status in BC-01–BC-50"; the roster itself is untouched by the Stage 0 diff. Stale text is therefore *outside* the benchmark files: M2, M3, m8.
- **Stage 0 §3.1–§3.7 fixes** (commit `9ca1247`): the `A_j` (all `m`) clarification, the good-prime vs full odd-denominator wording, the `m ≥ m_0` / finite-approximant clause, the `Theorem 1.6` citation and the boundary-scope sentence are all correct as written; `docs/results.md` mirrors the registry for each (six distinctive substrings checked in both files).

## 8. What this audit did not do

- No `lake build`, `leanchecker` or `Audit.lean` (Hail only); Lean statements were read, not re-checked.
- Phase 36–38 inputs (Gaussian falling-moment/CRT comparisons, stick-breaking displacement law, NAF majorants, `local_popcounts`) were consumed through the replays and sanity-checked numerically, not re-derived.
- The Halász application and the Fourier-uniqueness and entropy arguments for `GF-226` were read and checked structurally; I did not re-prove Halász's theorem or the aligned-block-entropy characterization of finite-state dimension (External inputs).
- `GF-223` and the `phase39_ordinary_stationary_sonnet.py` replay were out of scope.
- Finite measurements in this note (NAF density, finite costs, finite `ln q/M`) are finite measurements only. They bound nothing asymptotically.

**Cross-provider AI review is not independent human peer review.**

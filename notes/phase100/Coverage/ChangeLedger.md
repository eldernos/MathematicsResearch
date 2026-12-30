# Phase 100 · Historical `lean+paper` Two-Reader Change Ledger (`97`-Row Remainder Closure & `24`-Row Drift Audit)

- **Scope:** Final two-reader evidence-label, statement, metadata, blurb, and benchmark-evidence reconciliation for Phase 100 Track E across all **`97`** remaining pre-Phase-93 `lean+paper` records, pinned to opening baseline `e974bf7a27416ba63e4e3ad98462f9352af0c045` (registry TOML bytes identical to Track E start `8ccef6cb2e3bac7db352b9fa5b288b7d00f14815`).
- **Tracked TOMLs untouched in Track E:** Zero files in `docs/registry/*.toml`, `docs/benchmarks/*.toml`, or `docs/atlas/*.toml` were modified in Track E. Every instruction below is mechanically verified against opening baseline `e974bf7a27416ba63e4e3ad98462f9352af0c045` for clean application by Integration (`I`).
- **Preservation rule:** Zero permanent identifiers are added, deleted, replaced, or renumbered. Every downgrade from `lean+paper` to `paper` **preserves `100%` of existing `lean = [...]` declaration links and `proof = [...]` links verbatim**. Zero mathematical benchmark statuses change across `BC-01`…`BC-50`, `BF-01`…`BF-27`, `EOP-01`…`EOP-15`, or `OB-01`…`OB-28`. Zero mathematical defects from these `97` rows affect any of the `20` posted public preprints.
- **Epistemic boundary:** Cross-model statement audits and Lean 4 kernel checking are **not** independent human peer review. Finite certificates verify only their stated finite predicates.

---

## 1. Opening `1,026`-Record Baseline, `121 = 24 + 97` Partition, and Net Status Delta

Opening registry state at `e974bf7a27416ba63e4e3ad98462f9352af0c045`: **`1,026`** registered results (`183` `lean`, `121` `lean+paper`, `699` `paper`, `23` `computation`). The `121` opening `lean+paper` rows partition cleanly into the **`24`** records retained in Phase 99 ([`notes/phase99/Coverage/ChangeLedger.md`](../../phase99/Coverage/ChangeLedger.md)) and the **`97`** pre-Phase-93 records audited here (`0` unassessed).

| Final Adjudicated Disposition | Count (`97`) | Prior Status | Final Status | Integration (`I`) Action |
| --- | ---: | :---: | :---: | --- |
| `retain` | `7` | `lean+paper` | `lean+paper` | Keep `status = "lean+paper"` unchanged (`CC-24`, `DS-07`, `GF-112`, `GF-140`, `GF-442`, `GF-449`, `GF-581`). |
| `retain_with_wording_repair` | `2` | `lean+paper` | `lean+paper` | Keep `status = "lean+paper"` on `CC-35` and `GF-199`; add `CC-35` `input_sources = ["cult-claim-0002"]` and apply the exact `statement` repairs in §3.1. |
| `downgrade_to_paper` | `55` | `lean+paper` | `paper` | Change `status = "lean+paper"` → `"paper"`, preserving all `lean = [...]` links verbatim. Of these `55`, `20` also receive a surgical `scope` opening-label alignment in §3.6 (`GF-476` already carries a wording repair and is counted in `downgrade_with_wording_repair`). |
| `downgrade_with_wording_repair` | `33` | `lean+paper` | `paper` | Change `status = "lean+paper"` → `"paper"` (preserving all `lean = [...]` links) and apply exact surgical `statement` / `scope` / `blurb` / `input_sources` repairs (§§3.2–3.4) plus companion `BA-249` and per-barrier atlas edits (§3.5). |
| `hold` | `0` | — | — | None (`CC-35` and `GF-490` first-pass holds resolved by §§3.1–3.2). |
| `unassessed` | **`0`** | — | — | Queue closed (`97 / 97` two-reader audited; `225 / 225` historical `lean+paper` records reconciled across Phases 99–100). |

**Net repository-wide registry effect under Integration (`I`) (prior to new Phase 100 registrations):**
- `lean`: `183` → `183` (`0`)
- `lean+paper`: `121` → **`33`** (`-88`: `24` Phase 99 retained + `9` Phase 100 retained: `7` `retain` + `2` `retain_with_wording_repair`)
- `paper`: `699` → **`787`** (`+88`)
- `computation`: `23` → `23` (`0`)
- **Baseline `portal.py check` warnings resolved:** `7` of the `8` opening `check_registry` warnings (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559`: `lean+paper without inputs`) are eliminated automatically when those `7` records move to `status = "paper"`. (The 8th opening warning, `GF-526` `principal = true` main declaration `NormalityChecker.Phase60Bridges.companion_floor_carry` not listed in `Audit.lean`, should be cleared by importing/auditing `Phase60Bridges` in `Audit.lean` during Track I `lean_units.py sync`.)
- **Blurb verification for Track I:** Exactly **`3`** blurbs change (`GF-50`, `GF-82`, `GF-103`, all required by `scripts/reader_schema.py` status/provisional rules; §3.3). Compare the integrated registry against the approved projection of this ledger, then verify those three edited blurbs directly with `reader_schema.blurb_problems` (status `paper`; `GF-50` provisional). Do not pass `--allow` to `reader_schema.py fingerprint --check`: that digest excludes blurbs and rejects status changes even for allowed IDs.

---

## 2. Adjudication of All `9` `retain` vs. `downgrade_to_paper` Disagreements

Every row where one reader voted `retain` and the other voted `downgrade_to_paper` was re-read from primary sources (`docs/registry/*.toml`, `NormalityChecker/*.lean`, and `notes/**`) under [`docs/registry/SCHEMA.md`](../../../docs/registry/SCHEMA.md)'s whole-statement short-deduction rule. All **`9`** resolve to **`paper`** (preserving every Lean link verbatim; `GF-82`, `GF-103` and `GF-589` are tallied in `downgrade_with_wording_repair` due to mandatory blurb or statement repairs):

| ID | Reader A | Reader B | Final Disposition | Final Status | Lean Links Kept | Adjudication Basis (Primary Source Inspection) |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| `AC-10` | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | `1` (`NormalityChecker/ModelCounting.lean:14`) | ModelCounting.lean (39 lines) proves only the abstract finite word count few_symbol_words; radix orbits, rational models, AC-01 schedules, and Borel-Cantelli measure proof sit on paper (notes/finite-support-discrepancy.md:38 labels it Paper result). |
| `CC-14` | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `paper` | `4` (`NormalityChecker/GaussianLogarithmCharacters.lean:213`) | GaussianLogarithmCharacters.lean proves only the upper rate limsup <= 5/12 (eventually_below); the printed limit equality lim (log q_N)/N = 5/12 and O(1/(N+1)) error require the Frobenius Z[i]/(p) congruence, short-sum positivity S_5(x) > 0, and O(N^{2/3}) cancellation bound + PNT on paper. |
| `GF-82` | `downgrade_to_paper` | `retain` | `downgrade_with_wording_repair` | `paper` | `1` (`NormalityChecker/PellOstrowskiOrbit.lean:1259`) | Cites only GF-68's sqrtTwo_discrepancy_iff_ground_density; zero Phase 29 Lean declarations define jump heights H_r, excursion lengths L_r, or clipped fractions, and Theorems B4.1-B4.2 are paper proofs. Mandatory blurb fix removes 'checked in Lean' under status = 'paper'. |
| `GF-93` | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | `1` (`NormalityChecker/ConstraintSynthesis.lean:1079`) | Cites only GF-77's abstract liminf_wordFreq_1111_ge_of_nafDensityLE; GF-36's paper popcount bound C <= 1.339116, the n = 64u odd-squarefree 1/(16 pi^2) sieve NAF saving, and nondyadic reflection 1 - E(2^k) are proved on paper. |
| `GF-103` | `retain` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | `3` (`NormalityChecker/GuardedTranslations.lean:160`) | GuardedTranslations.lean proves only finite same-start guarded word-count bounds; the weak-* joining entropy theorem h(mu) + h(nu) >= log b (§2 Thm 2, explicitly paper proof) and paper inputs GF-36/GF-107 supply the arithmetic lower bounds. Mandatory blurb fix + input_sources = []. |
| `GF-132` | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | `1` (`NormalityChecker/LambertTransitionWindows.lean:656`) | Shares only the 20-line N-carry helper grouped_arrivals_add_digits_le_raw_add_carry with GF-116/GF-117 (both downgraded in Phase 99); the F_{b,k} Lambert identity, arrival/carry asymptotics, paper GF-117 input, and (b-1)b^{s-1} discrepancy bound sit on paper. |
| `GF-160` | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `paper` | `4` (`NormalityChecker/Phase35Resonance.lean:107`) | Phase35Resonance.lean counts only integer indices Z(N) in [3*7^k, 7*7^k); the positive-tail zero-run argument on U, CR-04 partial-cell Fourier transfer, full [2/9, 2/3] accumulation interval, and paper GF-110 dimensions 1/3 and 7/9 sit on paper. |
| `GF-451` | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `paper` | `7` (`NormalityChecker/LambertDivisibilitySpectrum.lean:1648`) | notes/phase48/w1-b2-lambert-constructions-sol.md (labelled Paper proof) proves D_{r+1} = D_r/gcd(D_r, M_r) and stabilization D_* (Prop. B2.4), two of the four infinite families (two-block cycles and 8B->B stems) + strict novelty over D2.3, and the prescribed-cycle periodicity test (Thm B2.3) outside Lean. |
| `GF-589` | `downgrade_to_paper` | `retain` | `downgrade_with_wording_repair` | `paper` | `8` (`NormalityChecker/Phase78Multipliers.lean:63`) | Phase78Multipliers.lean proves C1-C2 and C3's upper bound, whereas the statement also asserts C3's infinite factorial-gap sharpness construction sum_{j>=3} b^{-j!} and C4's complex-analytic automaton adjugate growth bound O_{b,F}((1 + log M)^{s-1} M^{log_b rho}) on paper. The opening statement also counts multipliers m whose own base-b expansion avoids the words; the proof tests fractional digits of mx, so a wording repair specifies mx, confines E = 0 to avoidance of a single binary digit, and records that the empty list gives E = M. |

---

## 3. Exact Verbatim Surgical Repairs (`35` wording-repair rows + `20` scope-label alignments + atlas companions)

Every `Before` string below has been verified for unique exact substring match against the opening TOML files at `e974bf7a27416ba63e4e3ad98462f9352af0c045`, and every `After` record has been validated in memory against `scripts/portal.py` and `scripts/reader_schema.py` with zero errors. The four-way disposition counts are `7` `retain`, `2` `retain_with_wording_repair`, `55` `downgrade_to_paper` and `33` `downgrade_with_wording_repair`. Separately, `20` of the `55` plain downgrades receive a `scope` opening-label alignment in §3.6; `GF-476` is already in `downgrade_with_wording_repair` and receives its scope-label alignment inside §3.4.

### 3.1 `retain_with_wording_repair` (`2` Rows — Keep `status = "lean+paper"`)

#### `CC-35` (`docs/registry/CC.toml:940`, Reader A `narrow_wording` / Reader B `hold` → `retain_with_wording_repair`, `status = "lean+paper"`)
- **Why `lean+paper` is retained:** `NormalityChecker.FredholmOrbit.fredholm_radial_deficit` (`NormalityChecker/FredholmOrbit.lean:136`) has error at most `2` at each endpoint. Each `01` contributes at least one unit of escape, and subtraction gives `cH − 4` on `[N, N+H)`. Per [`docs/registry/SCHEMA.md`](../../../docs/registry/SCHEMA.md) (*External sources*, matching Phase 99 `GF-131`), resting on an unrefereed source in `input_sources` marks the entry provisional (`†`) without changing its `status` label. Keep the result provisional and conditional for fixed `7/12 < a ≤ 1` and `N^a ≤ H ≤ N`.
- **Metadata addition:** Add `input_sources = ["cult-claim-0002"]` immediately after `inputs`.
- **`statement` exact replacement:**
  - **Before:**
    ```text
    For each exponent above 7/12 and at most one, the radial deficit of the Erdős–Borwein constant increases by at least a positive constant times the window length minus four on every sufficiently late window in Mira Cult’s theorem.
    ```
  - **After:**
    ```text
    Conditional on Mira Cult’s unrefereed positive-word-density claim for the Erdős–Borwein constant (`cult-claim-0002`), for each fixed exponent *a* with 7/12 < *a* ≤ 1 there exists *c*(*a*, 01) > 0 such that the radial deficit increases by at least *c*(*a*, 01) *H* − 4 across every sufficiently late window [*N*, *N* + *H*) with *N*<sup>*a*</sup> ≤ *H* ≤ *N*.
    ```
- *(Existing `blurb` already begins `"Assuming Mira Cult’s unverified word counts..."` and passes `reader_schema.py` with `provisional = True` unchanged.)*

#### `GF-199` (`docs/registry/GF.toml:3710`, Reader A `retain` / Reader B `retain` → `retain_with_wording_repair`, `status = "lean+paper"`)
- **Why `lean+paper` is retained:** `RepresentationSynthesis` proves packing, unique maximal valuation, normal power-cut differences and discrepancy separation. With the statement repairs below, use CR-07 and apply sign invariance and strong-dimension subadditivity to the normal difference.
- **`statement` exact replacement:**
  - **Before:**
    ```text
    In any family of decompositions x = y_i + z_i whose heads have pairwise separation Δ(y_i − y_j) ≥ γ, distinct tails satisfy Δ(z_i) + Δ(z_j) ≥ γ, so at most one index has Δ(z_i) < γ/2. For the CR-07 decomposition ln 2 = Σ_{3∤m} T_m with ordered partial sums F_K, every block F_{K'} − F_K whose index set {m ∈ (K, K'] : 3∤m} has a unique index of maximal 2-adic valuation (in particular every power-of-two pair K = 2^i < K' = 2^j) has nonvanishing cyclotomic resonance phases of exact 2-adic valuation −j and is therefore binary normal. Consequently the nested tails z_j = ln 2 − F_{2^j} have pairwise asymptotic discrepancy distance and strong finite-state dimension sum at least 1, at most one j satisfies Dim_FS(z_j) < 1/2 (or ρ₂(z_j, 0) < 1/2), and liminf_j Dim_FS(z_j) ≥ 1/2 (obstructing any sequence of distinct tails with cost → 0, while leaving open the possibility of a single exceptional zero-cost tail, which paired with its normal head would already imply normality).
    ```
  - **After:**
    ```text
    Assume the cost Δ is sign-symmetric (Δ(−x) = Δ(x)) and subadditive (Δ(x + y) ≤ Δ(x) + Δ(y)). In any family of decompositions x = y_i + z_i whose heads have pairwise separation Δ(y_i − y_j) ≥ γ, distinct tails satisfy Δ(z_i) + Δ(z_j) ≥ γ, so at most one index has Δ(z_i) < γ/2. For the CR-07 decomposition ln 2 = Σ_{3∤m} T_m with ordered partial sums F_K, define j as the maximal 2-adic valuation of the indices in a block {m ∈ (K, K'] : 3∤m}; for a power-of-two pair K = 2^i < K' = 2^j this j is the upper cutoff exponent. Every such block with a unique index of maximal 2-adic valuation (in particular every power-of-two pair) has nonvanishing cyclotomic resonance phases of exact 2-adic valuation −j and is therefore binary normal. Consequently the nested tails z_j = ln 2 − F_{2^j} have pairwise asymptotic discrepancy distance at least 1, and independently the strong finite-state dimensions of any two distinct nested tails sum to at least 1. The two at-most-one conclusions are separate: at most one j satisfies Dim_FS(z_j) < 1/2, and at most one j satisfies ρ₂(z_j, 0) < 1/2. The dimension-sum bound does not assert that each tail has dimension one. Also liminf_j Dim_FS(z_j) ≥ 1/2 (obstructing any sequence of distinct tails with cost → 0, while leaving open the possibility of a single exceptional zero-cost tail, which paired with its normal head would already imply normality).
    ```

### 3.2 High-Priority Mathematical, Formula, and Scope Repairs on Downgraded Rows (`status = "paper"`, Preserve All Lean Links)

#### `GF-490` (`docs/registry/GF.toml:8974`, Reader A `hold` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `5` Lean link(s) at `NormalityChecker/Phase54ArithmeticCertificates.lean:817`)
- **Basis:** Correct reversed prime-vs-composite cofactor statement in (3) (at most two square survivors below positive width iff odd q > 1 is prime; three persist iff odd q > 1 is composite, matching w1-pi-linked-bbp-astra.md §2 eq. (5) + companion BA-249 repair), define H_3(N; x) in (2), and align scope prose.
- **`statement` edit 1:**
  - **Before:**
    ```text
    **max(*H*₃(*N*; π), *H*₃(*N*; 9π)) ≥ (log *N*)/(8 log(711/100)) − *O*<sub>π</sub>(1)**.
    ```
  - **After:**
    ```text
    **max(*H*₃(*N*; π), *H*₃(*N*; 9π)) ≥ (log *N*)/(8 log(711/100)) − *O*<sub>π</sub>(1)**, where *H*₃(*N*; *x*) is the third-largest of the four base-4 digit counts in the first *N* places.
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    while a three-survivor BBP pattern persists for cofactor *q* if and only if *q* is prime (`BA-249`);
    ```
  - **After:**
    ```text
    while among odd cofactors *q* > 1 there exists a positive uniform square-enclosure width excluding a third square-test survivor (leaving at most two passing labels, i.e., at most one nonzero survivor) if and only if *q* is prime — equivalently, three square-test survivors persist to arbitrarily small positive width if and only if odd *q* > 1 is composite (`BA-249`);
    ```
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof with exact zero-float finite certificate
    ```
  - **After:**
    ```text
    Written paper proof with kernel-verified Lean 4 universal (*x*, 9*x*) disjunction core and exact zero-float finite certificate
    ```

#### `GF-18` (`docs/registry/GF.toml:363`, Reader A `narrow_wording` / Reader B `narrow_wording` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `6` Lean link(s) at `NormalityChecker/ClassicalBarriers.lean:58`)
- **Basis:** Repair overloaded 1/(2k) wording in Sentence 3 to the actual two-piece complementary cover S(tau_{r,2^t}; N) + S(a_{t,r}; N) >= N. For every N some piece of an s-piece cover has at least N/s hits. Clarify unrefereed conditional comparison to cult-claim-0002, and add input_sources = [].
- **Metadata addition:** Set `input_sources = []`.
- **`statement` edit 1:**
  - **Before:**
    ```text
    On divisor sums of periodic weights, complementary congruence coverage forces support density at least 1/(2k) whenever a combination has nonzero weight on a full complementary cover, structurally blocking additive K_b-cancellation routes to the Erdős–Borwein constant E, E_odd, and odd-order character sums.
    ```
  - **After:**
    ```text
    On dyadic divisor-sum decompositions, the two-piece complementary cover S(τ_{r,2^t}; N) + S(a_{t,r}; N) ≥ N (for every integer t ≥ 1 and odd residue r mod 2^t) forces at least one of the two complementary pieces to have raw support count ≥ N/2. For any s-piece complementary cover, for every N some piece has at least N/s hits. This structurally blocks raw-support additive K_b-cancellation routes to the Erdős–Borwein constant E, E_odd, and odd-order character sums.
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    (for E, Mira Cult's pinned external positive-word-density deduction at commit 1498319 would imply D^+(E; 2) < 1 if its analytic inputs are independently verified; no independent proof is claimed here).
    ```
  - **After:**
    ```text
    (for E, Mira Cult's unrefereed external positive-word-density claim `cult-claim-0002` would conditionally imply D^+(E; 2) < 1 if independently verified; it is not used as an input here).
    ```

#### `GF-519` (`docs/registry/GF.toml:9725`, Reader A `narrow_wording` / Reader B `narrow_wording` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `19` Lean link(s) at `NormalityChecker/Phase59AbcRadicals.lean:540`)
- **Basis:** Specify positive nonsquare d, q = b^m, [z]_T in C0, and d in {2, 5}, base b = 3, and the exact ternary return hypothesis (nonzero trit at m, j - 1 intermediate zeros, trit 2 at n = m + j) in Part (1).
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    records the known *S*-part consequences [*P*<sub>*m*</sub>]<sub>*T*</sub> = *q*<sup>*o*(1)</sup>, [*D*<sub>*m*</sub>]<sub>*T*</sub> = *q*<sup>*o*(1)</sup>, and *D*<sub>*m*</sub> = *q*<sup>1+*o*(1)</sup> (no novelty claim for C0), and proves unconditionally on ternary returns *n* = *m* + *j* to `2` that *v*₃(*D*<sub>*n*</sub> + 4) = *j* = *o*(*m*) and the **full moving-prime greatest common divisor obeys gcd(*D*<sub>*m*</sub>, *D*<sub>*n*</sub> + *c*) = 3<sup>*o*(*n*)</sup>** for every fixed integer *c*.
    ```
  - **After:**
    ```text
    for positive nonsquare *d*, *q* = *b*<sup>*m*</sup>, and finite prime set *T* ([*z*]<sub>*T*</sub> = ∏<sub>*p*∈*T*</sub> *p*<sup>*v*<sub>*p*</sub>(*z*)</sup>), records the known *S*-part consequences [*P*<sub>*m*</sub>]<sub>*T*</sub> = *q*<sup>*o*(1)</sup>, [*D*<sub>*m*</sub>]<sub>*T*</sub> = *q*<sup>*o*(1)</sup>, and *D*<sub>*m*</sub> = *q*<sup>1+*o*(1)</sup> (no novelty claim for C0), and for *d* ∈ {2, 5} in base *b* = 3 proves unconditionally along ternary returns *n* = *m* + *j* (defined by a nonzero trit at cut *m*, *j* − 1 intermediate zeros, and trit `2` at cut *n* = *m* + *j*) that *v*₃(*D*<sub>*n*</sub> + 4) = *j* = *o*(*m*) (and *v*₃(*D*<sub>*n*</sub> + 1) = *j* = *o*(*m*) on returns to `1`) and the **full moving-prime greatest common divisor obeys gcd(*D*<sub>*m*</sub>, *D*<sub>*n*</sub> + *c*) = 3<sup>*o*(*n*)</sup>** for every fixed integer *c*.
    ```

#### `GF-558` (`docs/registry/GF.toml:10646`, Reader A `narrow_wording` / Reader B `narrow_wording` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `7` Lean link(s) at `NormalityChecker/Phase65SharpParity.lean:203`)
- **Basis:** Fix PhiTilde formula in Part (1) to match Phase65SharpParity.lean:35 (b*(m-1)*t + (b+m-1)*S(b*m*t/(b+m-1))), add 0 <= t <= b^{-2} and 0 < delta <= Psi(b^{-2}) domain guards, and specify t > 0 for strict D(mu_t) < d in Part (2).
- **`statement` edit 1:**
  - **Before:**
    ```text
    and the sharper minorant Φ̃(*t*) = Φ(*t*) − *b*(*m* − 1)*t*/(*b* − 1), proves the invariant-measure excess lower bound (`excess_pos_and_lower`, `excess_lower_tilde`, atoms allowed), constructs an explicit *T*<sub>*b*</sub>-invariant probability measure μ<sub>*t*</sub> on [0, 1) attaining Π(μ<sub>*t*</sub>) = *P* + Ψ(*t*) with *D*(μ<sub>*t*</sub>) ≤ Π(μ<sub>*t*</sub>)/*b* + *t* (`exists_appendixD_measure`), and establishes the exact inverse sandwich (`inverse_sandwich`),
    ```
  - **After:**
    ```text
    and the sharper minorant Φ̃(*t*) = *b*(*m* − 1)*t* + (*b* + *m* − 1) *S*(*bmt*/(*b* + *m* − 1)) (`PhiTilde`), proves the invariant-measure excess lower bound (`excess_pos_and_lower`, `excess_lower_tilde`, atoms allowed), constructs for 0 ≤ *t* ≤ *b*<sup>−2</sup> an explicit *T*<sub>*b*</sub>-invariant probability measure μ<sub>*t*</sub> on [0, 1) attaining Π(μ<sub>*t*</sub>) = *P* + Ψ(*t*) with *D*(μ<sub>*t*</sub>) ≤ Π(μ<sub>*t*</sub>)/*b* + *t* (`exists_appendixD_measure`), and establishes on 0 < δ ≤ Ψ(*b*<sup>−2</sup>) the exact inverse sandwich (`inverse_sandwich`),
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    proves strict *D*(μ<sub>*t*</sub>) < *d* on the Appendix D family,
    ```
  - **After:**
    ```text
    proves strict *D*(μ<sub>*t*</sub>) < *d* := Π(μ<sub>*t*</sub>)/*b* + *t* for 0 < *t* ≤ *b*<sup>−2</sup> on the Appendix D family (while *D*(μ₀) = *P*/*b* at *t* = 0),
    ```

#### `GF-559` (`docs/registry/GF.toml:10672`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `8` Lean link(s) at `NormalityChecker/Phase65EulerVariableLags.lean:50`)
- **Basis:** Replace overbroad arbitrary-coefficient 2^{v_2(a Q_k + h Q_{k-1})} <= 16(k + 1) with Lean's actual signed unit adjacent bound D_{j+1} +- D_j <= 16(j + 2), and state the guarded coordinates_linear implication (k >= 5, q > 0, a D_k + h D_{k-1} = 2q, 2^v | q: for B = 9, 2^v > 16(k+1) => |ah| >= 9; for B = 17, 2^v > 32(k+1) and 3 | q => |ah| >= 17). Drop the word sharp. Also state 2^w | b, i < j, length L = j on euler_even_base_variable_lag_eventually.
- **`statement` edit 1:**
  - **Before:**
    ```text
    2<sup>*v*₂(*aQ*<sub>*k*</sub> + *hQ*<sub>*k*−1</sub>)</sup> ≤ 16(*k* + 1) (`adjacent_power_two_linear`), quadratic Padé coincidence exclusion (`coincidence_sq`, `linear_cut_coincidence_sq`), sharp coordinate cutoffs 16 and 32 (`coordinates_linear`, reducing the exceptional strip logarithmic coefficient from 2 to 1),
    ```
  - **After:**
    ```text
    the signed unit adjacent-denominator bound 2<sup>*r*</sup> ∣ *D*<sub>*j*+1</sub> ± *D*<sub>*j*</sub> ⇒ 2<sup>*r*</sup> ≤ 16(*j* + 2) for *j* ≥ 1 (`adjacent_power_two_linear`, i.e., 2<sup>*v*₂(*D*<sub>*k*</sub> ± *D*<sub>*k*−1</sub>)</sup> ≤ 16(*k* + 1) for *k* ≥ 2), quadratic Padé coincidence exclusion (`coincidence_sq`, `linear_cut_coincidence_sq`), and the guarded implication from `coordinates_linear`: for *k* ≥ 5, *q* > 0, nonzero integers *a*, *h*, *aD*<sub>*k*</sub> + *hD*<sub>*k*−1</sub> = 2*q* and 2<sup>*v*</sup> ∣ *q*, if *B* = 9 and 2<sup>*v*</sup> > 16(*k*+1) then |*ah*| ≥ 9, while if *B* = 17, 2<sup>*v*</sup> > 32(*k*+1) and 3 ∣ *q* then |*ah*| ≥ 17 (reducing the exceptional strip logarithmic coefficient from 2 to 1),
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    and proves eventual variable-lag exclusion in **every even base** *b* ≥ 2 under the integer-power start test 2<sup>*iw*</sup> > 16(*bj* + 4) (`euler_even_base_variable_lag_eventually`);
    ```
  - **After:**
    ```text
    and for **every even base** *b* ≥ 2 with 2<sup>*w*</sup> ∣ *b* (*w* ≥ 1) proves eventual variable-lag length-*j* word-match exclusion across all cuts 0 ≤ *i* < *j* satisfying the integer-power start test 2<sup>*iw*</sup> > 16(*bj* + 4) (`euler_even_base_variable_lag_eventually`);
    ```

#### `GF-536` (`docs/registry/GF.toml:10110`, Reader A `downgrade_to_paper` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `25` Lean link(s) at `NormalityChecker/Phase62MultiBaseDiscrepancy.lean:48`)
- **Basis:** Parenthesize the universal quantifier in both backticked iff formulas ((forall x irrational, ...) <-> ...) so they cannot be misread pointwise in x, define R_b(N) and M_B(N), and state finite nonempty s of bases >= 2 (with gcd(s) = 1 on the weighted sum law).
- **`statement` edit 1:**
  - **Before:**
    ```text
    across **all irrationals** *x* ∈ ℝ \ ℚ (including all Liouville numbers), with both elementary tiers kernel-verified in Lean 4.36.0 with **zero external inputs**: (1) **Kernel-Verified `liminf` Dichotomy (`NormalityChecker.Phase62MultiBaseDiscrepancy`, 13 theorems, zero external inputs):** formalizes `GF-535`'s golden-ratio weighted discrepancy-sum law liminf<sub>*N*→∞</sub> ∑ (*b* ∈ *s*) (log *b*) *R*<sub>*b*</sub>(*N*) ≥ 1/log φ and full iff dichotomy `collective_gcd_iff_all_irrational_liminf_max_gap_pos` (`∀ x irrational, liminf max_b R_b(N) > 0 ↔ gcd(s) = 1`, plus indexed version allowing repeats),
    ```
  - **After:**
    ```text
    across **all irrationals** *x* ∈ ℝ \ ℚ (including all Liouville numbers) for the normalized discrepancy gap *R*<sub>*b*</sub>(*N*) = *N*(1 − *D*<sub>*N*</sub>(*x*; *b*))/(log *N*)² and *M*<sub>*B*</sub>(*N*) = max<sub>*b*∈*B*</sub> *R*<sub>*b*</sub>(*N*), over any finite nonempty set *s* (or tuple *B*) of integer bases ≥ 2, with both elementary tiers kernel-verified in Lean 4.36.0 with **zero external inputs**: (1) **Kernel-Verified `liminf` Dichotomy (`NormalityChecker.Phase62MultiBaseDiscrepancy`, 13 theorems, zero external inputs):** formalizes `GF-535`'s golden-ratio weighted discrepancy-sum law liminf<sub>*N*→∞</sub> ∑ (*b* ∈ *s*) (log *b*) *R*<sub>*b*</sub>(*N*) ≥ 1/log φ (when gcd(*s*) = 1) and full iff dichotomy `collective_gcd_iff_all_irrational_liminf_max_gap_pos` (`(∀ x irrational, liminf max_{b∈s} R_b(N) > 0) ↔ gcd(s) = 1`, plus indexed version allowing repeats),
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    `all_irrational_family_limsup_pos_iff_exists_multIndep` (`∀ x irrational, limsup max_b R_b(N) > 0 ↔ ∃ b, c ∈ s, MultIndep b c`),
    ```
  - **After:**
    ```text
    `all_irrational_family_limsup_pos_iff_exists_multIndep` (`(∀ x irrational, limsup max_{b∈s} R_b(N) > 0) ↔ ∃ b, c ∈ s, MultIndep b c`),
    ```

#### `GF-549` (`docs/registry/GF.toml:10452`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `18` Lean link(s) at `NormalityChecker/Phase64ParityThreshold.lean:520`)
- **Basis:** Separate b = 2 (where P = 0 is attained by full-support Lebesgue measure and 2/b = 1 is non-contractive) from even b = 2m >= 4 in Part (2).
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    (2) **Attainment, Computable Irrational Witness & Beyond-*P* Frontier (`Paper proof` + `Finite certificate`, `BA-301`):** on the normalized continuous nondecreasing space *M*(0) = 0, *M*(1) = 1, the 2/*b*-contractive Banach operator yields an atomless invariant extremal measure μ∗ attaining exact Π = ±*P* and *D* = *P*/*b* (Hölder exponent 1 − log<sub>*b*</sub> 2, not of full support, rigorously non-1-step-Markov at *b* = 4); a nonnegative de Bruijn routing construction produces a computable irrational *x* ∈ (0, 1) realizing Π<sub>*N*</sub> → Π and *D*<sub>*N*</sub> → |Π|/*b* along **every** prefix *N*; for *P* < |Π| < 2*P* (δ = |Π| − *P*),
    ```
  - **After:**
    ```text
    (2) **Attainment, Computable Irrational Witness & Beyond-*P* Frontier (`Paper proof` + `Finite certificate`, `BA-301`):** at *b* = 2, *P* = 0 is trivially attained by full-support Lebesgue measure (and any binary normal computable irrational), whereas for every even *b* = 2*m* ≥ 4, on the normalized continuous nondecreasing space *M*(0) = 0, *M*(1) = 1, the 2/*b*-contractive Banach operator yields an atomless invariant extremal measure μ∗ attaining exact Π = ±*P* and *D* = *P*/*b* (Hölder exponent 1 − log<sub>*b*</sub> 2 > 0, not of full support, rigorously non-1-step-Markov at *b* = 4), a nonnegative de Bruijn routing construction produces a computable irrational *x* ∈ (0, 1) realizing Π<sub>*N*</sub> → Π and *D*<sub>*N*</sub> → |Π|/*b* along **every** prefix *N*, and for *P* < |Π| < 2*P* (nonempty for *b* ≥ 4, δ = |Π| − *P*),
    ```


#### `GF-589` (`docs/registry/GF.toml:11151`, Reader A `downgrade_to_paper` / Reader B `retain` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `8` Lean link(s) at `NormalityChecker/Phase78Multipliers.lean:63`)
- **Basis:** Specify fractional digits of mx rather than the integer expansion of m; keep E = 0 confined to avoidance of a single binary digit; record that the empty list gives E = M.
- **`statement` exact replacement:**
  - **Before:**
    ```text
    For every integer base b ≥ 2, irrational real x, interval I of M ≥ 1 consecutive positive integers, and finite list F of nonempty forbidden base-b words, the number E of multipliers m in I whose base-b expansion eventually avoids every word in F satisfies E ≤ min(M, A_F(k)) whenever bᵏ ≥ (b + 1)M (and bᵏ ≥ (b + 1)(M − 1) for M ≥ 2), in particular at k = 1 + ⌊log_b((b + 1)M)⌋. For one digit in base b ≥ 3 this gives E ≤ (b − 1)(b + 1)^α M^α with sharp exponent α = log_b(b − 1) attained via ∑_{j≥3} b^(−j!) and its complement; for b = 2 every positive multiple has both digits recurrent (E = 0). For any non-extinct forbidden language of growth rate ρ, E = O_{b,F}((1 + log M)^(s−1) M^(log_b ρ)), giving uniform density-one recurrence for fixed word lengths.
    ```
  - **After:**
    ```text
    For every integer base b ≥ 2, irrational real x, interval I of M ≥ 1 consecutive positive integers, and finite list F of nonempty forbidden base-b words, the number E of multipliers m in I for which the fractional digits of mx eventually avoid every word in F satisfies E ≤ min(M, A_F(k)) whenever bᵏ ≥ (b + 1)M (and bᵏ ≥ (b + 1)(M − 1) for M ≥ 2), in particular at k = 1 + ⌊log_b((b + 1)M)⌋. The empty list F gives E = M. For one digit in base b ≥ 3 this gives E ≤ (b − 1)(b + 1)^α M^α with sharp exponent α = log_b(b − 1) attained via ∑_{j≥3} b^(−j!) and its complement; for b = 2, if F consists of a single binary digit then every positive multiple has that digit recurrent (E = 0). For any non-extinct forbidden language of growth rate ρ, E = O_{b,F}((1 + log M)^(s−1) M^(log_b ρ)), giving uniform density-one recurrence for fixed word lengths.
    ```

### 3.3 Mandatory `reader_schema.py` Blurb & `input_sources` Metadata Repairs (`GF-48`, `GF-50`, `GF-82`, `GF-103`)

#### `GF-48` (`docs/registry/GF.toml:1023`, Reader A `downgrade_to_paper` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `3` Lean link(s) at `NormalityChecker/Phase17DiscrepancyBounds.lean:98`)
- **Basis:** Add input_sources = [] (Mira Cult claim 0002 in inputs is an audited target in (3), not an adopted input) and align inline '(Lean-supported paper proof)' label in (1) with status = 'paper'.
- **Metadata addition:** Set `input_sources = []`.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    (1) Unconditional window discrepancy gap (Lean-supported paper proof):
    ```
  - **After:**
    ```text
    (1) Unconditional window discrepancy gap (written paper proof with Lean finite discrepancy transfer):
    ```

#### `GF-50` (`docs/registry/GF.toml:1076`, Reader A `downgrade_to_paper` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `10` Lean link(s) at `NormalityChecker/HankelDeterminants.lean:371`)
- **Basis:** Add input_sources = ["broadhurst-1998"] for Broadhurst's arXiv:math/9803067 base-2^12 BBP identity for zeta(3) in (5), and add the required provisional cue to blurb so reader_schema.py passes.
- **Metadata addition:** Set `input_sources = ["broadhurst-1998"]`.
- **`blurb` exact replacement:**
  - **Before:** `For a prime p and 1 ≤ r ≤ p, build an r-by-r Hankel matrix from scaled binary Taylor prefixes of ln 2 starting at p−r+1, then subtract any matrix with denominators coprime to p to obtain a determinant of p-adic valuation −r.`
  - **After:** `For prime p and 1 ≤ r ≤ p, an r-by-r Hankel matrix of scaled binary Taylor prefixes of ln 2 from p−r+1 minus any matrix with denominators coprime to p has determinant of p-adic valuation −r. The accompanying ζ(3) extension relies on Broadhurst’s preprint.`

#### `GF-82` (`docs/registry/GF.toml:1766`, Reader A `downgrade_to_paper` / Reader B `retain` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `1` Lean link(s) at `NormalityChecker/PellOstrowskiOrbit.lean:1259`)
- **Basis:** Mandatory reader_schema.py blurb fix under status = 'paper' (replace 'checked in Lean' with accurate written-proof summary).
- **`blurb` exact replacement:**
  - **Before:** `Along the powers-of-two orbit for √2, upper binary discrepancy below one is equivalent to a bounded average height of certain jumps in its Pell expansions. The reduction is checked in Lean, the equivalence is a written proof, and the boundedness is open.`
  - **After:** `Along the powers-of-two orbit for √2, upper binary discrepancy below one is equivalent to a bounded average height of certain jumps in its Pell expansions. The excursion-length bounds and equivalence are proved in writing, and the boundedness is open.`

#### `GF-103` (`docs/registry/GF.toml:2105`, Reader A `retain` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `3` Lean link(s) at `NormalityChecker/GuardedTranslations.lean:160`)
- **Basis:** Mandatory reader_schema.py blurb fix under status = 'paper' (remove 'checked in Lean') and add input_sources = [] (Bergelson-Downarowicz Prop. 4.9(a) is prior-literature context for self-contained §2 Theorem 2).
- **Metadata addition:** Set `input_sources = []`.
- **`blurb` exact replacement:**
  - **Before:** `For any binary normal number, adding or subtracting the Lambert sum in base 2 to the power 32 leaves every two-bit word with lower frequency at least 0.04887225. The finite counting step is checked in Lean; the estimates are written.`
  - **After:** `For any binary normal number, adding or subtracting the Lambert sum in base 2 to the power 32 leaves every two-bit word with lower frequency at least 0.04887225, combining a Lean finite guard-count inequality with written density and entropy estimates.`

### 3.4 Hypothesis, Domain-Guard, and Quantifier Precision Repairs Across the Remaining `21` `downgrade_with_wording_repair` Rows

#### `CC-44` (`docs/registry/CC.toml:1089`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `4` Lean link(s) at `NormalityChecker/ChebyshevPoleApproximation.lean:73`)
- **Basis:** Specify c_i in Z, a_i in Z_{>=1}, and sigma_i in {-1, 1} so each affine denominator has slope -sigma_i and pole x_i = sigma_i a_i.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    Start from any integer pole decomposition ln 2 = Σ *c*ᵢ ∫₀¹ (*a*ᵢ − σᵢ *x*)⁻¹ *dx* with *a*ᵢ − σᵢ *x* > 0 on [0, 1].
    ```
  - **After:**
    ```text
    Start from any finite integer pole decomposition ln 2 = Σ *c*ᵢ ∫₀¹ (*a*ᵢ − σᵢ *x*)⁻¹ *dx* with *c*ᵢ ∈ ℤ, *a*ᵢ ∈ ℤ<sub>≥1</sub>, σᵢ ∈ {−1, 1}, and *a*ᵢ − σᵢ *x* > 0 on [0, 1] (so each affine denominator has slope −σᵢ and pole *x*ᵢ = σᵢ *a*ᵢ).
    ```

#### `CC-72` (`docs/registry/CC.toml:1609`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `5` Lean link(s) at `NormalityChecker/Phase80LambertObservables.lean:117`)
- **Basis:** Specify the TV < 0.80 and W_{1,opt}(162) crossing targets for the two N floors in (2) and conditional status on progression marginals in (3).
- **`statement` edit 1:**
  - **Before:**
    ```text
    TV(μ̂_N, u_n) ≥ 1 − N / 2ⁿ (forcing N ≥ 1.16920 × 10⁴⁸ at n = 162), direct circle W_1 quantization forces N > 2.57431 × 10⁴⁷
    ```
  - **After:**
    ```text
    TV(μ̂_N, u_n) ≥ 1 − N / 2ⁿ (forcing N > 0.20 · 2¹⁶² ≈ 1.16920 × 10⁴⁸ to reach TV < 0.80 at n = 162), direct circle W_1 quantization forces N > 2.57431 × 10⁴⁷ to reach W_1 ≤ W_{1,opt}(162)
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    while strided super-block CC-71 transfer closes base-2^ℓ simple nonnormality for CC-69 from progression marginals.
    ```
  - **After:**
    ```text
    while strided super-block CC-71 transfer reduces base-2^ℓ simple nonnormality for CC-69 conditionally to progression marginals.
    ```

#### `GF-39` (`docs/registry/GF.toml:839`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `2` Lean link(s) at `NormalityChecker/Phase24Cores.lean:1266`)
- **Basis:** Require an infinite simple continued fraction with all positive-index quotients in {1, 2}, excluding finite continued fractions such as 3/2. Keep q ||qx|| > 1/4 deterministic for every such x. The polynomial conclusion is almost sure under the stated fair product measure.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    (1) Almost every real number x whose continued fraction has partial quotients in {1, 2} simultaneously satisfies the explicit badly approximable lower bound q ‖q x‖ > 1/4 for all q ≥ 1 (hence μ(x) = 2) and has every nonconstant rational polynomial P(x) ∈ ℚ[X] normal in every integer base b ≥ 2 (via Hochman–Shmerkin Theorem 1.4).
    ```
  - **After:**
    ```text
    (1) Every real number x whose continued fraction is infinite and simple, with every positive-index partial quotient in {1, 2}, satisfies the explicit badly approximable lower bound q ‖q x‖ > 1/4 for all q ≥ 1 (hence μ(x) = 2). Almost surely under the fair i.i.d. Bernoulli(1/2) continued-fraction product measure on {1, 2}^ℕ (a Lebesgue-null Cantor set), every nonconstant rational polynomial P(x) ∈ ℚ[X] is normal in every integer base b ≥ 2 (via Hochman–Shmerkin Theorem 1.4).
    ```

#### `GF-49` (`docs/registry/GF.toml:1046`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `11` Lean link(s) at `NormalityChecker/ToeplitzDeterminants.lean:529`)
- **Basis:** Add nonzero frequency hypothesis h != 0 (and b >= 2, 1 <= r <= N) to det G_{N,r}(h) > 0 in (1) and to the optimal-rate identity in (3) (at h = 0, r >= 2, det G_{N,r}(0) = 0).
- **`statement` edit 1:**
  - **Before:**
    ```text
    strict positivity det G_{N,r}(h) > 0 for every irrational x and r ≤ N, and regularized strict positive definiteness.
    ```
  - **After:**
    ```text
    strict positivity det G_{N,r}(h) > 0 for every base b ≥ 2, nonzero frequency h ∈ ℤ \ {0}, irrational x, and 1 ≤ r ≤ N, and regularized strict positive definiteness.
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    (3) Optimal-rate identity: sup_{r(N)→∞, r(N)≤N} liminf (det G_{N,r(N)}(h))^{1/r(N)} = a_* := inf_{μ ∈ C_b(x)} μ(N_b), independent of h;
    ```
  - **After:**
    ```text
    (3) Optimal-rate identity: for every nonzero integer frequency h ≠ 0, sup_{r(N)→∞, r(N)≤N} liminf (det G_{N,r(N)}(h))^{1/r(N)} = a_* := inf_{μ ∈ C_b(x)} μ(N_b), independent of h ≠ 0;
    ```

#### `GF-56` (`docs/registry/GF.toml:1194`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `3` Lean link(s) at `NormalityChecker/Phase17DiscrepancyBounds.lean:98`)
- **Basis:** Clarify 'almost all window starts N in [X, 2X] at fixed H = floor(X^a) (a > 0)' rather than 'almost all H = X^a' in (2), and remove stale inline 'Lean-supported' adjective.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    Paper VI's R-isolated planting, word counts, and Lean-supported window discrepancy gap 1 − D_{N,H}(L) ≍ (log log X)/(log X)^κ hold unconditionally for almost all N ∈ [X, 2X] at every fixed 1/6 < a ≤ 1; and an unconditional self-normalized window width law matches GF-12's exact leading constant C_f on all windows H ≥ N exp(−c_1 √(log N)) (and almost all H = X^a, a > 0, via Matomäki–Radziwiłł II preprint).
    ```
  - **After:**
    ```text
    Paper VI's R-isolated planting, word counts, and window discrepancy gap 1 − D_{N,H}(L) ≍ (log log X)/(log X)^κ hold unconditionally for almost all window starts N ∈ [X, 2X] at every fixed 1/6 < a ≤ 1; and an unconditional self-normalized window width law matches GF-12's exact leading constant C_f on all windows H ≥ N exp(−c_1 √(log N)) (and for almost all window starts N ∈ [X, 2X] at fixed H = ⌊X^a⌋, a > 0, via Matomäki–Radziwiłł II preprint).
    ```

#### `GF-59` (`docs/registry/GF.toml:1295`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `4` Lean link(s) at `NormalityChecker/ExpansionArchitecture.lean:873`)
- **Basis:** Specify delta_0 = 0 and delta_{N+1} b^{-N} -> 0 on carry-gauge convergence in (2) (matching carry_gauge_iff), and p not dividing b for unscaled pi_p(X_N) invariance.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    a′_n = a_n + b δ_n − δ_{n+1} preserves convergence (kernel-verified in GF-58), multi-prime gauges split into single-prime gauges, rational-prefix polar parts π_p(X_N), π_p(b^N X_N) are invariant outside the gauge set,
    ```
  - **After:**
    ```text
    a′_n = a_n + b δ_n − δ_{n+1} with δ_0 = 0 preserves convergence to the same sum iff δ_{N+1} b^{−N} → 0 (kernel-verified in GF-58), multi-prime gauges split into single-prime gauges, rational-prefix polar parts π_p(b^N X_N) (and π_p(X_N) when p ∤ b) are invariant under bounded gauges outside the gauge prime set,
    ```

#### `GF-62` (`docs/registry/GF.toml:1362`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `5` Lean link(s) at `NormalityChecker/ExpansionArchitecture.lean:1009`)
- **Basis:** Specify irrational (non-rational) algebraic power series in Z[[w]] for the Fatou-Parseval R < 1 radius barrier in (2) (rational series such as 1/(1 - w) have R = 1).
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    and Fatou–Parseval radius barrier (R < 1) for algebraic generating functions in ℤ[[w]].
    ```
  - **After:**
    ```text
    and Fatou–Parseval radius barrier (R < 1) for irrational (non-rational) algebraic generating functions in ℤ[[w]].
    ```

#### `GF-73` (`docs/registry/GF.toml:1613`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `4` Lean link(s) at `NormalityChecker/PellOstrowskiOrbit.lean:884`)
- **Basis:** Clarify in (1) that q = 21 is the unique maximizing denominator with a = 5 smallest positive coprime numerator witness (a = 10 also attains 5/14), and state GF-68's equivalence with positive lower density in (3). Whether the Pell density is positive remains open.
- **`statement` edit 1:**
  - **Before:**
    ```text
    exact unconditional non-Wieferich maximum max_{P^+(q) ∉ W_2} c(2 a^2/q^2) = 5/14 (uniquely at q = 21, a = 5, giving √(5/7) √N for 5√2/21),
    ```
  - **After:**
    ```text
    exact unconditional non-Wieferich maximum max_{P^+(q) ∉ W_2, gcd(a, q) = 1} c(2 a^2/q^2) = 5/14 (attained at the unique non-Wieferich odd denominator q = 21, with smallest positive coprime numerator witness a = 5, giving √(5/7) √N for 5√2/21),
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    and NEW one-step density equivalences D^+(√3; 2) < 1 ↔ k_{√3}(2^n) = 1 and D^+(φ; 2) < 1 ↔ k_Zeck(2^n) = 2 (sharpening CC-07) alongside Audit 3's k_Pell(2^n) = 1.
    ```
  - **After:**
    ```text
    and NEW one-step positive-lower-density equivalences D^+(√3; 2) < 1 ↔ liminf_{N→∞} N^{−1} #{n < N : k_{√3}(2^n) = 1} > 0 and D^+(φ; 2) < 1 ↔ liminf_{N→∞} N^{−1} #{n < N : k_Zeck(2^n) = 2} > 0 (sharpening CC-07) alongside GF-68's equivalence with positive lower density of k_Pell(2^n) = 1.
    ```

#### `GF-176` (`docs/registry/GF.toml:3308`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `8` Lean link(s) at `NormalityChecker/SignedLambertAsymmetry.lean:44`)
- **Basis:** State explicit iterated limit lim_{k->inf} sup_{N>=N_0(k,alpha), N^alpha<=H<=N} |f_1(E_+(2^k); N, H) - 1/3| = 0 on the moving-window clause (fixed k does not converge to 1/3).
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    and the binary one-frequency converges uniformly to 1/3 on late windows N^α≤H≤N for each fixed 1/2<α≤1.
    ```
  - **After:**
    ```text
    and as k→∞ the moving-window binary one-frequency converges to 1/3 in the iterated limit lim_{k→∞} sup_{N≥N₀(k,α), N^α≤H≤N} |f₁(E₊(2^k);N,H) − 1/3| = 0 for each fixed 1/2<α≤1.
    ```

#### `GF-181` (`docs/registry/GF.toml:3400`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `1` Lean link(s) at `NormalityChecker/CyclotomicSpectra.lean:211`)
- **Basis:** Specify nonzero rational slope on rational-affine maps and zero entropy in every remainder cluster on the same fixed window family for lossless Bernoulli floor preservation.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    Rational-affine maps and zero-entropy translations preserve the uniform Bernoulli floor losslessly on any fixed growing-window family,
    ```
  - **After:**
    ```text
    Nonzero-slope rational-affine maps and translations whose every remainder cluster on the same fixed growing-window family has zero topological/measure entropy preserve the uniform Bernoulli floor losslessly,
    ```

#### `GF-190` (`docs/registry/GF.toml:3556`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `1` Lean link(s) at `NormalityChecker/CyclotomicSpectra.lean:77`)
- **Basis:** Specify resonant u and k >= a >= 1 on the affine p-adic prefix congruence P_{u p^k} == C_u + k B_u (mod p^a) (matching Theorem I4.3).
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    Separately, for denominators divisible by p, the resonant-cell integer prefix satisfies an affine p-adic law P_{up^k}≡C_u+kB_u (mod p^a) with period dividing p^(a−1), closing the Phase 36 p∣d atom gap.
    ```
  - **After:**
    ```text
    Separately, for denominators divisible by p, resonant base index u, and exponent k ≥ a ≥ 1, the resonant-cell integer prefix satisfies an affine p-adic law P_{up^k}≡C_u+kB_u (mod p^a) with period dividing p^(a−1), closing the Phase 36 p∣d atom gap.
    ```

#### `GF-193` (`docs/registry/GF.toml:3610`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `2` Lean link(s) at `NormalityChecker/SignedBorrowClosure.lean:412`)
- **Basis:** Specify nonzero top weight w_M != 0 alongside explicit subexponential height ln(|num w_M| * prod_{j<=M} den w_j) = o(2^M) on the top-shell denominator obstruction.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    and a top-shell obstruction proving ln den(Σ_{j≤M} w_j H_{2^j}) ≥ (1/2−o(1))2^M for all subexponential-height rational weights.
    ```
  - **After:**
    ```text
    and a top-shell obstruction proving ln den(Σ_{j≤M} w_j H_{2^j}) ≥ (1/2−o(1))2^M for all rational weight tuples with nonzero top weight w_M ≠ 0 and subexponential height ln(|num w_M| · ∏_{j≤M} den w_j) = o(2^M).
    ```

#### `GF-198` (`docs/registry/GF.toml:3693`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `6` Lean link(s) at `NormalityChecker/RepresentationSynthesis.lean:140`)
- **Basis:** Specify nonzero rational slope r in Q \ {0} on rational-affine maps for d_b isometry (slope r = 0 collapses all distances to 0).
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    isometric under rational-affine maps and x ↦ bx.
    ```
  - **After:**
    ```text
    isometric under nonzero-slope rational-affine maps (x ↦ rx + s with r ∈ ℚ \ {0}, s ∈ ℚ) and x ↦ bx.
    ```

#### `GF-205` (`docs/registry/GF.toml:3809`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `2` Lean link(s) at `NormalityChecker/RepresentationSynthesis.lean:320`)
- **Basis:** Clarify that the 8 subsets containing {3, 4} are the only dyadic subsets meeting indices >= 3, alongside the 8 subsets wholly contained in {0, 1, 2} (16 total).
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    so the 8 subsets containing {3, 4} (plus subsets of {0, 1, 2}) are the ONLY dyadic subsets of the alternating 1/e series for all M.
    ```
  - **After:**
    ```text
    so the 8 finite subsets obtained by adjoining any subset of {0, 1, 2} to {3, 4} are the ONLY dyadic subsets of the alternating 1/e series meeting indices ≥ 3 (alongside the 8 subsets wholly contained in {0, 1, 2}, for 16 dyadic subsets in total).
    ```

#### `GF-214` (`docs/registry/GF.toml:3961`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `2` Lean link(s) at `NormalityChecker/FrontierEscape.lean:1194`)
- **Basis:** Restrict max |x_i| to active nodes a_i != 0 in kappa and xi, and state rate per guaranteed common-cutoff bit.
- **`statement` edit 1:**
  - **Before:**
    ```text
    and the good-prime denominator rate is α/κ nats per bit of absolute precision with κ = log₂(1/max|x_i|)
    ```
  - **After:**
    ```text
    and the good-prime denominator rate is α/κ nats per guaranteed common-cutoff bit with κ = log₂(1/max_{a_i ≠ 0} |x_i|)
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    with ξ = max|x_i|.
    ```
  - **After:**
    ```text
    with ξ = max_{a_i ≠ 0} |x_i|.
    ```

#### `GF-220` (`docs/registry/GF.toml:4062`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `2` Lean link(s) at `NormalityChecker/FrontierEscape.lean:767`)
- **Basis:** Add u_j != 0 guard on reduced binary denominator exponent (when u_j = 0 the release vanishes) and d >= 1, s >= 1, w(d) != 0 matching protected_ray_block_valuation.
- **`statement` edit 1:**
  - **Before:**
    ```text
    has reduced binary denominator exponent 2 m_j + j + 1 − v₂(|1 − u_{j+1}|),
    ```
  - **After:**
    ```text
    has (whenever u_j ≠ 0) reduced binary denominator exponent 2 m_j + j + 1 − v₂(|1 − u_{j+1}|),
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    every ray n = d h^j of Σ w(n) b^(−n)/n^s admits a finite-block partition in ℤ[1/S] whose blocks containing maximal level J preserve the exact valuation v_p = v_p(w(d)) − s(v_p(d) + J v_p(h)) − d h^J v_p(b) at every prime p | h or p | b.
    ```
  - **After:**
    ```text
    every active ray n = d h^j (d ≥ 1, s ≥ 1, w(d) ≠ 0) of Σ w(n) b^(−n)/n^s admits a finite-block partition in ℤ[1/S] whose blocks containing maximal level J preserve the exact valuation v_p = v_p(w(d)) − s(v_p(d) + J v_p(h)) − d h^J v_p(b) at every prime p | h or p | b.
    ```

#### `GF-476` (`docs/registry/GF.toml:8678`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `5` Lean link(s) at `NormalityChecker/ClassicalDigitObstructions.lean:36`)
- **Basis:** Add U >= 1, even q >= 7, q -> inf, and |ab|/2 matching pade_odd_half_integer in ClassicalDigitObstructions.lean.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    For every even *q* and odd *p* with *q*|*qe* − *p*| ≤ *U*, inverting adjacent diagonal Padé columns (*E*<sub>*k*</sub>, *D*<sub>*k*</sub>) gives odd integers *a*, *b* with |*q*(*qe* − *p*) − σ*ab*/2| < 64*U*²/*k*, forcing every finite accumulation point to be a positive odd half-integer.
    ```
  - **After:**
    ```text
    For every bound *U* ≥ 1, even *q* ≥ 7, and odd *p* with *q*|*qe* − *p*| ≤ *U*, inverting adjacent diagonal Padé columns (*E*<sub>*k*</sub>, *D*<sub>*k*</sub>) gives odd integers *a*, *b* with |*q*|*qe* − *p*| − |*ab*|/2| < 64*U*²/*k* (`pade_odd_half_integer`), forcing every finite accumulation point as *q* → ∞ to be a positive odd half-integer.
    ```
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof.
    ```
  - **After:**
    ```text
    Paper proof.
    ```

#### `GF-482` (`docs/registry/GF.toml:8798`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `16` Lean link(s) at `NormalityChecker/ComplementaryRadixBounds.lean:773`)
- **Basis:** State the shared odd-coordinate, index-parity/mod-4, n >= 8, and D_k <= 4*2^n hypotheses of euler_bounded_scaled_exp_gap, and align scope prose with status = 'paper'.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    together with the two-hit exponential gap *l* ≥ 2<sup>*n*−3</sup>, *m* ≥ 2<sup>*n*−3</sup> − 3.
    ```
  - **After:**
    ```text
    together with the two-hit exponential gap *l* ≥ 2<sup>*n*−3</sup>, *m* ≥ 2<sup>*n*−3</sup> − 3 between distinct shifts *n* < *m* (*n* ≥ 8) sharing the same odd coordinate pair (*a*, *b*) and Padé index class *k*, *l* ≥ 1 (same parity, and *k* ≡ *l* mod 4 when odd) with *D*<sub>*k*</sub> ≤ 4·2<sup>*n*</sup>, *D*<sub>*l*</sub> ≤ 4·2<sup>*m*</sup> (`euler_bounded_scaled_exp_gap`).
    ```
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof with exact zero-float finite certificate
    ```
  - **After:**
    ```text
    Written paper proof with kernel-verified Lean 4 core and exact zero-float finite certificate
    ```

#### `GF-529` (`docs/registry/GF.toml:9974`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `7` Lean link(s) at `NormalityChecker/Phase60Bridges.lean:796`)
- **Basis:** Add N >= 2 and circular distance >= rho > 0 from Fix(T_b) on fixedPoint_separation_finiteN_floor, and state universal quantification over x and existential r on the K_b-equivalence dichotomy.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    **compactness-free finite-*N* fixed-point separation floor 1 − *D*<sub>*N*</sub>(*x*; *b*) ≥ min(1/(*b* + 1), ρ, μ<sub>*N*</sub>(*E*)) − 1/*N*** (`fixedPoint_separation_finiteN_floor`, with concrete witnesses). On paper, establishes the exact **iff *K*<sub>*b*</sub>-equivalence dichotomy** (*mx* ∈ *K*<sub>*b*</sub> ⇔ *x* ∈ *K*<sub>*b*</sub> iff *m* ∣ *b*<sup>*r*</sup>, `BA-281`)
    ```
  - **After:**
    ```text
    **compactness-free finite-*N* fixed-point separation floor 1 − *D*<sub>*N*</sub>(*x*; *b*) ≥ min(1/(*b* + 1), ρ, μ<sub>*N*</sub>(*E*)) − 1/*N*** for *N* ≥ 2 whenever *E* ⊆ [0, 1) lies at circular distance ≥ ρ > 0 from Fix(*T*<sub>*b*</sub>) (`fixedPoint_separation_finiteN_floor`, with concrete witnesses). On paper, establishes for integer *m* ≥ 1 the exact **iff *K*<sub>*b*</sub>-equivalence dichotomy** ((∀ *x* ∈ ℝ, *mx* ∈ *K*<sub>*b*</sub> ⇔ *x* ∈ *K*<sub>*b*</sub>) ⇔ ∃ *r* ∈ ℕ, *m* ∣ *b*<sup>*r*</sup>, `BA-281`)
    ```

#### `GF-604` (`docs/registry/GF.toml:11408`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `9` Lean link(s) at `NormalityChecker/Phase81AnalyticDeform.lean:48`)
- **Basis:** Clarify in (4) that partial sums S_n carry exactly the 2^{v_2(n!)} denominator factor once v_2(n!) > v_2(d), with no bounded loss. Keep the odd root class for the coefficients separate from the four partial-sum classes modulo 9.
- **`statement` exact substring replacement:**
  - **Before:**
    ```text
    and (4) every reduced denominator carries 2^(v_2(n!)) and splits into four explicit 3-adic valuation branches, yielding no Padé/finite-monodromy rescue or irrationality bound for π/e.
    ```
  - **After:**
    ```text
    and (4) once v_2(n!) > v_2(d) (with d clearing the denominators of t_j), the partial sums S_n carry exact 2-adic denominator factor 2^(v_2(n!)) (while the single-term coefficients c_n have one odd 2-adic root class). Separately, the partial sums split into four explicit 3-adic classes n ≡ 3, 6, 7, 8 (mod 9) up to correction-coincidence cancellation, yielding no Padé/finite-monodromy rescue or irrationality bound for π/e.
    ```

#### `LS-35` (`docs/registry/LS.toml:734`, Reader A `narrow_wording` / Reader B `downgrade_to_paper` → `downgrade_with_wording_repair`, `status = "paper"`, preserve `8` Lean link(s) at `NormalityChecker/Phase83AnalyticAlgebraic.lean:42`)
- **Basis:** Remove misleading parenthetical 'assuming no unknown relations among its generators' (F is countable unconditionally) and clarify that R^(exp,log), R_1^(exp,log) are countable-stage (exp, ln)-closures of cardinality 2^{aleph_0} over countable F_(exp,log).
- **`statement` edit 1:**
  - **Before:**
    ```text
    Fix before sampling a countable real-closed subfield F ⊂ ℝ containing ln 2 (necessarily containing ℝ_alg and hence √2 (BC-01), assuming no unknown relations among its generators),
    ```
  - **After:**
    ```text
    Fix before sampling a countable real-closed subfield F ⊂ ℝ containing ln 2 (necessarily containing ℝ_alg and hence √2 (BC-01); countability holds unconditionally for the real-algebraic closure of any countable subset of ℝ, independent of any algebraic relations among its generators),
    ```
- **`statement` edit 2:**
  - **Before:**
    ```text
    and the countable (exp, ln)-closures R^(exp,log), R_1^(exp,log) over F_(exp,log);
    ```
  - **After:**
    ```text
    and the countable-stage (exp, ln)-closures R^(exp,log), R_1^(exp,log) (which have continuum cardinality 2^(ℵ_0) over the countable base closure F_(exp,log));
    ```

### 3.5 Companion Barrier Atlas Repair (`BA-249` in `docs/atlas/barriers.toml`) and Per-Barrier Evidence Dispositions

1. **Mandatory mathematical sync on `BA-249` (`docs/atlas/barriers.toml:4007`, companion to `GF-490`):** `BA-249` (`evidence_level = "Paper proof"`) copied the same inverted prime-cofactor wording as `GF-490` (and mislabelled prime `q = 23` as `"composite/higher cofactors like q = 23"`). Integration (`I`) must update `BA-249` in lockstep with `GF-490`:
   - **`name`:** `"Sharp composite-cofactor three-survivor BBP persistence barrier, prime-cofactor single-nonzero-survivor bound, and single-constant (x, 9x) disjunction gap for π"`
   - **`statement` first sentence replacement:**
     - **Before:** `In the projected linked-BBP row test, a three-survivor residue pattern persists for cofactor q if and only if q is prime (blocking four-digit forcing at prime cofactors such as q = 11 where only 3 base-4 digits are forced in 4 rows, whereas composite/higher cofactors like q = 23 force all 4 in 14 rows).`
     - **After:** `In the projected linked-BBP square-enclosure test among odd cofactors q > 1, a positive uniform width excludes a third square-test survivor (leaving at most two passing labels, i.e., at most one nonzero survivor) if and only if q is prime, whereas three square-test survivors persist down to arbitrarily small positive width if and only if odd q > 1 is composite; separately, in the uniform digit-forcing test, prime q = 11 forces only 3 base-4 digits in 4 linked hex rows (1/22 omits a fourth digit, blocking four-digit forcing below prime q = 23, which requires 14 rows), and every odd q < 11 fails even three-digit forcing (e.g. 1/21 at q = 7).`
   - **`witness_or_bound` replacement:** `"Exact if-and-only-if prime-cofactor two-survivor width bound (composite odd q > 1 allows three square survivors at arbitrarily small width; 1/21 avoids a third digit at q = 7 and 1/22 avoids a fourth at q = 11); minimal base-4 multiplier m = 9 with explicit two-digit irrational counterexamples for all m < 9 and single-coordinate two-digit witnesses for (x, 9x)."`
2. **Per-barrier `evidence_level` dispositions under E.4.** Of the `32` opening `Lean-supported paper proof` barriers touching downgraded rows, `29` have only `paper` references after integration. The table assesses those `29` against each barrier’s own `statement` and `lean_scope`. A remaining `lean` link on a supporting lemma does not by itself keep the mixed label. Two barriers stay `Lean-supported paper proof` because an independent Lean theorem is the barrier core. The other `27` align to `Paper proof`. `BA-39`, `BA-41` and `BA-83` also link to `GF-68`, `ST-11` and `CR-07` respectively. These three barriers retain their opening labels.

| Barrier | Disposition | Reason |
| --- | --- | --- |
| `BA-01` | align to `Paper proof` | Lean checks only the finite word-counting inequality; the Borel–Cantelli rarity statement is written. |
| `BA-05` | align to `Paper proof` | Lean checks Lambert identities; the Erdős–Kac law and local-isolation diagnosis are written. |
| `BA-14` | align to `Paper proof` | Lean checks inclusion and complementary-cover bounds; the strictness witness is written. |
| `BA-24` | align to `Paper proof` | The named `g_L` barrier and LP ceiling are written; Lean checks NAF transfer lemmas. |
| `BA-27` | align to `Paper proof` | Lean checks Gram inequalities; the ln 2 separation-cost barrier is written. |
| `BA-28` | align to `Paper proof` | Non-effectivity and positivity traps are written. |
| `BA-29` | align to `Paper proof` | Hankel valuations are Lean; the π/e/ζ(3) obstructions are written. |
| `BA-36` | align to `Paper proof` | Pareto, Fatou and Ridout insertion-ratio barriers are written. |
| `BA-37` | align to `Paper proof` | Universal gauge and Sturmian separations are written. |
| `BA-38` | align to `Paper proof` | Fatou–Parseval wall and Padé barrier are written. |
| `BA-76` | align to `Paper proof` | Lean checks Vacca identities; the top-shell obstruction is written. |
| `BA-81` | align to `Paper proof` | Unique-pole persistence uses written PNT/Bertrand asymptotics. |
| `BA-82` | align to `Paper proof` | Delay-ratio comparison is written beyond `prime_completion_delay`. |
| `BA-85` | align to `Paper proof` | Moving-cutoff transfer failures are written. |
| `BA-87` | align to `Paper proof` | The 1/e dyadic closure and Størmer obstruction are written. |
| `BA-90` | align to `Paper proof` | Top-shell cost laws are written; Lean checks the Vacca–Addison embedding. |
| `BA-95` | align to `Paper proof` | Halász equidistribution and the `κ_w(ℓ) ≤ 1/3` ceiling are written. |
| `BA-96` | align to `Paper proof` | Rate–height trade-off uses a written PNT argument. |
| `BA-108` | align to `Paper proof` | Symmetric-cone impossibility is paper plus finite certificate; Lean checks the bypass mean. |
| `BA-225` | align to `Paper proof` | Fixed-depth and bounded-`v_2` finiteness are written. |
| `BA-226` | stay `Lean-supported paper proof` | Lean independently verifies `avoiding_fixed_grid`, `static_digit_zero_obstruction` and the ternary tenth witnesses that are the barrier core; greedy realizations remain written. |
| `BA-286` | stay `Lean-supported paper proof` | Lean independently verifies the common-power and shared-prime converses that are barrier cores; initial-burst clustering remains written. |
| `BA-292` | align to `Paper proof` | Whole-band cap and sparse control are paper plus finite certificate. |
| `BA-301` | align to `Paper proof` | Extremal-measure attainment and the computable witness are written. |
| `BA-316` | align to `Paper proof` | Decoupled slot control and zero-density bounds are written. |
| `BA-319` | align to `Paper proof` | `W_1` floors and aliasing witnesses are written. |
| `BA-322` | align to `Paper proof` | d-summand sharpness and shifted-start cancellation are written. |
| `BA-324` | align to `Paper proof` | Raw cell-TV, `W_1` and delayed-orbit obstructions are written. |
| `BA-330` | align to `Paper proof` | Entropy counterexample and real-closure scope limits are written. |

For each of the `27` alignments, Integration (`I`) applies:
- **Before:** `evidence_level = "Lean-supported paper proof"`
- **After:** `evidence_level = "Paper proof"`
and preserves `lean_scope` verbatim. `BA-226` and `BA-286` keep `evidence_level = "Lean-supported paper proof"` unchanged.

### 3.6 Scope Opening-Label Alignments on `20` Plain Downgrades (`status = "paper"`, Preserve All Lean Links)

These `20` rows remain in the four-way disposition `downgrade_to_paper`. They are not added to `downgrade_with_wording_repair`. Each opening `scope` still began with `Lean-supported paper proof` or `Lean-supported paper deduction`. Integration (`I`) replaces only that opening label with `Paper proof` and preserves every specific formal subclaim. `GF-476` is already a wording-repair row; its scope-label alignment is recorded in §3.4.

#### `GF-451` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-452` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-457` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-458` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-461` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-462` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-466` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-469` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-470` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper deduction
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-474` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-477` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-478` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-483` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-488` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-489` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-494` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-502` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-507` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-511` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

#### `GF-518` (`scope` opening-label alignment, disposition remains `downgrade_to_paper`)
- **`scope` exact substring replacement:**
  - **Before:**
    ```text
    Lean-supported paper proof
    ```
  - **After:**
    ```text
    Paper proof
    ```

## 4. Benchmark Evidence Propagation (`9` Mandatory `evidence` Alignments, `0` Mathematical Status Changes)

Tested programmatically via `portal.check_benchmarks`, `portal.check_open_problems`, and `portal.check_occurrence_benchmarks` against the simulated post-`ChangeLedger` registry across all `50` `BC-*`, `27` `BF-*`, `15` `EOP-*`, and `28` `OB-*` benchmark entries:

### 4.1 Mandatory `evidence = "lean+paper"` → `"paper"` Alignments (`9` Entries — Zero Mathematical Status Changes)

Under [`docs/benchmarks/SCHEMA.md`](../../../docs/benchmarks/SCHEMA.md) Mechanical Check 8 (`portal.py` line 1989: `evidence=lean+paper requires a listed lean+paper registry entry`), the following **`9`** benchmark records have zero `lean+paper` entries remaining in `registry_ids` once the `88` downgrades are applied and **must** update `evidence = "lean+paper"` → `evidence = "paper"` (with **zero** changes to `full_normality`, `simple_normality`, `disjunctivity`, `discrepancy_status`, `digit_frequency_status`, `barrier_status`, or `cohort`):

| Benchmark ID | File | Downgraded Phase 100 `registry_ids` | Post-Integration `registry_ids` Statuses | Required Action |
| --- | --- | --- | --- | --- |
| **`BC-33`** | `docs/benchmarks/classical-constants.toml` | `GF-469`, `GF-483` | `1` `lean` (`GF-01`), `9` `paper` (`0` `lean+paper`; `notes` explicitly states digit positions/non-disjunctivity are read off in writing) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BC-41`** | `docs/benchmarks/classical-constants.toml` | `GF-483` | `6` `paper` (`CC-46`, `CC-48`, `GF-05`, `GF-12`, `GF-483`, `GF-499`; `0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BF-08`** | `docs/benchmarks/arithmetic-families.toml` | `GF-37`, `GF-181` | `26` `paper` (`0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BF-09`** | `docs/benchmarks/arithmetic-families.toml` | `GF-37` | `11` `paper` (`0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BF-10`** | `docs/benchmarks/arithmetic-families.toml` | `GF-49` | `12` `paper` (`0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BF-15`** | `docs/benchmarks/arithmetic-families.toml` | `GF-48`, `GF-56` | `9` `paper` (`0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BF-17`** | `docs/benchmarks/arithmetic-families.toml` | `GF-18`, `GF-44`, `GF-48`, `GF-56` | `10` `paper` (`0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BF-20`** | `docs/benchmarks/arithmetic-families.toml` | `GF-39`, `GF-61` | `23` `paper` (`0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |
| **`BF-27`** | `docs/benchmarks/arithmetic-families.toml` | `GF-37` | `2` `paper` (`GF-32`, `GF-37`; `0` `lean`, `0` `lean+paper`) | Change `evidence = "lean+paper"` → `"paper"` |

### 4.2 Benchmark Prose Alignment & Verified Retentions

1. **`BC-50` (`docs/benchmarks/classical-constants.toml`) prose alignment for `ST-29`:** `BC-50` already carries `evidence = "paper"` and `radix_results[1].evidence = "lean"` (citing `ST-06`, `ST-14`, `ST-25`), which remain unchanged. However, `radix_results[1].source` and `notes` describe `ST-29`'s `4631/12500` Lean theorem as sitting `"inside a Lean-supported paper proof"` / `"within a Lean-supported paper proof"`. When `ST-29` moves to `status = "paper"`, update those two prose phrases in `BC-50` to `"inside a written proof record with a Lean discrepancy core"` / `"within the written-proof entry ST-29"`.
2. **Benchmarks legitimately retaining `lean+paper` / `Lean-supported paper proof` (`3` entries):**
   - **`BF-18`** and **`BF-26`** (`docs/benchmarks/arithmetic-families.toml`): both retain `GF-131` (`lean+paper`) plus `CC-67`, `GF-57`, `GF-58`, `GF-66`, `GF-180` (`lean`).
   - **`EOP-08`** (`docs/benchmarks/open-problems.toml`): retains `GF-216`, `GF-351`, `GF-353` (`lean+paper`) plus `GF-349`, `LS-71` (`lean`).
3. **Phase 99 carry-over prose hygiene notes (`open-problems.toml`, `occurrence-benchmarks.toml`):** Neither `EOP-10`, `EOP-12`, nor `OB-27` links any of the `97` Phase 100 rows (and all pass `open_problems.py` / `occurrence_benchmarks.py` mechanically because `EOP-10` links `GF-360` [`lean`] and `EOP-12` links `GF-384` [`lean`]), but Integration (`I`) may optionally refresh `EOP-12`'s `resolved_part` phrase referring to Phase-99-downgraded `GF-342` (`"at the Lean-supported paper proof level"` → `"in a written proof with a kernel-verified reflection step"`) and `OB-27`'s `notes` phrase referring to Phase-99-downgraded `GF-134` (`"The Lean-supported moving-window argument"` → `"The GF-134 moving-window argument"`).

---

## 5. `24`-Row Phase 99 Retained `lean+paper` Drift Audit (`docs/phase100-dispatch.md` § E.3)

All **`24`** records retained at `status = "lean+paper"` in Phase 99 were audited at opening baseline `e974bf7a27416ba63e4e3ad98462f9352af0c045` against Phase 99 pre-integration commit `a10bd09c0374b71daacbbb481821f76544f96492`, `docs/data/declarations.json`, `NormalityChecker/*.lean`, `scripts/reader_schema.py`, and the `97` Phase 100 dispositions:

- **Verdict: `PASS` (`24 / 24` drift-free; `0` status, statement, blurb, or locator regressions).**
- **Diffs since `a10bd09c0374`:** `22 / 24` records are byte-for-byte identical. The remaining `2 / 24` (`GF-674`, `GF-684`) differ **only** in `inputs`, where Phase 99 Integration cleanly applied the mandatory `inputs` sync recording both Phase 98 `GF-712` (`Phase98UpperTest`, `Phase98HeadlineClosures`) and Phase 99 `GF-722` (`Phase99PrintClosure`).
- **Cross-dependency check against the `88` newly downgraded rows:** Only `1` of the `24` rows has a typed relation to any of the `88` downgraded rows: `GF-23` lists `improves = ["GF-18"]`. `GF-23`'s own `RadixPowerTower.lean` formalization (`7` Lean declarations) proves `strict_kernel_inclusion` directly in Lean and relies on zero unformalized clauses of `GF-18`. Zero retained rows depend on `GF-719`, `GF-720`, or `GF-721` (Track A).

| ID | Phase | Registry Locator | Lean Declarations (`187` total) | Diffs Since `a10bd09c0374` | Blurb & Relation Check | Drift Verdict |
| --- | :---: | --- | --- | --- | --- | :---: |
| `CC-02` | 10 | `docs/registry/CC.toml:54` | `NormalityChecker/DyadicRelations.lean:94` (`n=4`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-23` | 22 | `docs/registry/GF.toml:477` | `NormalityChecker/RadixPowerTower.lean:347` (`n=7`) | none (byte-identical) | `improves = ["GF-18"]` (self-contained in `RadixPowerTower.lean`) | `PASS` |
| `GF-85` | 30 | `docs/registry/GF.toml:1816` | `NormalityChecker/ConvergenceRuns.lean:177` (`n=5`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-96` | 31 | `docs/registry/GF.toml:1990` | `NormalityChecker/InnovationInformation.lean:1072` (`n=3`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-122` | 33 | `docs/registry/GF.toml:2421` | `NormalityChecker/InnovationInformation.lean:1153` (`n=1`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-131` | 34 | `docs/registry/GF.toml:2566` | `NormalityChecker/PositivePowerRadix.lean:52` (`n=4`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-216` | 39 | `docs/registry/GF.toml:3994` | `NormalityChecker/FrontierEscape.lean:705` (`n=8`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-305` | 44 | `docs/registry/GF.toml:5972` | `NormalityChecker/ArithmeticBalance.lean:541` (`n=3`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-307` | 44 | `docs/registry/GF.toml:6002` | `NormalityChecker/ArithmeticBalance.lean:329` (`n=8`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-309` | 44 | `docs/registry/GF.toml:6031` | `NormalityChecker/ArithmeticBalance.lean:947` (`n=3`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-310` | 44 | `docs/registry/GF.toml:6046` | `NormalityChecker/ArithmeticBalance.lean:1110` (`n=4`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-312` | 44 | `docs/registry/GF.toml:6075` | `NormalityChecker/ArithmeticBalance.lean:598` (`n=7`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-314` | 44 | `docs/registry/GF.toml:6103` | `NormalityChecker/ArithmeticBalance.lean:823` (`n=3`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-322` | 44 | `docs/registry/GF.toml:6222` | `NormalityChecker/DigitRecurrenceConsolidation.lean:172` (`n=2`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-351` | 45 | `docs/registry/GF.toml:6644` | `NormalityChecker/DiscoveryIntegration.lean:179` (`n=7`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-353` | 45 | `docs/registry/GF.toml:6673` | `NormalityChecker/DiscoveryIntegration.lean:402` (`n=5`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-370` | 45 | `docs/registry/GF.toml:6925` | `NormalityChecker/DiscoveryIntegration.lean:1493` (`n=4`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-512` | 58 | `docs/registry/GF.toml:9487` | `NormalityChecker/Phase58AllRadixQuadratic.lean:241` (`n=41`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-524` | 60 | `docs/registry/GF.toml:9831` | `NormalityChecker/Phase60AllRadixDiscrepancy.lean:44` (`n=34`) | none (byte-identical) | `input_sources = ["krisman-2026", "yu-2026"]` provisional blurb OK | `PASS` |
| `GF-622` | 87 | `docs/registry/GF.toml:11711` | `NormalityChecker/Phase87ReciprocalPrimes.lean:125` (`n=5`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `GF-674` | 94 | `docs/registry/GF.toml:12569` | `NormalityChecker/Phase94FourierLower.lean:195` (`n=13`) | `inputs` synced (`GF-712`, `GF-722`) | clean (`0` blurb problems) | `PASS` |
| `GF-684` | 95 | `docs/registry/GF.toml:12751` | `NormalityChecker/Phase95OrderIndex.lean:637` (`n=10`) | `inputs` synced (`GF-712`, `GF-722`) | clean (`0` blurb problems) | `PASS` |
| `OP-08` | 19 | `docs/registry/OP.toml:99` | `NormalityChecker/SurvivingGrid.lean:43` (`n=4`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |
| `ST-21` | 14 | `docs/registry/ST.toml:592` | `NormalityChecker/QuadraticPlateauSpectrum.lean:167` (`n=2`) | none (byte-identical) | clean (`0` blurb problems) | `PASS` |

---

## 6. Complete `97`-Row Machine-Actionable Integration Table

Every row of the `97`-row Phase 100 audit set, sorted naturally. All `97` rows open at `Prior Status = lean+paper`. Every downgrade preserves **all** existing `lean` declaration links verbatim.

| ID | Phase | Reader A | Reader B | Final Disposition | Prior Status | Final Status | Lean Links Preserved | Repair / Benchmark Action | Concise Basis |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | --- | --- | --- |
| `AC-10` | 8 | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `1` (`NormalityChecker/ModelCounting.lean:14`) | status only (preserve Lean links) | ModelCounting.lean (39 lines) proves only the abstract finite word count few_symbol_words; radix orbits, rational models, AC-01 schedules, and Borel-Cantelli measure proof sit on paper (notes/finite-support-discrepancy.md:38 labels it Paper result). |
| `CC-14` | 13 | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/GaussianLogarithmCharacters.lean:213`) | status only (preserve Lean links) | GaussianLogarithmCharacters.lean proves only the upper rate limsup <= 5/12 (eventually_below); the printed limit equality lim (log q_N)/N = 5/12 and O(1/(N+1)) error require the Frobenius Z[i]/(p) congruence, short-sum positivity S_5(x) > 0, and O(N^{2/3}) cancellation bound + PNT on paper. |
| `CC-16` | 13 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `2` (`NormalityChecker/GaussianLogarithmCharacters.lean:268`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 2 Lean links): The actual prefix recurrence, six residue-class weights, completion of the reciprocal sums and the uniform Weil estimate establish the arithmetic forcing deficit. |
| `CC-17` | 13 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/CorrectedNumeratorIncidence.lean:142`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 4 Lean links): Written reduction produces the actual diagonal residues, counts their exceptional prime divisors, and clears the two-stride rational functions to get the moving-window polynomial root bound. |
| `CC-24` | 14 | `retain` | `retain` | `retain` | `lean+paper` | `lean+paper` | `4` (`NormalityChecker/LogarithmPrimaryCharacters.lean:17`) | unchanged | Unanimous retain: LogarithmPrimaryCharacters identifies the component, joint remainder, numerator and coprimality. Drop zero frequencies. With Q <= X^r take epsilon = min(delta, 1/3)/(2r). The interval length and local orders exceed Q^epsilon, allowing the named Bourgain-Chang input. |
| `CC-25` | 14 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `3` (`NormalityChecker/LogarithmPrimaryCharacters.lean:145`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 3 Lean links): The result for most complements uses CC-24 on every symmetric difference, phase alignment, a new exceptional-set selection uniform over a frequency grid and a short-block tiling of windows. |
| `CC-29` | 14 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `2` (`NormalityChecker/ErdosBorweinArrivals.lean:56`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 2 Lean links): Pointwise chord comparison, infinite truncation, uniform Shiu estimates for U exp(±rV), and Chernoff bounds give the mean of the pointwise errors and its exponent. |
| `CC-30` | 14 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `1` (`NormalityChecker/ErdosBorweinArrivals.lean:86`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 1 Lean links): The actual discarded-tail mean, model maximum-atom and cylinder comparison, exact compound-Poisson enclosure, and Markov/TV estimate jointly yield the printed numerical result. |
| `CC-35` | 13 | `narrow_wording` | `hold` | `retain_with_wording_repair` | `lean+paper` | `lean+paper` | `1` (`NormalityChecker/FredholmOrbit.lean:136`) | repair `statement+input_sources:cult-claim-0002` (§3) | fredholm_radial_deficit has error at most 2 at each endpoint. Each 01 contributes at least one unit of escape. Subtraction gives cH - 4 on [N, N+H). The proposed input_sources = ["cult-claim-0002"] is correct. Keep the result provisional and conditional for fixed 7/12 < a <= 1 and N^a <= H <= N. |
| `CC-44` | 16 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `4` (`NormalityChecker/ChebyshevPoleApproximation.lean:73`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Definition and properties of shifted Chebyshev polynomials T_D(2x-1) (\|T_D\|<=1 on [0,1]); polynomial division T(x)-T(x_i) = (a_i - sigma_i x) P_i(x); multi-pole decomposition identity). Surgical repair: specify c_i in Z, a_i in Z_{>=1}, and sigma_i in {-1, 1} so each affine denominator has slope -sigma_i and pole x_i = sigma_i a_i. |
| `CC-45` | 16 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/WeightedLambertIdentities.lean:21`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 4 Lean links): Möbius inversion and the tail establish the full Lambert identity. The valuation central limit theorem and its variance use the written progression and moment arguments, with separate local-isolation analysis. |
| `CC-72` | 80 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `5` (`NormalityChecker/Phase80LambertObservables.lean:117`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Multi-part unformalized theorem: (1) complete 7-source Observable A and Observable B error ledgers (<= 0.00124976 / 0.00152064 / 0.00133334) and conditional computable sampling onsets). Surgical repair: specify the TV < 0.80 and W_{1,opt}(162) crossing targets for the two N floors in (2) and conditional status on progression marginals in (3). |
| `CC-73` | 81 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/Phase81RatesTransfer.lean:117`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 4 Lean links): The synthetic iid concentration and five-source carry/error ledger, EffPush application, conversion from the two prime-gap preprints to a shell density, and discrepancy-limit argument remain written. |
| `DS-07` | 10 | `retain` | `retain` | `retain` | `lean+paper` | `lean+paper` | `1` (`NormalityChecker/SignedShellDiscrepancy.lean:448`) | unchanged | Unanimous retain: irrational_iff_frequently_nonzero gives irrationality. Truncations have denominators dividing p^j b^(p^j). The geometric tail allows any exponent between 1 and p for Ridout, or above 2 for Roth when p >= 3. |
| `GF-07` | 20 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `5` (`NormalityChecker/CharacterLambertTransfer.lean:299`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 5 Lean links): The full row also proves the arbitrary elementary abelian quotient result via character orthogonality, integer-valued coefficient support and a sparse divisor-sum transfer. The explicit rate imports CC-48. |
| `GF-18` | 21 | `narrow_wording` | `narrow_wording` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `6` (`NormalityChecker/ClassicalBarriers.lean:58`) | repair `statement+input_sources=[]` (§3); align `BF-17(evidence:lean+paper->paper)` (§4) | Substantive proof core sits outside Lean (Strictness witness 1/(b^k-1) in K_{b^k} \ K_b; complementary-coverage raw-certificate obstruction (Corollary 1.3), Shiu support-density bound (Prop. 1.5), dyadic truncation (Prop. 1.6)). Surgical repair: replace overloaded 1/(2k) wording with the two-piece complementary cover, and for every N some piece of an s-piece cover has at least N/s hits. Clarify the unrefereed conditional comparison to cult-claim-0002, and add input_sources = []. |
| `GF-37` | 24 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `9` (`NormalityChecker/Phase24Cores.lean:142`) | align `BF-08(evidence:lean+paper->paper);BF-09(evidence:lean+paper->paper);BF-27(evidence:lean+paper->paper)` (§4) | Unanimous downgrade (preserve all 9 Lean links): The full digit cluster sets, Euler-square sieve optimization and certified constant, primitive-root obstruction, sharpness examples and parity incompatibility are independent written deductions. |
| `GF-39` | 24 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `2` (`NormalityChecker/Phase24Cores.lean:1266`) | repair `statement` (§3); align `BF-20(evidence:lean+paper->paper)` (§4) | Substantive proof core sits outside Lean (Four-part unformalized theorem: measure-theoretic Cantor projection / Hochman-Shmerkin all-degree polynomial normality in (1); 100% of (2) the computable log-log construction with all-base polynomial normality). Surgical repair: require an infinite simple continued fraction with positive-index quotients in {1, 2}, keep q \|\|qx\|\| > 1/4 deterministic, and state that the polynomial conclusion is almost sure under the fair product measure. |
| `GF-44` | 25 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `19` (`NormalityChecker/NafGeometricTransfer.lean:367`) | align `BF-17(evidence:lean+paper->paper)` (§4) | Unanimous downgrade (preserve all 19 Lean links): The stronger quantitative thresholds and simple nonnormality in larger stretches, exact pattern laws, sharp periodic LP ceiling, and cubic-character convolution applications have full written proofs. |
| `GF-48` | 25 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `3` (`NormalityChecker/Phase17DiscrepancyBounds.lean:98`) | repair `statement+input_sources=[]` (§3); align `BF-15(evidence:lean+paper->paper);BF-17(evidence:lean+paper->paper)` (§4) | Substantive proof core sits outside Lean (Three full unformalized paper theorems behind 3 reused Phase 17 finite discrepancy lemmas: (1) moving-window discrepancy gap 1 - D_{N,H}(L) asymp (log log N)/(log N)^kappa for a > 0). Surgical repair: Add input_sources = [] (Mira Cult claim 0002 in inputs is an audited target in (3), not an adopted input) and align inline '(Lean-supported paper proof)' label in (1) with status = 'paper'. |
| `GF-49` | 26 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `11` (`NormalityChecker/ToeplitzDeterminants.lean:529`) | repair `statement` (§3); align `BF-10(evidence:lean+paper->paper)` (§4) | Substantive proof core sits outside Lean (Three massive unformalized paper theorems bundled with the 1,810-line Lean Part (1): (2) Szego-Kolmogorov-Krein outer-function uniformity transfer mu >= c*lambda; (3) the optimal-rate identity). Surgical repair: Add nonzero frequency hypothesis h != 0 (and b >= 2, 1 <= r <= N) to det G_{N,r}(h) > 0 in (1) and to the optimal-rate identity in (3) (at h = 0, r >= 2, det G_{N,r}(0) = 0). |
| `GF-50` | 26 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `10` (`NormalityChecker/HankelDeterminants.lean:371`) | repair `blurb+input_sources=['broadhurst-1998']` (§3) | Substantive proof core sits outside Lean (Four full unformalized paper theorems bundled with the 1,088-line Lean Part (1): (2) general higher-prime-power lattice-layer rank bound v_q(det A) >= -sum s_j and exact D_{B3}(p,r)). Surgical repair: Add input_sources = ["broadhurst-1998"] for Broadhurst's arXiv:math/9803067 base-2^12 BBP identity for zeta(3) in (5), and add the required provisional cue to blurb so reader_schema.py passes. |
| `GF-56` | 26 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `3` (`NormalityChecker/Phase17DiscrepancyBounds.lean:98`) | repair `statement` (§3); align `BF-15(evidence:lean+paper->paper);BF-17(evidence:lean+paper->paper)` (§4) | Substantive proof core sits outside Lean (All four substantial multi-part paper sections behind 3 reused Phase 17 finite discrepancy lemmas: (1) primary-source audit of external Dirichlet GRH Lean proofs; (2) the unconditional window discrepancy gap). Surgical repair: Clarify 'almost all window starts N in [X, 2X] at fixed H = floor(X^a) (a > 0)' rather than 'almost all H = X^a' in (2), and remove stale inline 'Lean-supported' adjective. |
| `GF-59` | 27 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `4` (`NormalityChecker/ExpansionArchitecture.lean:873`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Four-part unformalized monograph: (1) 40-record expansion atlas, 11-axis taxonomy, Pareto trade-offs, impossibility of density-monotone / sign-blind K_b criteria; (2) six-level equidistribution). Surgical repair: Specify delta_0 = 0 and delta_{N+1} b^{-N} -> 0 on carry-gauge convergence in (2) (matching carry_gauge_iff), and p not dividing b for unscaled pi_p(X_N) invariance. |
| `GF-61` | 27 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `6` (`NormalityChecker/ExpansionArchitecture.lean:621`) | align `BF-20(evidence:lean+paper->paper)` (§4) | Unanimous downgrade (preserve all 6 Lean links): The stronger congruence/radius claims, isolated-approximant and run machinery, closure matrix, and computable algebraic-function tower are written. The last requires effective localization and Fourier decay plus selections over all branches. |
| `GF-62` | 27 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `5` (`NormalityChecker/ExpansionArchitecture.lean:1009`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Five and a half unformalized paper sections: D^- = 0 Bessel invariance and rational-affine counterexamples in (1); ALL of (2) (Pell-binomial/Catalan & Fatou-Parseval R<1 barrier). Surgical repair: Specify irrational (non-rational) algebraic power series in Z[[w]] for the Fatou-Parseval R < 1 radius barrier in (2) (rational series such as 1/(1 - w) have R = 1). |
| `GF-71` | 28 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `3` (`NormalityChecker/ReciprocalPeriodicity.lean:2134`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 3 Lean links): The natural boundary, high-precision rational denominator exclusion, improved run bound, and ST-11 protected-prime obstruction are substantive written results. |
| `GF-73` | 28 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `4` (`NormalityChecker/PellOstrowskiOrbit.lean:884`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Five-part unformalized monograph: (1) universal M-grid reduction & Wieferich dichotomy (5/14 vs 71/182, 209/585); (2) q-torsion measure rigidity, Countermodels A-D, piecewise grid-switching). Surgical repair: clarify in (1) that q = 21 is the unique maximizing denominator with a = 5 smallest positive coprime numerator witness (a = 10 also attains 5/14), and state GF-68's equivalence with positive lower density in (3). |
| `GF-82` | 29 | `downgrade_to_paper` | `retain` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `1` (`NormalityChecker/PellOstrowskiOrbit.lean:1259`) | repair `blurb` (§3) | Cites only GF-68's sqrtTwo_discrepancy_iff_ground_density; zero Phase 29 Lean declarations define jump heights H_r, excursion lengths L_r, or clipped fractions, and Theorems B4.1-B4.2 are paper proofs. Mandatory blurb fix removes 'checked in Lean' under status = 'paper'. |
| `GF-93` | 30 | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `1` (`NormalityChecker/ConstraintSynthesis.lean:1079`) | status only (preserve Lean links) | Cites only GF-77's abstract liminf_wordFreq_1111_ge_of_nafDensityLE; GF-36's paper popcount bound C <= 1.339116, the n = 64u odd-squarefree 1/(16 pi^2) sieve NAF saving, and nondyadic reflection 1 - E(2^k) are proved on paper. |
| `GF-103` | 31 | `retain` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `3` (`NormalityChecker/GuardedTranslations.lean:160`) | repair `blurb+input_sources=[]` (§3) | GuardedTranslations.lean proves only finite same-start guarded word-count bounds; the weak-* joining entropy theorem h(mu) + h(nu) >= log b (§2 Thm 2, explicitly paper proof) and paper inputs GF-36/GF-107 supply the arithmetic lower bounds. Mandatory blurb fix + input_sources = []. |
| `GF-112` | 32 | `retain` | `retain` | `retain` | `lean+paper` | `lean+paper` | `3` (`NormalityChecker/InnovationInformation.lean:1135`) | unchanged | Unanimous retain: InnovationInformation proves two quadratic bounds and off-diagonal symmetrization. Set the 11 mass to max(0, p-1/4) and realize the stationary table by a Markov chain, using the zero law at p = 0. One unmatched endpoint costs at most 1/(2N) after pooling. |
| `GF-132` | 34 | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `1` (`NormalityChecker/LambertTransitionWindows.lean:656`) | status only (preserve Lean links) | Shares only the 20-line N-carry helper grouped_arrivals_add_digits_le_raw_add_carry with GF-116/GF-117 (both downgraded in Phase 99); the F_{b,k} Lambert identity, arrival/carry asymptotics, paper GF-117 input, and (b-1)b^{s-1} discrepancy bound sit on paper. |
| `GF-140` | 34 | `retain` | `retain` | `retain` | `lean+paper` | `lean+paper` | `3` (`NormalityChecker/MarkedListCapacity.lean:74`) | unchanged | Unanimous retain: MarkedListCapacity.selectedRowMass_le_exception_add_min bounds selected rows. Sort capacities, fill successive batches from the largest columns, split the last good atom and put the exceptional mass first. Apply finite majorization for the two envelopes. |
| `GF-157` | 35 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `5` (`NormalityChecker/Phase35AffineCertificate.lean:186`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 5 Lean links): The uniform-for-all-x result requires constructing such a table for each rational affine map and each word by nested inverse images and padding. The all-word equivalence and arithmetic Lambert applications follow from that existence step. |
| `GF-160` | 35 | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/Phase35Resonance.lean:107`) | status only (preserve Lean links) | Phase35Resonance.lean counts only integer indices Z(N) in [3*7^k, 7*7^k); the positive-tail zero-run argument on U, CR-04 partial-cell Fourier transfer, full [2/9, 2/3] accumulation interval, and paper GF-110 dimensions 1/3 and 7/9 sit on paper. |
| `GF-176` | 36 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `8` (`NormalityChecker/SignedLambertAsymmetry.lean:44`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Full analytic/sieve/probabilistic paper proof: multivariate local Gaussian factorial-moment theorem, self-contained two-sided sieve via Mertens estimates, moving-window GF-136 CRT transfer). Surgical repair: State explicit iterated limit lim_{k->inf} sup_{N>=N_0(k,alpha), N^alpha<=H<=N} \|f_1(E_+(2^k); N, H) - 1/3\| = 0 on the moving-window clause (fixed k does not converge to 1/3). |
| `GF-181` | 36 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `1` (`NormalityChecker/CyclotomicSpectra.lean:211`) | repair `statement` (§3); align `BF-08(evidence:lean+paper->paper)` (§4) | Substantive proof core sits outside Lean (100% of Parts (1) and (2): sqrt(d/M) block-variance discrepancy bound for growing grids d(N) = o(log N), O((log N)^(-1/2)) prefix bounds for sparse remainders (E_b, E_b^3, theta_3)). Surgical repair: Specify nonzero rational slope on rational-affine maps and zero entropy in every remainder cluster on the same fixed window family for lossless Bernoulli floor preservation. |
| `GF-188` | 37 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `11` (`NormalityChecker/SignedBorrowClosure.lean:25`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 11 Lean links): The uniform omitted-prime bounds, adaptive guarded estimates, companion floors, asymptotic thresholds and κ(5)/κ(12) and superadditivity used for whole power-radix families are paper work. |
| `GF-190` | 37 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `1` (`NormalityChecker/CyclotomicSpectra.lean:77`) | repair `statement` (§3) | Substantive proof core sits outside Lean (All three substantive theorems of GF-190: (1) constructing x = U + r_L (with order-L de Bruijn rational) for every b>=2, odd prime p not dvd b, L>=1, admissible (alpha,beta), providing the resonant cell). Surgical repair: Specify resonant u and k >= a >= 1 on the affine p-adic prefix congruence P_{u p^k} == C_u + k B_u (mod p^a) (matching Theorem I4.3). |
| `GF-192` | 37 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `2` (`NormalityChecker/SignedBorrowClosure.lean:171`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 2 Lean links): The occurrence-weighted estimate, application under local versus global sparsity, exact Bernoulli floor profile, and dynamical convergence with geometric overflow and seam decay remain written. |
| `GF-193` | 37 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `2` (`NormalityChecker/SignedBorrowClosure.lean:412`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Four full unformalized paper parts: (2) all-m 2-adic valuation v_2(R_m) = v_2(m+2) - m - 1 via 2-adic stabilization of 2^m H_{2^m}; (3) prime-shell exactness v_p(R_m) = -1 for p in the top shell). Surgical repair: Specify nonzero top weight w_M != 0 alongside explicit subexponential height ln(\|num w_M\| * prod_{j<=M} den w_j) = o(2^M) on the top-shell denominator obstruction. |
| `GF-198` | 38 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `6` (`NormalityChecker/RepresentationSynthesis.lean:140`) | repair `statement` (§3) | Substantive proof core sits outside Lean (100% of the concrete finite-state dimension and symbolic-dynamics theory: proving Dim_FS is symmetric, subadditive, and rational-affine / shift isometric; identifying kernel {Dim_FS = 0}). Surgical repair: Specify nonzero rational slope r in Q \ {0} on rational-affine maps for d_b isometry (slope r = 0 collapses all distances to 0). |
| `GF-199` | 38 | `retain` | `retain` | `retain_with_wording_repair` | `lean+paper` | `lean+paper` | `7` (`NormalityChecker/RepresentationSynthesis.lean:194`) | repair `statement` (§3) | RepresentationSynthesis proves packing, unique maximal valuation, normal power-cut differences and discrepancy separation. After stating sign symmetry and subadditivity of Delta, defining j as the maximal 2-adic valuation of the block indices, and separating the two at-most-one conclusions, CR-07 plus sign invariance and strong-dimension subadditivity give the retained mixed label. The dimension-sum bound does not assert that each tail has dimension one. |
| `GF-203` | 38 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/RepresentationSynthesis.lean:231`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 4 Lean links): The infinite open-state characterization, two constructive schedules, class window and density, positive partition lower bounds, shell impossibility and odd-denominator conservation law require substantive written work. |
| `GF-205` | 38 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `2` (`NormalityChecker/RepresentationSynthesis.lean:320`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Three unformalized paper theorems: (1) power-of-two cases M = 4, 8, ... of SY-15 for e, Stormer's S-partition impossibility for 1/n!, and circular signed evasion height comparable to odd(N)!). Surgical repair: Clarify that the 8 subsets containing {3, 4} are the only dyadic subsets meeting indices >= 3, alongside the 8 subsets wholly contained in {0, 1, 2} (16 total). |
| `GF-208` | 38 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `2` (`NormalityChecker/RepresentationSynthesis.lean:717`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 2 Lean links): The γ enclosure, local harmonic top-shell hypothesis and valuation, denominator-cost argument, and fixed roster template scan are written and finite work beyond that identity. |
| `GF-209` | 38 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `2` (`NormalityChecker/SignedBorrowClosure.lean:122`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 2 Lean links): The all-k arithmetic thresholds, squarefree column-collision Paley–Zygmund gain, ordinary grouped-prime signed-mass gain, and sharp free-end floors require independent paper arguments with quantitative certificates. |
| `GF-214` | 39 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `2` (`NormalityChecker/FrontierEscape.lean:1194`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Multi-part unformalized theorem: linking P_h to ln 2 = sum a_i ln(1+x_i) and proving alpha = sum_{P_h != 0} 1/(h(h+1)) is a positive rational determined up to K_0 (using P_h -> ln 2)). Surgical repair: Restrict max \|x_i\| to active nodes a_i != 0 in kappa and xi, and state rate per guaranteed common-cutoff bit. |
| `GF-220` | 39 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `2` (`NormalityChecker/FrontierEscape.lean:767`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Ray-transducer affine-cycle law, sparse CRT release locality, linear-height obstruction, protected-prime partition constructions.); surgical repair: Add u_j != 0 guard on reduced binary denominator exponent (when u_j = 0 the release vanishes) and d >= 1, s >= 1, w(d) != 0 matching protected_ray_block_valuation. |
| `GF-442` | 47 | `retain` | `retain` | `retain` | `lean+paper` | `lean+paper` | `14` (`NormalityChecker/EulerCubeCoverage.lean:1369`) | unchanged | Unanimous retain: EulerCubeCoverage and JacobiTripleProduct give the exact thresholds and product bridge. Evaluate at successive thresholds and just before the next for the plus/minus 1/2 limits. Counting odd indices in the first quarter of each dyadic range gives the 1/8 and 1/5 endpoints. |
| `GF-448` | 47 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `1` (`NormalityChecker/CrossRadixStoneham.lean:930`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 1 Lean links): Residue-class weak-* mass invariance by ergodic/Lebesgue decomposition and Riemann–Lebesgue, plus the scaling and sparse factorial perturbation. |
| `GF-449` | 47 | `retain` | `retain` | `retain` | `lean+paper` | `lean+paper` | `12` (`NormalityChecker/LambertDivisibilitySpectrum.lean:462`) | unchanged | Unanimous retain: LambertDivisibilitySpectrum gives the finite ruler law, causality, irrational coverage, rational family and exclusions. Invoke the earlier GF-432 frequency identity, stabilize the congruences and use decidable comparisons of a computable irrational with rationals. The complement in the interval is countable. |
| `GF-451` | 48 | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `lean+paper` | `paper` | `7` (`NormalityChecker/LambertDivisibilitySpectrum.lean:1648`) | change status; scope opening-label alignment (§3.6) | notes/phase48/w1-b2-lambert-constructions-sol.md (labelled Paper proof) proves D_{r+1} = D_r/gcd(D_r, M_r) and stabilization D_* (Prop. B2.4), two of the four infinite families (two-block cycles and 8B->B stems) + strict novelty over D2.3, and the prescribed-cycle periodicity test (Thm B2.3) outside Lean. |
| `GF-452` | 48 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `6` (`NormalityChecker/LambertDivisibilitySpectrum.lean:870`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 6 Lean links): Closed 2-adic parameterization, 426 positivity horizon, negative escape, stable-denominator completeness and boundary classifications. |
| `GF-457` | 49 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/LambertPairSeparation.lean:144`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 4 Lean links): Fixed-frequency branching, injective separated Cantor images, the dimension estimate and delayed switch, rational-family extensions and irrational re-branching. |
| `GF-458` | 49 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `4` (`NormalityChecker/LambertActualDigits.lean:846`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 4 Lean links): Odd-denominator attainment, fixed-v₂ finiteness, all-depth signed and positive-state finiteness, König certificates and effective finite sweep reduction. |
| `GF-461` | 50 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `9` (`NormalityChecker/ClassicalDigitBounds.lean:3089`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 9 Lean links): Fourier sharpening from √2 to √(2H), general odd-leading cycle theorem, Bugeaud–Evertse count transfer and ternary modular/power obstruction. |
| `GF-462` | 50 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `15` (`NormalityChecker/ClassicalDigitBounds.lean:512`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 15 Lean links): Greedy irrational outer-digit extremizers, quaternary 81-vertex coboundary and upper witness, decimal certificate and realizable nonnormal hybrid. |
| `GF-466` | 51 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `14` (`NormalityChecker/GlobalArithmeticBounds.lean:743`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 14 Lean links): Stronger mixed-frequency β₂ certificate, full Borel-measure transfer, Sonine optimum, discrete/continuous approximation and cross-scale rigidity. |
| `GF-469` | 51 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `7` (`NormalityChecker/GlobalArithmeticBounds.lean:989`) | align `BC-33(evidence:lean+paper->paper)` (§4); scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 7 Lean links): Actual e continued-fraction and Legendre transfer, sharp all-N minimum, joint π/π² digit test and Θ₃ growing-word law. |
| `GF-470` | 51 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `5` (`NormalityChecker/GlobalArithmeticBounds.lean:155`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 5 Lean links): Signed and asymptotic specializations, linear-state Farey/SCC bounds, two-variable locks and nonlinear transfers. |
| `GF-474` | 52 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `9` (`NormalityChecker/ClassicalDigitObstructions.lean:2511`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 9 Lean links): 85-sector Fourier bounds, asymptotic additive h-basis reduction, higher-degree digit upgrades and Abel optimality extensions. |
| `GF-476` | 52 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `5` (`NormalityChecker/ClassicalDigitObstructions.lean:36`) | repair `statement+scope` (§3) | Substantive proof core sits outside Lean (Run spacing L<=d+1, dyadic-block transition identity, moving-origin exclusion for pi.); surgical repair: Add U >= 1, even q >= 7, q -> inf, and \|ab\|/2 matching pade_odd_half_integer in ClassicalDigitObstructions.lean. |
| `GF-477` | 52 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `6` (`NormalityChecker/ClassicalDigitObstructions.lean:768`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 6 Lean links): Collision criterion and energy use, prime-twist density-one theorem, overlapping-prime lattice rigidity and avoiding proxies. |
| `GF-478` | 52 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `6` (`NormalityChecker/ClassicalDigitObstructions.lean:1261`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 6 Lean links): Walsh–Kubert classification, arbitrary-base pair discrepancy deductions and controls, monicity barrier and seven-benchmark power-law transfers. |
| `GF-482` | 53 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `16` (`NormalityChecker/ComplementaryRadixBounds.lean:773`) | repair `statement+scope` (§3) | Substantive proof core sits outside Lean (56-branch Jacobi reciprocity sieve (73/2, 79/2) and the O(1+log* N) cardinality (sparsity) count.); surgical repair: State the shared odd-coordinate, index-parity/mod-4, n >= 8, and D_k <= 4*2^n hypotheses of euler_bounded_scaled_exp_gap, and align scope prose with status = 'paper'. |
| `GF-483` | 53 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `8` (`NormalityChecker/ComplementaryRadixBounds.lean:116`) | align `BC-33(evidence:lean+paper->paper);BC-41(evidence:lean+paper->paper)` (§4); scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 8 Lean links): Run-to-zero consequences, the Weyl–Parseval–LeVeque cubic inequality and rational cosets, and m = 5 potential/correlation extensions. |
| `GF-488` | 54 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `5` (`NormalityChecker/Phase54ArithmeticCertificates.lean:370`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 5 Lean links): 406-row Jensen-shell bound, higher-order degree coverage and limiting h-basis transfer, 3/5 saturation endpoint and balanced-ternary sign norm. |
| `GF-489` | 54 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `3` (`NormalityChecker/Phase54ArithmeticCertificates.lean:960`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 3 Lean links): Moving-modulus Padé sieves and unique 73-equation solution, stronger dyadic and ternary floors/run successors, multi-base floors and valuation barrier. |
| `GF-490` | 54 | `hold` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `5` (`NormalityChecker/Phase54ArithmeticCertificates.lean:817`) | repair `statement+scope+companion_atlas:BA-249` (§3) | Substantive proof core sits outside Lean (Minimality across bases 4-12, BBP cofactor theorems, prime-cofactor characterization, 6-vertex polygon, pi/(9 pi) count.); surgical repair: Correct reversed prime-vs-composite cofactor statement in (3) (at most two square survivors below positive width iff odd q > 1 is prime; three persist iff odd q > 1 is composite, matching w1-pi-linked-bbp-astra.md §2 eq. (5) + companion BA-249 repair), define H_3(N; x) in (2), and align scope prose. |
| `GF-494` | 55 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `5` (`NormalityChecker/Phase55ClassicalRecurrence.lean:176`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 5 Lean links): All-three-alphabet two-sided run sieve, log deficits and discrepancy bound, and the ternary/dyadic moving-modulus branch closures. |
| `GF-502` | 56 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `12` (`NormalityChecker/Phase56ClassicalRecurrence.lean:42`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 12 Lean links): Finite-miss norm-flag reduction via Ridout, and four-root two-cut residue/companion carry exclusion counts and control. |
| `GF-507` | 57 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `2` (`NormalityChecker/Phase57TernaryCarry.lean:624`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 2 Lean links): Synchronized and period-8 integral carries, sparse-scale pair mass and base-9 bounds, bounded-gap controls, exact four-root census. |
| `GF-511` | 57 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `24` (`NormalityChecker/Phase57TernaryCarry.lean:53`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 24 Lean links): Offset and carry-channel escape classifications, base-4 dictionary endpoints, p = 23 fixed-weight/power-mean barriers and block-first discrepancy bounds. |
| `GF-518` | 59 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `41` (`NormalityChecker/Phase59NonMonicQuadratic.lean:622`) | change status; scope opening-label alignment (§3.6) | Unanimous downgrade (preserve all 41 Lean links): 435-leaf extension, D2 zero-carry reduction and countermodel, finite multiplier/cut scans, and quantitative literature comparisons. |
| `GF-519` | 59 | `narrow_wording` | `narrow_wording` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `19` (`NormalityChecker/Phase59AbcRadicals.lean:540`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Part (1): S-part consequences and the moving-prime gcd bound (Schlickewei/Evertse), and the paper extension rad(D_m D_n).); surgical repair: Specify positive nonsquare d, q = b^m, [z]_T in C0, and d in {2, 5}, base b = 3, and the exact ternary return hypothesis (nonzero trit at m, j - 1 intermediate zeros, trit 2 at n = m + j) in Part (1). |
| `GF-525` | 60 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `6` (`NormalityChecker/Phase60Bridges.lean:418`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 6 Lean links): Sharper 4/17 shift and pair clearance, conditional common-grid agreement, unrounded backward recovery, raw-bias/entropy implications and Cantor witness. |
| `GF-526` | 60 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `11` (`NormalityChecker/Phase60Bridges.lean:50`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 11 Lean links): Odd-wide cycle and phase measure, Pell witnesses, uniform four-pair moving gcd, and simultaneous omission exclusions and controls. |
| `GF-529` | 60 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `7` (`NormalityChecker/Phase60Bridges.lean:796`) | repair `statement` (§3) | Substantive proof core sits outside Lean (K_b-equivalence dichotomy, match-density halving, all-prime cyclotomic law, base-3 atlas.); surgical repair: Add N >= 2 and circular distance >= rho > 0 from Fix(T_b) on fixedPoint_separation_finiteN_floor, and state universal quantification over x and existential r on the K_b-equivalence dichotomy. |
| `GF-536` | 62 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `25` (`NormalityChecker/Phase62MultiBaseDiscrepancy.lean:48`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Uniform orbit-independent gauge omega_B (Schlickewei), change-clustering construction and three-tier gauge converse.); surgical repair: Parenthesize the universal quantifier in both backticked iff formulas ((forall x irrational, ...) <-> ...) so they cannot be misread pointwise in x, define R_b(N) and M_B(N), and state finite nonempty s of bases >= 2 (with gcd(s) = 1 on the weighted sum law). |
| `GF-543` | 63 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `41` (`NormalityChecker/Phase63DoublingWindowDiscrepancy.lean:42`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 41 Lean links): Phase-dependent integer-window gain, integral continued-fraction proof, signed-numerator cutoff, band rejection cap and sparse escape control. |
| `GF-549` | 64 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `18` (`NormalityChecker/Phase64ParityThreshold.lean:520`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Banach fixed-point extremal measure, non-Markov certificate, computable irrational along every prefix, two-sided beyond-P bounds with infinite-series inversion and the linear upper bound). Surgical repair: Separate b = 2 (where P = 0 is attained by full-support Lebesgue measure and 2/b = 1 is non-contractive) from even b = 2m >= 4 in Part (2). |
| `GF-557` | 65 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `8` (`NormalityChecker/Phase65HigherDegreeCarry.lean:147`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 8 Lean links): Weak-limit passage to Borel convolution domination and composition with the 64-row/435-leaf sector certificates. |
| `GF-558` | 65 | `narrow_wording` | `narrow_wording` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `7` (`NormalityChecker/Phase65SharpParity.lean:203`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Part (2): single-orbit frontier equality, strict D<d on the Appendix D family, Markov certificates A-C, base-4 one-step Markov ceiling.); surgical repair: Fix PhiTilde formula in Part (1) to match Phase65SharpParity.lean:35 (b*(m-1)*t + (b+m-1)*S(b*m*t/(b+m-1))), add 0 <= t <= b^{-2} and 0 < delta <= Psi(b^{-2}) domain guards, and specify t > 0 for strict D(mu_t) < d in Part (2). |
| `GF-559` | 65 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `8` (`NormalityChecker/Phase65EulerVariableLags.lean:50`) | repair `statement` (§3) | Substantive proof core sits outside Lean (At most one candidate per j>65,536 (O((log X)^2) through X), census to 65,536, odd-prime start tests, decimal c=1 residue reduction, finite cover 2<=n<=448.); surgical repair: Replace the overbroad arbitrary-coefficient bound with the signed unit adjacent bound, and state the guarded coordinates_linear implication with the B = 9 and B = 17 cutoffs, including 3 \| q for B = 17. Drop the word sharp. Also state 2^w \| b, i < j and length L = j on euler_even_base_variable_lag_eventually. |
| `GF-581` | 73 | `retain` | `retain` | `retain` | `lean+paper` | `lean+paper` | `4` (`NormalityChecker/Phase73Finite.lean:166`) | unchanged | Unanimous retain: Phase73Transfer.rational_graph_bound in Phase73Finite.lean needs FiniteChecks h. The certificate checker reproduced the expected JSON with 729 edges, 1458 halves and 27702 identity checks. Sharpness follows from sharp. The concrete table remains a finite certificate outside Lean. |
| `GF-589` | 78 | `downgrade_to_paper` | `retain` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `8` (`NormalityChecker/Phase78Multipliers.lean:63`) | repair `statement` (§3) | Phase78Multipliers.lean proves C1-C2 and C3's upper bound, whereas the statement also asserts C3's infinite factorial-gap sharpness construction sum_{j>=3} b^{-j!} and C4's complex-analytic automaton adjugate growth bound O_{b,F}((1 + log M)^{s-1} M^{log_b rho}) on paper. Surgical repair: specify fractional digits of mx, keep E = 0 confined to avoidance of a single binary digit, and note that the empty list gives E = M. |
| `GF-593` | 79 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `12` (`NormalityChecker/Phase79TailsTransfer.lean:31`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 12 Lean links): Infinite series, carry isolation and PNT, restriction of the normal orbit to o(N)-boundary sets, and weak-* transfer. |
| `GF-596` | 80 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `1` (`NormalityChecker/Phase80PrimeOrder.lean:268`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 1 Lean links): Asymptotic excess threshold and literature gap, vanishing density of concentrated gap families, and DLZ-conditional positive lower density/transfer. |
| `GF-601` | 81 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `1` (`NormalityChecker/Phase81JointTails.lean:26`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 1 Lean links): Independence versus tail-projection equivalence, shared multiplier density bound and uniform rate, and sharp d-summand witness. |
| `GF-602` | 81 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `3` (`NormalityChecker/Phase81JointTails.lean:39`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 3 Lean links): Reduction from actual signed ternary sections to bounded-run endpoint gaps and the shifted-start cancellation example. |
| `GF-604` | 81 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `9` (`NormalityChecker/Phase81AnalyticDeform.lean:48`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Analytic remainder, sharp weight exponent r+1/2, differential order, 2- and 3-adic denominator branches.); surgical repair: state the exact 2^{v_2(n!)} partial-sum denominator factor once v_2(n!) > v_2(d), keep the odd coefficient root class separate, and list the four partial-sum classes n == 3, 6, 7, 8 (mod 9). |
| `LS-34` | 83 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `8` (`NormalityChecker/Phase83ShellAssembly.lean:377`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 8 Lean links): Moving-block conditional-mean estimates for actual analytic tests, countable localization and charts, common simultaneous normality event and exp/log dictionary implication. |
| `LS-35` | 83 | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `lean+paper` | `paper` | `8` (`NormalityChecker/Phase83AnalyticAlgebraic.lean:42`) | repair `statement` (§3) | Substantive proof core sits outside Lean (Claims C1-C7 and C8, including the combination with LS-34.); surgical repair: Remove misleading parenthetical 'assuming no unknown relations among its generators' (F is countable unconditionally) and clarify that R^(exp,log), R_1^(exp,log) are countable-stage (exp, ln)-closures of cardinality 2^{aleph_0} over countable F_(exp,log). |
| `ST-27` | 14 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `5` (`NormalityChecker/ProductThreeFiveInterpolation.lean:168`) | status only (preserve Lean links) | Unanimous downgrade (preserve all 5 Lean links): All-depth p-adic interpolation and unique congruence lifts, Haar/logarithmic density, one-corner lower bound and discrepancy-in-log-mean transfer. |
| `ST-29` | 14 | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `lean+paper` | `paper` | `3` (`NormalityChecker/ProductThreeFiveNonrectangularOrdinary.lean:246`) | align `BC-50(prose:Lean-supported->paper_with_Lean_core)` (§4) | Unanimous downgrade (preserve all 3 Lean links): Exact limiting phase score for nonrectangular failures and its 1,117-bracket rational optimization, required for the sharper decimal. |

## Integration addendum · 30 December 2026

The [integration review](../../../reviews/phase100/E-integration.md) identified two further qualifications in companion atlas text. These change no vote, evidence classification or benchmark status. The integrated verifier compares both fields with the following corrections applied to the opening records.

* BA-28 now gives the hypotheses of [Gram determinant positivity](../../../NormalityChecker/ToeplitzDeterminants.lean#L1701), including nonzero frequency, base at least two and positive sample size. At zero frequency the matrix of ones has rank at most one.
* BA-83 now requires a sign-symmetric subadditive cost and pairwise separation, as in [the packing argument](../../../NormalityChecker/RepresentationSynthesis.lean#L194). There is at most one exception for each of the two costs in GF-199. The statement does not identify their exceptional sets.

## Follow-up to the integrated review

The [recheck](../../../reviews/phase100/E-recheck.md) confirmed the 97 decisions and identified two further wording changes. LS-35 now distinguishes countably many stages from the cardinality of the extension. The title now says “countable-stage (exp, ln)-closed extensions”. For GF-684, one of the 24 previously retained records, the Phase 99 countable intersection was already recorded under inputs. Its scope now attributes the intersection to GF-722 and leaves the short deductions in part (3) on paper. The historical comparison of the opening files with the earlier snapshot is unchanged.

These two fields are part of the approved projection. Separate negative controls reverse each correction and mutate each of the two additional benchmark rosters. Integrated mode compares the complete open-problem and occurrence TOML objects with the dispatch baseline.

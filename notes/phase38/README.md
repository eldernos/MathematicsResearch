# Phase 38 Checkpoint · Inverse Arithmetic Representation, Cancellation and Normality Synthesis

- **Branch:** `research/phase-38-representation-synthesis`
- **Base commit:** `153bdcd4ee22db301f94c971fbd0ec2c82960aed` (Phase 37 final receipt; full-gate verified commit `fdcbe61d76461cf8026a66cf3d550b117559b23c`)
- **Coordinator:** Gemini 4 Neon (`antigravity`, `thought_level=high`)
- **Research & review models:** GPT-6.2 Sol (`codex_codex_manual`, `reasoningEffort=xhigh`) and Claude Sonnet 5.5 (`claudeAgent`, `effort=high`)
- **New permanent registry records:** `GF-197`–`GF-213` (17 entries; total registered results: 393)
- **New permanent barrier records:** `BA-80`–`BA-91` (12 entries; total barriers: 91, plus `BA-70` updated for `GF-210`'s bypass)
- **New Lean 4 module:** [`NormalityChecker/RepresentationSynthesis.lean`](../../NormalityChecker/RepresentationSynthesis.lean) (29 named public theorems + 4 generated equation theorems; 3,320 total audited public declarations in [`Audit.lean`](../../Audit.lean))
- **New runnable utility:** `python3 scripts/research_tools.py synthesis ...` ([`scripts/representation_synthesis.py`](../../scripts/representation_synthesis.py), 8 exact-arithmetic actions, zero floats, validated by 31-test 10-category corpus [`scripts/test_representation_synthesis.py`](../../scripts/test_representation_synthesis.py))
- **Epistemic boundary:** Cross-provider AI review (`S0-Audit-Sol`, `S0-Audit-Sonnet`, `R1-Sonnet`–`R6-Sonnet`) is **not** independent human peer review. Fixed benchmark rosters (`BC-01`–`BC-50`, `BF-01`–`BF-27`), benchmark statuses/evidence labels, published `manuscripts-v2.0.0` archives, release tags, and `main` remain completely unchanged.

---

## Final Mathematical Checkpoint (§15 · Questions 1–45)

### Representation inventory and synthesis (1–10)

1. **Did we survey every existing theorem registry family?**
   **Yes.** *Finite certificate / inventory audit* ([`GF-213`](../../docs/results.md#gf-213)). All 376 registered results through Phase 37 across all ten registry families (`ST`, `LS`, `MW`, `CR`, `DS`, `AC`, `CC`, `SY`, `OP`, `GF`), together with all 45 expansion-atlas entries (`EA-01`–`EA-45`) and all 79 Phase 37 barrier entries (`BA-01`–`BA-79`), were classified in [`coverage-manifest.toml`](coverage-manifest.toml) and validated mechanically by [`scripts/phase38_validate_inventory.py`](../../scripts/phase38_validate_inventory.py). [Track A note](w1-inventory-graph-sonnet.md)

2. **Which previously overlooked cancellation, rationalization or regrouping tools were recovered?**
   **Sixteen Phase 1–20 mechanisms (`M-24`–`M-39`) and seven uncatalogued limitations (`OBS-1`–`OBS-7`).** *Inventory audit* ([`GF-213`](../../docs/results.md#gf-213)). Recovered tools include positive dyadic grouping (`SY-10`, `SY-15`, `OP-19`), sharp translation/addition discrepancy calculus (`SY-04`, `OP-05`), cyclotomic finite-combination resonance (`CR-01`–`CR-07`), fixed-width localized logarithms (`CC-37`, `LS-01`), rational-insertion discrepancy synthesis (`SY-03`, `SY-05`, `SY-13`), and balanced algebraic trace reductions (`CC-42`, `CC-43`). [Track A note](w1-inventory-graph-sonnet.md)

3. **Did we establish a complete usable normality-template catalogue?**
   **Yes.** *Inventory audit + executable catalogue* ([`GF-213`](../../docs/results.md#gf-213)). All constructive normality templates (`T-N-STONEHAM-POLY`, `T-N-CYCLOTOMIC-FINITE`, `T-N-LOCALIZED-LOG`, `T-N-FIXED-WIDTH`, `T-N-DENSE-POWER-INTERVAL`, `T-N-CAP-TWO`, `T-N-NORMAL-PLUS-KB`, etc.) are catalogued with exact quantifiers (`universal`, `selection`, `existence`), required radices, hypotheses, and evidence labels in [`representation-graph.json`](representation-graph.json) and queryable via `research_tools.py synthesis templates`. [Track A note](w1-inventory-graph-sonnet.md) · [Synthesis utility](w2-synthesis-utility-sol.md)

4. **Did we establish a corresponding nonnormality and distributional classification catalogue?**
   **Yes.** *Inventory audit + executable catalogue* ([`GF-213`](../../docs/results.md#gf-213)). All 32 canonical templates (normality, nonnormality, `K_b` membership, discrepancy floors/ceilings, transition counts, and finite-state dimension realizations) are indexed in [`representation-graph.json`](representation-graph.json) and matched with explicit witness and rejection semantics (`hypothesis_failed` vs `policy_refusal`/`no_checker`) in [`scripts/representation_synthesis.py`](../../scripts/representation_synthesis.py). [Track A note](w1-inventory-graph-sonnet.md) · [Synthesis utility](w2-synthesis-utility-sol.md)

5. **Which new compositions of existing tools became available?**
   **Seven typed compositions (`NC-1`–`NC-7`) and four cross-track mechanisms.** *Paper proof / Lean-supported paper proof* ([`GF-199`](../../docs/results.md#gf-199), [`GF-200`](../../docs/results.md#gf-200), [`GF-209`](../../docs/results.md#gf-209), [`GF-211`](../../docs/results.md#gf-211)). Highlights: (i) pairing kernel-verified `CR-01` nonresonance with unique maximal 2-adic valuation and abstract tail packing (`GF-199`); (ii) pairing `SY-04`/`OP-05` with first-orbit segment displacement for moving-cutoff discrepancy budgets (`GF-200`); (iii) pairing Phase 37 arbitrary-order CRT moments with Paley–Zygmund concentration and Reitwiesner NAF minimality (`GF-44`, `SignedBorrowClosure.lean`) to break the `1/4 = 1/4` tie for `E₊*(8)` in bases 4 and 8 (`GF-209`); and (iv) pairing `p`-power denominator persistence with aggregated cancellation to discharge `(TW)` and `(AG)` for all real cyclotomic dimension pairs (`GF-211`). [Synthesis dossier](w2-synthesis-literature-sonnet.md)

6. **Did the mathematical dependency graph expose previously unrecognized proof routes?**
   **Yes — both viable routes and sharp dead ends.** *Inventory audit* ([`GF-213`](../../docs/results.md#gf-213)). The 348-node, 486-edge graph (336 nodes / 474 edges at the Wave I baseline, extended with `BA-80`–`BA-91`) exposes shortest paths with and without missing obligations (e.g., `K-LN2 → EA-01 → X-RAYS → T-N-CYCLOTOMIC-FINITE` blocked precisely at `H-OPEN-RAY-TAIL` and `BA-10`), while proving negative reachability (no unblocked path exists from `K-LN2`, `K-PI`, `K-E`, or `K-SQRT2` to any normality template; verified by negative assertions in [`scripts/phase38_validate_inventory.py`](../../scripts/phase38_validate_inventory.py)).

7. **Which bounded representation search spaces were completely explored?**
   **Three exact search spaces plus the full first-order 8-slot hexadecimal space.** *Paper proof + Finite certificate* ([`GF-206`](../../docs/results.md#gf-206), [`GF-207`](../../docs/results.md#gf-207)). (i) All rational first-order 8-slot hexadecimal representations of `π` (`A + hK`, unrestricted height, via Baker + `ℚ(√2)` norm/trace); (ii) complete counts at height `H = 8`, `m = 7` for `0, ln 2, ln 3, ln 5, ln 10, arctan(1/2), π` (`25, 2, 17, 17, 2, 15, 15`); (iii) 151,272 exact reverse box exclusions (71,712 Stoneham-atom boxes + 79,560 factorial-schedule candidates) separating all nine classical targets; and (iv) all finite integer combinations of `ln(1 ± 2^{-k})` in `ℚ ln 2` (unrestricted height via Zsigmondy–Bang). [Search & π note](w1-search-log-pi-sol.md) · [Rewrite note](w1-rewrite-log2-sonnet.md)

8. **Did we develop a proof-producing transformation mechanism?**
   **Yes.** *Finite certificate / software artifact* ([`GF-213`](../../docs/results.md#gf-213)). `python3 scripts/research_tools.py synthesis` implements `templates`, `explain`, `match`, `rewrite`, `cancel`, `group`, `partition`, and `residual` in exact integer/rational/polynomial arithmetic (zero floats), returning structured JSON certificates with explicit witnesses, per-branch evidence labels, and fail-closed `unsupported` vs mathematical `rejected` status separation, audited by `R5-Sonnet` (0 Critical) and validated by a 31-test, 10-category controlled adversarial corpus. [Synthesis utility](w2-synthesis-utility-sol.md) · [Corpus tests](../../scripts/test_representation_synthesis.py)

9. **Which genuinely new exact identities were established?**
   **Five exact algebraic/analytic identities.** *Kernel-verified / Paper proof*. (i) Exact base-*b* Vacca–Addison harmonic identity `V_b(b^(m+1) − 1) = (m+1)H_{b^m} − mH_{b^(m+1)} + (m − b(m+1))/b^(m+1)` for every integer `b ≥ 2` (*Kernel-verified* in [`RepresentationSynthesis.lean`](../../NormalityChecker/RepresentationSynthesis.lean), [`GF-208`](../../docs/results.md#gf-208)); (ii) exact ray-cancellation identity `P_m(q) − P_m(q³)/3 = q^m/m` producing arbitrarily many binary-normal components summing to `5/8` (`A + B + C = 5/8`) with every proper subsum normal ([`GF-202`](../../docs/results.md#gf-202)); (iii) exact open-state conservation `⟨U_N, a⟩ ≡ P_N (mod ℤ[1/b])` (*Kernel-verified*, [`GF-203`](../../docs/results.md#gf-203)); (iv) exact signed comparison-borrow identity `I_j(P+K, M+K) − I_j(P, M) = J_j(P, K) − J_j(M, K)` ([`w1-lambert-closure-sol.md`](w1-lambert-closure-sol.md)); and (v) exact cubic-character generating factor `(1 − conj(χ(p))X)/(1 − X³)` giving `F(z) = Σ_{d∈D} G(z^(d³))` ([`GF-212`](../../docs/results.md#gf-212)).

10. **Did any classical constant enter a proven distributional template?**
    **No.** *Whole-roster scan + barriers* ([`GF-208`](../../docs/results.md#gf-208), `BA-80`–`BA-90`). Across all 50 benchmark constants (`BC-01`–`BC-50`), no previously unresolved constant entered a proved normality, nonnormality, or `D⁺ < 1` template, and zero benchmark statuses changed.

---

### Combinatorial regrouping and cancellation (11–17)

11. **Did we improve the positive dyadic grouping theory of `SY-15` and `OP-19`?**
    **Yes.** *Lean-supported paper proof + Paper proof* ([`GF-203`](../../docs/results.md#gf-203), [`GF-204`](../../docs/results.md#gf-204), [`GF-205`](../../docs/results.md#gf-205)). Proved that no literal Taylor prefix `[1, N]` (`N ≥ 3`) admits a positive dyadic partition, established universal bounds `(1 − o(1)) N log₂ N ≤ M_N ≤ N 2^{N−1}` on closing indices, generalized `SY-15` to show no fixed finite prime set `S` admits a complete positive `S`-partition of `e = Σ 1/n!` (Størmer), kernel-verified `odd(M) | c_M` and unit-weight power-of-two reduction (`last_factorial_index_eq_pow_two`), and completely closed signed dyadic subsets of `1/e` for **all** `M ≥ 8`. [Partitions note](w1-partitions-sol.md) · [Shell note](w1-shell-regrouping-sonnet.md) · [R4 review](reviews/r4-shell-entropy-sol.md)

12. **Did global partition optimization improve upon independently chosen groups?**
    **Yes.** *Finite certificate + Paper proof* ([`GF-204`](../../docs/results.md#gf-204)). Global exact-cover optimization strictly beats earliest-completion greedy: on horizon 28 global max delay is `21` versus greedy `22` (on horizon 24 greedy gets stuck at index 6 while global succeeds with span 21), and on horizon 24 global unfinished absolute mass beats greedy by exactly `346795/134217728`. [Partitions note](w1-partitions-sol.md)

13. **Did we establish simultaneous cancellation across multiple prime axes?**
    **Yes.** *Paper proof + Finite certificate* ([`GF-204`](../../docs/results.md#gf-204)). Formulated selective CRT prime retention (`U_G ≡ 0 mod p^{h_p − e_p}`, `≢ 0 mod p^{h_p − e_p + 1}` simultaneously across all prime coordinates) and implemented exact verification in `research_tools.py synthesis cancel --method crt`, showing coordinatewise feasibility is strictly weaker than simultaneous feasibility. [Partitions note](w1-partitions-sol.md)

14. **Did interval or shell regrouping expose a new classifiable arithmetic structure?**
    **Yes — both a sharp impossibility and two distinct signed constructions.** *Lean-supported paper proof* ([`GF-203`](../../docs/results.md#gf-203), `BA-82`). No regrouping of `ln 2` (positive or signed) can be confined to shells `[r^k, r^{k+1})`; conversely, signed regroupings are governed by the open-state calculus (`U_N`), with exact class-level window `w(N) = min p^e ⌊N/p^e⌋ ∈ (N/2, p^*(N)]`, optimal completion delay ratio `2` (completion by `2m`, sharp at odd primes), and kernel-verified block prime completion delay `≥ 2p` (`prime_completion_delay`). Two distinct constructions attain completion by `2m`: the two-term eventually-periodic finite-automaton Ray Transducer (open support `O(N/2)`, heights `< d/2 + 1`, diameter ratio `2`) and the sparse CRT open-state construction (`≤ π(N) − 1` nonzero open coordinates with potentially larger release blocks). [Shell note](w1-shell-regrouping-sonnet.md)

15. **Did we overcome any part of the unfinished-group obstruction?**
    **Only in delay/support shape, NOT in frontier information.** *Lean-supported paper proof* ([`GF-203`](../../docs/results.md#gf-203), [`GF-204`](../../docs/results.md#gf-204), `BA-81`, `BA-82`). Signed regroupings cut completion from `N log₂ N` to `2N` (diameter ratio `2` via the Ray Transducer, open support `O(N/2)`) or cut open indices from `Ω(N log log N / log N)` to `π(N) − 1` (via the separate sparse CRT construction). However, both teams independently proved that the unfinished aggregate at cutoff `N` preserves the **exact** odd denominator of the Taylor prefix (`log den_odd = (1 + o(1))N`), so regrouping never reduces frontier information.

16. **Did we establish a general arithmetic partition theorem?**
    **Yes.** *Paper proof* ([`GF-204`](../../docs/results.md#gf-204)). Proved the general recurrent-class existence criterion (an `S`-partition exists iff the finitely many non-recurrent classes sum into the subgroup generated by recurrent classes) and the deadline-König theorem (a partition with deadline `f` exists iff every finite pool `[1, f(N)]` admits a disjoint eligible cover of `[1, N]`). [Partitions note](w1-partitions-sol.md)

17. **Which expressions were proved to vanish, rationalize or become deterministic?**
    **Four explicit families.** *Paper proof + Finite certificate*. (i) `A + B + C = 5/8` (and arbitrary-size power-of-two generalizations) from `P_m(q) − P_m(q³)/3 = q^m/m` with every nonempty proper subsum binary normal ([`GF-202`](../../docs/results.md#gf-202)); (ii) `2ℓ₂ + ℓ₃ − ℓ₆ = ln 2` and `ℓ₁ = −ln 2` as the complete rank-2 lattice of `ln(1 ± 2^{-k})` in `ℚ ln 2` ([`GF-206`](../../docs/results.md#gf-206)); (iii) the unique first-order BBP zero vector `K = (−8, 8, 4, 8, 2, 2, −1, 0)` ([`GF-207`](../../docs/results.md#gf-207)); and (iv) dense-support carry-gauge expansions `1 + s`, `2 + s` in `K_b` (`g_n = 1, n+1, 1/n`) plus bounded-coefficient zero-entropy series ([`GF-201`](../../docs/results.md#gf-201)).

---

### Collective remainder theory (18–24)

18. **Did we establish new finite or countable remainder-budget theorems?**
    **Yes.** *Lean-supported paper proof* ([`GF-200`](../../docs/results.md#gf-200)). Kernel-verified all eight finite discrepancy-budget and first-orbit displacement inequalities in [`RepresentationSynthesis.lean`](../../NormalityChecker/RepresentationSynthesis.lean) (`|D_N(x) − D_N(y)| ≤ Σ τ_N(z_j) + τ_N(R_J)` and `τ_N(r) ≤ min(1, (b^{m−1} − 1)|r| + (N−m)/N)`), proved the iterated-limit and moving-cutoff countable aggregation criteria, and proved sharpness via the moving-cutoff counterexample (`D_N → c`, `τ_N → 1 − c`). [Discrepancy note](w1-discrepancy-remainder-sol.md)

19. **Did we formalize the entropy approximation principle?**
    **Yes (abstractly in Lean, concretely on paper with explicit prior-art attribution).** *Lean-supported paper proof / Paper proof* ([`GF-197`](../../docs/results.md#gf-197), [`GF-198`](../../docs/results.md#gf-198)). Lean kernel-verifies `information_approximation_lower` and `full_dimension_of_iInf_cost_zero`; on paper, `H(y^L) ≤ H(x^L) + H(z^L) + log 2` yields explicit Pinsker TV (`√(qΔ/2)`) and discrepancy floors (`min_q (2b^{-q} + √(qΔ/2))`), explicitly noting zero novelty for the underlying additive dimension inequalities (Bergelson–Downarowicz Prop. 4.9 / Kamae; Doty–Lutz–Nandakumar). [Entropy note](w1-collective-remainder-sonnet.md) · [Formal note](formal-phase38.md)

20. **Did we classify a complicated aggregate without classifying its individual components?**
    **Yes, in the constructive direction (`A + B + C = 5/8` and `K_2` translates), and delimited its information cost.** *Paper proof* ([`GF-202`](../../docs/results.md#gf-202)). The ray-identity family gives arbitrarily many individually normal components summing to a rational or `K_2` aggregate, while Proposition 9.1 proves any cancellation `z₁ + z₂ = R` forces conditional entropy `H(z₂^L | z₁^L) ≤ H(R^L) + log 2`, so cancellation requires strong digit-level dependence.

21. **Did a dense coefficient remainder acquire a zero-entropy or positive-information-deficit theorem?**
    **Yes (explicit dense zero-entropy series and non-grid dense transfer), alongside a sharp obstruction for CR-07 tails.** *Paper proof* ([`GF-201`](../../docs/results.md#gf-201), [`GF-211`](../../docs/results.md#gf-211), `BA-86`). Bounded-coefficient series with zero-entropy coefficients and explicit carry-gauge expansions (`g_n = 1, n+1, 1/n`) give full-support `Dim_FS = 0` / `K_b` remainders, and the explicit non-grid full-support remainder `d_n = 1 + 1(2v₂(⌊√n⌋)+3 | n) + 1(v₃(⌊√n⌋)+2 | n)` achieves `D_N(y + z) = O((log N)^{-1/2})`; however, fixed chronological CR-07 tails of `ln 2` admit no fixed-denominator-lattice carry gauge (`BA-86`).

22. **Did we obtain a useful information pseudometric or representation-space classification?**
    **Yes.** *Lean-supported paper proof* ([`GF-198`](../../docs/results.md#gf-198)). Kernel-verified the abstract pseudometric and zero-kernel equivalence axioms in [`RepresentationSynthesis.lean`](../../NormalityChecker/RepresentationSynthesis.lean); for `d_b(x,y) = Dim_FS(x−y)`, proved kernel `D_b` (Rauzy-deterministic), isometry under rational-affine maps and `x ↦ bx`, strict inclusion `K_b ⊊ D_b` with quantitative modulus `(h₂(t) + t log(b−1))/log b`, no converse modulus (`1/3`), and failure of the triangle inequality for lower dimension `dim_FS` (`BA-84`).

23. **Which limitations on nested normal decompositions were proved?**
    **The half-radius tail-packing theorem, unconditionally instantiated on CR-07 power-of-two heads of `ln 2`.** *Lean-supported paper proof* ([`GF-199`](../../docs/results.md#gf-199), `BA-83`). Whenever heads are `γ`-separated, at most one tail has cost `< γ/2` (kernel-verified in `small_tail_indices_subsingleton` and `cutoff_tails_asymDist_subsingleton`). For `ln 2 = Σ_{3∤m} T_m`, every power-of-two block `F_{2^j} − F_{2^i}` is kernel-verified binary normal (`cutoff_difference_binary_normal`), forcing at most one tail `z_j = ln 2 − F_{2^j}` to have `Dim_FS < 1/2` and `liminf Dim_FS(z_j) ≥ 1/2`. For jointly uniform `SY-08` ray sums, `Σ (1 − Dim_FS(z_m)) ≤ 1` ([`GF-207`](../../docs/results.md#gf-207)).

24. **Did any target acquire a positive intrinsic entropy or finite-state dimension bound through the new synthesis methods?**
    **No classical constant did; explicit arithmetic constructions did.** *Paper proof* ([`GF-211`](../../docs/results.md#gf-211), [`GF-210`](../../docs/results.md#gf-210)). No classical benchmark constant in `BC-01`–`BC-50` acquired a positive intrinsic `dim_FS` or entropy bound. Among structured families, bounded-weight cyclotomic series unconditionally realized every real `(α, β)` with `β/(1−β) ≤ pα/(1−α)`, square-packet series realized every equal `(α, α) ∈ (0, 1)`, and critical `E*(2)` acquired the explicit discrepancy gap `13 × 10^{-12}` (note: `min(f₀⁻, f₁⁻) ≥ 13 × 10^{-12}` is a digit-frequency lower bound, not a positive entropy bound).

---

### Classical constants (25–30)

25. **Did `ln 2` acquire a genuinely new tractable representation?**
    **No.** *Paper proof + Lean-supported paper proof* ([`GF-199`](../../docs/results.md#gf-199), [`GF-201`](../../docs/results.md#gf-201), [`GF-203`](../../docs/results.md#gf-203), [`GF-206`](../../docs/results.md#gf-206)). Every tested avenue ran into a proved structural barrier: class-R rewrites preserve chronological prefixes (`BA-80`), regroupings preserve the full odd denominator (`BA-81`), finite `ln(1 ± 2^{-k})` relations have rank 2 (`BA-89`), nested `F_{2^j}` tails cannot approach zero dimension (`BA-83`), and chronological CR-07 tails fail fixed-lattice carry gauges (`BA-86`).

26. **Did we establish any intrinsic discrepancy, frequency, entropy, normality or nonnormality theorem for `ln 2`?**
    **No.** Binary normality, simple normality, positive entropy, and `D⁺(ln 2; 2) < 1` remain **Open** (`BC-09` status unchanged).

27. **Did the new representation methods improve the Euler–Mascheroni irrationality campaign?**
    **No irrationality progress; generalized the `BA-76` obstruction and kernel-verified the base-*b* Vacca–Addison identity.** *Lean-supported paper proof* ([`GF-208`](../../docs/results.md#gf-208), `BA-90`). Generalized `BA-76` from dyadic harmonics to arbitrary base-*b*, factorial, square, and Fibonacci skeletons with weight-height cost law `ln den(Φ) + ln H(w) ≥ ln Π(top-shell primes)`, and kernel-verified `vaccaAddison_harmonic_identity` for all integer bases `b ≥ 2`. Irrationality of `γ` remains **Open**.

28. **Did `π`, `e`, Cahen's constant, Apéry's constant or another benchmark acquire a new usable arithmetic route?**
    **No normality/discrepancy route; sharp structural exclusions were proved for `π`, `e`, and `1/e`.** *Lean-supported paper proof / Paper proof* ([`GF-205`](../../docs/results.md#gf-205), [`GF-207`](../../docs/results.md#gf-207), [`GF-208`](../../docs/results.md#gf-208)). Classified the complete first-order hexadecimal fibre of `π` (`A + hK`, `BA-88`), excluded all fixed-`S` positive partitions of `e` and all signed dyadic subsets of `1/e` with `M ≥ 8` (`BA-87`), and re-verified Cahen's continued fraction and 259 transcendence-pruned pairs without changing any `BC-01`–`BC-50` status.

29. **Which existing representation classes were rigorously excluded?**
    **Nine broad classes** (`BA-80`–`BA-91`): (1) all class-R rewrites of `ln 2` (`BA-80`); (2) all positive and signed `S`-supported regroupings of `ln 2` for removing odd-denominator frontier information (`BA-81`, `BA-82`); (3) nested ray partial-sum entropy approximations (`BA-83`); (4) real-magnitude / lower-dimension / naive moving-cutoff transfers (`BA-84`, `BA-85`); (5) fixed-denominator-lattice carry gauges on chronological CR-07 tails (`BA-86`); (6) positive `S`-partitions of `e` and `M ≥ 8` dyadic subsets of `1/e` (`BA-87`); (7) all rational first-order 8-slot hexadecimal variants of `π` for removing native top-band poles (`BA-88`); (8) all finite `ln(1 ± 2^{-k})` combinations beyond the rank-2 lattice (`BA-89`); and (9) subexponential-height harmonic combinations on skeletons `N_M ≤ N_{M−1}²` for `γ` (`BA-90`) plus cube-shell truncation for sign-free cubic Lambert arrivals (`BA-91`).

30. **What are the weakest remaining missing hypotheses for the most promising targets?**
    - **`ln 2` (`BC-09`):** `D_N(F_{J(N)}) → 0` on a moving CR-07 cutoff (`GF-200`, **Conditional**), or a non-chronological / unrestricted-gauge `Dim_FS = 0` bound on a single designated tail (`BA-83`, `BA-86`).
    - **`π` (`BC-08`):** Bailey–Crandall Hypothesis A (**Conditional**) or a higher-order / non-periodic representation escaping `BA-88`.
    - **`E*(2)` and `E(4)`:** A single certified finite-width carry mean `L_W > 1/2` (for `E*(2)`) or comparison against `C/2 − 1/2` (for `E(4)`), now uniformly approximated to `O_A(W^{-A})` accuracy (`GF-210`).
    - **Ordinary `E₊(8)` in bases 64 and 128:** Symmetric NAF savings exceeding `0.007102546` and `0.002638260` (and for bases `2^ℓ`, `2 ≤ ℓ ≤ 7`, a position-sensitive or transition-dependent bound beyond `GF-65`; `GF-209`).
    - **Signed `E₊(2^k)` (`k ≤ 16`) / `E₊*(2^k)` (`k ≤ 14`):** An unconditional finite-window local limit coupling signed column load `R_j` and future tail parity `ι_j` (`BA-75`), or tighter multi-mark/multi-tag carry bounds.

---

### Continuing breakthroughs (31–37)

31. **How far did the signed Lambert thresholds descend below 20 and 19?**
    **To `k ≥ 17` for ordinary `E₊(2^k)` and `k ≥ 15` for squarefree `E₊*(2^k)`.** *Lean-supported paper proof + Finite certificate* ([`GF-209`](../../docs/results.md#gf-209), `R1`/`R6`-audited with 0 Critical findings). Wave I lowered `20/19 → 18/16`; Wave III added exact odd-mark subpopulations `{1, 3, 5}` (carrying ordinary `k = 17`, enclosure `[0.204116587, 0.498875002]`) and a three-tag two-small-opponent pair inequality (carrying squarefree `k = 15`, enclosure `[0.203417518, 0.498229146]`). [Wave III proof](w3-lambert-exploitation-sol.md) · [R6 review](reviews/r6-w3-lambert-sonnet.md)

32. **Did a previously unresolved small signed stretch receive an unconditional classification?**
    **Yes — two major small-stretch breakthroughs.** *Lean-supported paper proof + Finite certificate* ([`GF-209`](../../docs/results.md#gf-209)). (i) **`E₊*(8)` is now unconditionally simply nonnormal in bases 4 and 8**, completing **every** power-of-two base `2^ℓ` (`ℓ ≥ 2`) via Paley–Zygmund concentration (`m = 2^{40}`) and Reitwiesner NAF compression breaking the `1/4 = 1/4` tie; and (ii) **ordinary `E₊(8)` is now unconditionally simply nonnormal in every base `2^ℓ` with `ℓ ≥ 8`** (down from `ℓ ≥ 12` in Phase 37) via the grouped-prime odd-part NAF weight majorant (signed unit density `≤ 0.303977546`, clearing the length-8 NAF floor `313/1024`; popcount alone gives `0.306176930`). Binary simple normality of `E₊(8)` and `E₊*(8)`, ordinary `E₊(8)` in bases `2^ℓ` (`2 ≤ ℓ ≤ 7`), and signed `k = 1, 2` remain **Open**.

33. **Did the fixed-stretch signed local-limit problem advance?**
    **No fixed-stretch local limit was proved; the sharp block-floor limitation was proved.** *Paper proof* ([`GF-209`](../../docs/results.md#gf-209)). Proved that at every block length the symmetric free-end two-state NAF floor is sharp under aligned uniform block marginals alone (so multi-block carry balance alone cannot raise floors), while limiting frequencies at fixed stretch `k` remain **Open**.

34. **Did we exploit the resolved critical squarefree carry seam to establish a new distributional result?**
    **Yes — an explicit discrepancy bound and superpolynomial decay of all run-length and carry-truncation moments.** *Paper proof + Finite certificate* ([`GF-210`](../../docs/results.md#gf-210), `R1`/`R6`-audited). Proved **`D⁺(E*(2); 2) ≤ 1 − 13 × 10^{-12}`** and `min(f₀⁻, f₁⁻) ≥ 13 × 10^{-12}` via a certified nonconstant length-`2^{31}` word event of lower density `0.028744339`, and proved `O_{p,A}(W^{-A})` decay for `0^W`, `1^W`, width-`W` carry truncation, fixed completed-word reconstruction, and every `p`-th run-length moment tail in joint prefix cluster laws. [Wave III proof](w3-lambert-exploitation-sol.md)

35. **Did ordinary `E(4)` cross its `0.9` discrepancy milestone or critical carry threshold?**
    **It shattered the `0.9` milestone unconditionally; the critical carry threshold `C/2 − 1/2` remains open.** *Paper proof + Finite certificate* ([`GF-210`](../../docs/results.md#gf-210), `BA-70` bypassed). Multi-bit visible occupancy and capped zero-run chains proved **`D⁺(E(4); 2) ≤ 0.878996330`** (excluding `1/(2^{45}−1)`), **`D⁺(E(8); 2) ≤ 0.821966245`** (excluding `1/(2^{26}−1)`), and **`D⁺(E(16); 2) ≤ 0.805660805`** (excluding `1/(2^{23}−1)`).

36. **Did we prove a prescribed multiple-one squarefree word law?**
    **No.** Multi-one words (`11`, etc.) obtained sufficient raw-residue/carry events, while their unconditional lower frequencies remain **Open** under `BA-73` and `BA-78`. [Wave I GH note](w1-lambert-closure-sol.md)

37. **Did cyclotomic, deterministic transfer, cubic-character or reciprocal research advance?**
    **Yes, across all four fronts.** *Paper proof + Finite certificate* ([`GF-211`](../../docs/results.md#gf-211), [`GF-212`](../../docs/results.md#gf-212), `BA-91`, `R1`-audited). (i) Unconditionally discharged `(TW)` and `(AG)` for bounded-weight single-prime cyclotomic combinations, realizing every real (including irrational and boundary) dimension pair `0 < α < β < 1` with `β/(1−β) ≤ pα/(1−α)`, plus a separate square-packet construction realizing every equal pair `α = β ∈ (0, 1)`; (ii) proved `D_N(y + z) = O((log N)^{-1/2})` for an explicit full-support non-grid dense remainder; (iii) proved the exact cube-shell regrouping and its sign-parity obstruction (`BA-91`); and (iv) proved a two-window `Ω(log T)` lower bound for the cap-two field, the quadratic-phase first-half reduction for reciprocal Stoneham packets, and an exact 150-column `C₁(3)³` gap excluding rational denominators up to `6.388 × 10^{83}`. [Track I note](w1-cyclotomic-pointprocess-sol.md)

---

### Verification and publication (38–45)

38. **Which Phase 37 issues required correction?**
    **All §2–§3 scope/CI precision items and all 5 Moderate findings from `S0-Audit-Sol` and `S0-Audit-Sonnet`.** Completed in commits `780f4fb` and `8f4a6a1`: exact GitHub Actions workflow-to-commit table in [`notes/phase37/verification.md`](../phase37/verification.md), `GF-188`–`GF-195` scope/attribution precision, `GF-190` non-`b`-adic shift & `p ∣ d` divided-difference audit repair, `GF-192` prefix vs moving-window sparsity separation and `w = 1` empty-run convention, `BA-79` seam necessity wording, and `GF-188`/`GF-189`/`GF-191` audit repairs. [Stage 0 audit (Sol)](audits/s0-audit-gf190-192-sol.md) · [Stage 0 audit (Sonnet)](audits/s0-audit-gf188-189-191-sonnet.md)

39. **Which results were fully kernel-verified?**
    **29 named public theorems (+ 4 generated equation theorems, 3,320 total audited declarations) in [`NormalityChecker/RepresentationSynthesis.lean`](../../NormalityChecker/RepresentationSynthesis.lean).** *Kernel-verified* (audited by `R5-Sonnet`, 0 Critical, and replayed via `lake build`, `Audit.lean`, and isolated `leanchecker` on Hail): 8 finite discrepancy-budget & first-orbit displacement theorems (`GF-200`), 6 abstract information-geometry theorems (`GF-198`), 7 tail-packing and CR-07 power-of-two normality/valuation theorems (`GF-199`), 4 signed open-state conservation & prime completion delay theorems (`GF-203`), 2 factorial odd-part obstruction theorems (`GF-205`), and 2 base-*b* Vacca–Addison harmonic identity theorems (`GF-208`). [Formal Phase 38 summary](formal-phase38.md)

40. **Which results remain written mathematical proofs?**
    All asymptotic analytic theorems, infinite regrouping classifications, sieve/CRT Lambert bounds, and external-input exclusions remain **Paper proof** or **Lean-supported paper proof**: specifically `GF-197`, `GF-201`, `GF-202`, `GF-204`, `GF-206`, `GF-207`, `GF-210`, `GF-211`, `GF-212`, and the asymptotic/paper halves of `GF-198`, `GF-199`, `GF-200`, `GF-203`, `GF-205`, `GF-208`, `GF-209`. Every one carries an explicit evidence label and exact scope boundary.

41. **Which new mathematical limitations were established?**
    **Twelve permanent barrier records (`BA-80`–`BA-91`)** in [`docs/atlas/barriers.toml`](../../docs/atlas/barriers.toml): class-R chronological-prefix invariance (`BA-80`), regrouping odd-denominator persistence (`BA-81`), positive `N log₂ N` vs signed ratio-2 delay (`BA-82`), nested-decomposition half-radius tail packing (`BA-83`), dimension-transfer failures (`BA-84`), moving-cutoff/window transfer failures (`BA-85`), fixed-lattice gauge obstruction on chronological CR-07 tails (`BA-86`), factorial height obstruction & complete `1/e` closure (`BA-87`), first-order hex `π` two-odd-class floor (`BA-88`), Zsigmondy–Bang rank-2 log closure (`BA-89`), generalized `γ` top-shell cost law (`BA-90`), and cubic-character cube-shell parity retention (`BA-91`).

42. **Which older limitations were overcome?**
    **Three earlier limitations were bypassed within their stated bypass conditions:** (i) `BA-70`'s `D⁺(E(4); 2) ≤ 0.9` transition-floor barrier was unconditionally bypassed down to `0.878996330` via multi-bit occupancy and capped zero-run chains (`GF-210`); (ii) the exact `1/4 = 1/4` NAF equality for `E₊*(8)` in bases 4 and 8 was bypassed via clustered-source Paley–Zygmund NAF compression (`GF-209`); and (iii) Phase 37's `(TW)` and `(AG)` hypotheses for irrational cyclotomic dimension pairs were unconditionally discharged for bounded-weight single-prime combinations (`GF-211`), while equal pairs `α = β ∈ (0, 1)` were realized outside the frozen cyclotomic regime (`BA-79` intact).

43. **Which external mathematical results were genuinely applicable?**
    Published/established results used with explicit `inputs` attribution: Baker's linear forms in logarithms (`GF-207`), Zsigmondy (1892) / Bang (1886) primitive prime divisors (`GF-205`, `GF-206`), Størmer's theorem (1897) (`GF-204`, `GF-205`), Dias da Silva–Hamidoune (1994) (`GF-203`, `GF-204`), prime number theorem & Dirichlet's theorem (`GF-201`, `GF-203`, `GF-207`, `GF-212`), Billingsley (1972) stick-breaking (`GF-209`), Bourke–Hitchcock–Vinodchandran (2005) / Dai–Lathrop–Lutz–Mayordomo (2004) (`GF-197`, `GF-211`), Erdős–Turán (`GF-200`, `GF-211`), Vacca (1910) / Addison (1967) / Sondow–Zudilin (2006) (`GF-208`), Cellarosi–Sinai (2013) (`GF-201`), and the unrefereed preprint Bergelson–Downarowicz `arXiv:2506.12929` Prop. 4.9 / Thm 3.12 (`GF-197`, `GF-198`, priority explicitly credited).

44. **Which new results warrant manuscript preparation or independent human specialist review?**
    Recorded in [`papers/CANDIDATES.md`](../../papers/CANDIDATES.md) (no external submission performed): **Candidate A** (upgraded with `k ≥ 17/15`, `E₊*(8)` all `2^ℓ`, `E₊(8)` `ℓ ≥ 8`), **Candidate B** (upgraded with unconditional real/irrational cyclotomic pairs and equal square-packet pairs), **Candidate D** (upgraded with `D⁺(E(4); 2) ≤ 0.878996330`, `D⁺(E*(2); 2) ≤ 1 − 13 × 10^{-12}`, and `O_A(W^{-A})` run/carry moments), **Candidate C** (upgraded with the two-window `Ω(log T)` lower bound), and provisional Category 2 **Candidate F** (focused theorem paper on the regrouping dichotomy, first-order hex `π` fibre, rank-2 log closure, and kernel-verified CR-07 tail packing).

45. **How did Phase 38 advance each of the four permanent research objectives?**
    - **Objective 1 (Normality):** Kernel-verified binary normality of all CR-07 power-of-two block differences (`GF-199`), proved countable discrepancy/entropy normality transfer criteria (`GF-197`, `GF-200`), and proved `D_N(y + z) = O((log N)^{-1/2})` on an explicit non-grid full-support dense remainder (`GF-211`).
    - **Objective 2 (Nonnormality):** Lowered unconditional binary simple nonnormality to `E₊(2^k)` (`k ≥ 17`) and `E₊*(2^k)` (`k ≥ 15`), completed `E₊*(8)` in **every** base `2^ℓ` (`ℓ ≥ 2`), and lowered `E₊(8)` to every base `2^ℓ` (`ℓ ≥ 8`) (`GF-209`).
    - **Objective 3 (Quantifying digit distributions):** Shattered the `0.9` milestone with `D⁺(E(4); 2) ≤ 0.878996330` (`E(8) ≤ 0.821966245`, `E(16) ≤ 0.805660805`), established explicit `D⁺(E*(2); 2) ≤ 1 − 13 × 10^{-12}` and `O_A(W^{-A})` run/carry-moment decay (`GF-210`), unconditionally realized all real (including irrational) cyclotomic dimension pairs and all equal square-packet dimension pairs (`GF-211`), and added a two-window `Ω(log T)` lower bound for the cap-two field (`GF-212`).
    - **Objective 4 (Rigorous mathematical limitations):** Added 12 permanent barriers (`BA-80`–`BA-91`) rigorously excluding class-R rewrites, regrouping information gain, nested ray entropy approximation, naive moving-cutoff transfers, fixed-lattice CR-07 gauges, `S`-partitions of `e`, `M ≥ 8` dyadic subsets of `1/e`, first-order hex `π` pole removal, rank-2 log escapes, generalized `γ` harmonic skeletons, and cube-shell cubic Lambert sign removal.

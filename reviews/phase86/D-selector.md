# Phase 86 · D · EqualRate86 selector, cost and evidence review

*Independent AI review by kimi-k3.1-pro. Cross-model review is not independent human peer review. Finite computations certify only the instances evaluated. This review establishes no normality of an unchanged total and no benchmark status change.*

[Dispatch D and review rules](../../docs/phase86-dispatch.md#d--a-single-partition-for-equal-rate-sources) · [paper proof](../../notes/phase86/Mixed/README.md) · [selector](../../notes/phase86/Mixed/Selector.md) · [checks](../../notes/phase86/Mixed/Checks.md) · [Lean comparison](../../NormalityChecker/Phase86EqualRate.lean)

## 0. Verdict

**ACCEPT as a paper proof of the stated deterministic selector and its cold asymptotic cost, and ACCEPT the finite certificate for its disclosed finite scope.** I found no failed implication in the single-stream coverage, surrogate, potential, exposure, completion-count or bit-length arguments. `Selector.md` and `Checks.md` require no mathematical repair.

The strongest supported complexity statement is **polynomial bit time and space in the numerical query index**, with at most N<sup>2+o(1)</sup> phase visits per shell and polynomial bit cost per visit. It is not polynomial time in the binary input length, not an explicit polynomial degree, and not a production implementation or practical onset. The N<sup>2+o(1)</sup> count is not itself a total bit-operation bound.

The first unresolved mathematical implication remains the unchanged constant row: the present argument does not prove vanishing exponential averages for an unpartitioned total. The Lean file formalizes only four elementary real-algebra comparisons; it does not formalize the selector, its cost, the mesh estimate or any normality theorem.

| Item | Verdict | Evidence |
| --- | --- | --- |
| Exact pin and identity with `adb90c3e` | Pass | Git tree/blob identity, §1 |
| Total deterministic finite recursion and fixed-test coverage | Pass | §2 |
| One stream for all tests, clocks, patterns and fixed M | Pass | §§2–3 |
| Centered surrogate and true-prefix estimates | Pass | §3 |
| Exposure, completion and cold bit-cost asymptotics | Pass, with numerical-index qualification | §4 |
| Ordinary and optimized checker replay | Pass | §6 |
| Lean elaboration and axiom audit | Pass for four local lemmas only | §5 |
| Unchanged totals | Open | §7 |

## 1. Exact revision and isolation

Reviewed HEAD was `c322301126ba16509fbbe8bf44abfe3f0d421d71`. I read `AGENTS.md`, dispatch §D and the execution/challenge rules, then reviewed `Selector.md` and `Checks.md` against `README.md` §§1–6 and the common interface.

The target paths are identical at the requested commits:

~~~text
adb90c3e:notes/phase86/Mixed = f8b9a35e771a1d9696f97fd605f1718ee2175c28
c3223011:notes/phase86/Mixed = f8b9a35e771a1d9696f97fd605f1718ee2175c28
adb90c3e:NormalityChecker/Phase86EqualRate.lean = 97de6c190609e76ae4daf2eecdca13a66b708ea6
c3223011:NormalityChecker/Phase86EqualRate.lean = 97de6c190609e76ae4daf2eecdca13a66b708ea6
~~~

`git diff --exit-code adb90c3e c3223011 -- notes/phase86/Mixed NormalityChecker/Phase86EqualRate.lean` exited zero. Phase 85 receipt `b31fefe010ab5ae6dcbc1cef7b39563f664639c3` is an ancestor of `c3223011`.

Hail's private source `/home/eldernos/p85-coord-88ea2dba/final85` was at `b31fefe010ab5ae6dcbc1cef7b39563f664639c3` and did not contain the `c3223011` object. I therefore made a mode-700 `mktemp` copy, transferred only the binary Git patch between those two revisions for the seven target files, and applied it in the copy. The original HEAD and clean status were unchanged after the run. The temporary copy and transferred files were removed.

## 2. Totality and single-stream coverage

The recursion is total and deterministic. Label 1 is fixed to zero; later queries recompute complete earlier shells without changing their labels. Malformed strings and trailing bits are rejected. Starts, cuts, permutations, rational branches and lexicographic ties are all determined by exact integer or rational operations.

The coverage argument is sufficient:

* At shell r, at most r descriptions occur, each of length at most ⌊log₂r⌋. Every fixed valid description is included eventually and remains included. The condition M ≤ K is eventually satisfied for every fixed M.
* Every bounded integer pattern is eventually represented on labels below w by an assignment in [-K,K]. Patterns can differ by source and can be chosen after the stream; the proof inserts the realized finite restriction only after selection.
* The description carries the base, clock radix and rational order independently of the input sources. Thus a reduced proof presentation can select its needed clock without requiring the algorithm to discover that presentation or decide equality of real constants.
* Rational sources, packet orders, nonlinear polynomial/splice templates and endpoint variables all have finite codes. Clearing a fixed denominator over the field of totals produces an integer polynomial quotient; a nonzero denominator and sufficiently small splice threshold are chosen in the proof, not by a real-valued oracle in the program.
* All current test-prefix pairs enter the same potential Φ<sub>i</sub>. Taking fixed M before the limsup and then letting M increase therefore uses one output stream, not a diagonal sequence of relabelled streams.

No identity with LS-47 or any earlier computed labels is claimed or needed.

## 3. Surrogate and potential audit

For a fixed description and pattern height, truncating inputs and endpoints and approximating packet radicals gives O(2<sup>−N²</sup>) value error before multiplication by b<sup>n</sup>. Since b<sup>n</sup> < q<sup>3N</sup>, the turn error is o(1). The fixed splice template has bounded gradient on a box containing both exact and approximated arguments. Periodicity handles reduction across an integer wrap.

The π approximation, Taylor remainder and final component floors respectively cost less than 1/D, at most 1/D and at most √2/D. Hence |Û<sub>n</sub>−U<sub>n</sub>| = o(1) for each fixed test, uniformly over the histories and completions used by that test, while |Û<sub>n</sub>| ≤ 2 for every test. No precision assertion uniform over growing descriptions is needed.

For each test, only observations with s<sub>n</sub> < i ≤ t<sub>n</sub> change at step i. The change is A<sub>i,n</sub>−A<sub>i−1,n</sub>, has modulus at most four and averages to zero over the next uniform child. The lower average correctly undoes all choices after s<sub>n</sub>, and a straddling block is averaged over all permutations with its input truncated at u. Consequently the minimum potential is bounded by its average and the squared increments give

~~~math
Φ_i ≤ Φ_(i−1) + T′ C_r².
~~~

The counts close as written. With K = max(3,⌊r<sup>1/3</sup>⌋), w = ⌊K/3⌋ and d<sub>max</sub> = ⌊log₂r⌋,

~~~math
T′ ≤ r(r+1)(2K+1)^(w d_max),
log T′ = O(K (log(r+1))²) = o(r).
~~~

Also H ≤ K² and α<sup>−1</sup> ≤ log₂q = O(log(r+1)), so C<sub>r</sub> = O(K²log(r+1)) and C<sub>r</sub>√(NT′) = o(N). A grid gap costs O(N/r) = o(N), and replacing both surrogate averages by their true counterparts costs o(N) for a fixed test. This supplies exactly the centered input used by the paper proof, on the same selected history.

## 4. Deterministic asymptotic cost

The requirements in dispatch D2–D3 and the selector's own bounds are mutually consistent:

| Quantity | Bound used | Why it suffices |
| --- | --- | --- |
| Hidden blocks in a periodic window | 1 + 3H/(2w) = O(K) | M is fixed for each test; a universal constant would be invalid |
| Completions per average | (w!)<sup>O(K)</sup> = N<sup>o(1)</sup> | K²log K = o(r) |
| Greedy trials and test scanning | Nw! trials, T′ prefixes, O(Nlog(r+1)) observations | Gives N<sup>2+o(1)</sup> phase visits |
| Freezing loss at a fixed clock | q<sup>2H</sup>(1+h+2H)/N = o(1) | H = MK, h = O(r), K = o(r) |
| Mesh schedule at fixed q,M | q<sup>2MK</sup> ≤ √N eventually | Fixed exponential in K against N = 3<sup>r</sup> |
| Surrogate turn error | q<sup>3N</sup>2<sup>−N²</sup> = o(1) | Fixed test only; no uniform claim over descriptions |

Unary fields, degrees and term counts are O(log(r+1)). Integer powers through q<sup>3N</sup>, direct rational evaluation through N², binary radical search, denominator products, the fixed-depth splice and the O(r)-term π sum all have polynomial bit length and operation count in N. The final grid averages have common denominator dividing D(w!)<sup>B₀</sup>; using its square for scores retains polynomial numerator and denominator length. Rebuilding earlier shells through a query m preserves polynomial cold cost in m.

This comparison also confirms the scope limits: the claim is exponential in log m, supplies no explicit total degree or practical onset, and does not certify expression decisions in the totals. The checker does not implement this full enumeration.

## 5. Exact Lean scope

On Hail, `lake env lean NormalityChecker/Phase86EqualRate.lean` exited zero under Lean 4.36.0. I appended `#print axioms` for every declaration, not just the two listed in `Checks.md`. Each of `unit_power_gap`, `inverse_power_gap`, `freeze_prefactor` and `opposite_pair` reported exactly `[propext, Classical.choice, Quot.sound]`. The file contains no `sorry`, `admit`, new `axiom` or `unsafe` declaration.

The proved statements are precisely:

1. `unit_power_gap`: for 0 ≤ b ≤ a ≤ 1 and natural s, a<sup>s</sup>−b<sup>s</sup> ≤ s(a−b), including s = 0.
2. `inverse_power_gap`: for 0 < N ≤ m ≤ x, the normalized inverse-power difference is at most s(x−m)/N.
3. `freeze_prefactor`: **assuming** |m<sup>s</sup>R−c| ≤ D/N, derive |N<sup>s</sup>R−c(N/x)<sup>s</sup>| ≤ D/N+|c|s(x−m)/N.
4. `opposite_pair`: m²(1/m−1/(m+1))−1 = −1/(m+1) for m > 0.

These verify local finite comparisons only. The Laurent expansion premise, summation, moving mesh, conditional forecasts, selector correctness, asymptotic cost and normality conclusions remain paper arguments. No integrated build-unit or whole-project verification claim is supported by this standalone elaboration.

## 6. Finite checker audit and Hail replay

From the isolated copy's `notes/phase86/Mixed` directory I ran:

~~~sh
set -o pipefail
python3 -B checker.py | diff -u expected_output.txt -
python3 -B -O checker.py | diff -u expected_output.txt -
sha256sum checker.py expected_output.txt
~~~

Both runs exited zero with empty diffs under Python 3.14.4. The hashes were exactly those recorded in `Checks.md`:

~~~text
43cba5fd89eed9c6871bd45cd675f19989fd03c278c76a317a37b521cbbb727d  checker.py
5d2693aed9253174d665a36b91a761c06a7d079db7f56d8a2d329dccde6ffd5f  expected_output.txt
~~~

The implementation uses explicit `require` exceptions, so optimization does not remove its checks. The saved four lines agree with the code: 4,168 retained observations, 180 freezing comparisons, grid denominator 256 with Taylor degree 24, 378 node-component comparisons and minimizers 0,0,1,0,1.

The small tree meaningfully tests overlapping lower histories, undoing candidate choices, full-leaf versus local forecasts and exact greedy scores. The all-label pattern is a constant-row control, and omitting the full intercept fails every enumerated unwrapped head comparison. The opposing-pair cases check the required drop to order two. Artificial N = 81, K = 6, w = 2, two observations and selected tests are finite evidence only; they neither exercise the production schedule at scale nor establish the asymptotic estimates.

## 7. First gap and repairs

**First open implication.** For an exhaustive constant pattern, the combined source row is its unchanged total and the current forecast has modulus one. No claim in the reviewed files supplies a vanishing average for that row. Proper-union approximations cannot close this gap because they have no onset uniform over the labels used by arbitrary finite prefixes.

**Required repair for that open result:** a genuinely new constant-row estimate (or a different theorem with explicitly reduced scope). The present potential, proper-union controls, finite tree and four Lean lemmas cannot supply it.

**Repairs required to the reviewed selector/checks:** none. As a nonblocking editorial safeguard, the opening phrase “polynomial-time selector” in `README.md` should always retain the qualification made precise in `Selector.md`: polynomial in the numerical index, not in its binary length.

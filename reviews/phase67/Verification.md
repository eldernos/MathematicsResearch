# Phase 67 verification receipt

**Pass on Hail for the standalone mathematical commit** [cf0518968661cce579c2099689fb2188149928b0](https://github.com/eldernos/MathematicsResearch/tree/cf0518968661cce579c2099689fb2188149928b0/reviews/phase67), tree `b810759d845e99e1511571f842082cf6946c457c`. The following receipt commit changes only this file and the [checkpoint](CHECKPOINT.md). It does not modify the mathematical inputs. Remote CI is independent of these results.

## Inputs and scope

The phase branch starts at the Phase 65 receipt `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd`. Its parent is `3d6cdd17fec4052534dc342a7fe4e061d44367da`, tree `6b0dec6c28d6caa043b6a0bcb71553fdcfe98ccd`. Remote main and the merge base at intake were `0d3d79ae960faf15d0d405b69c10f8a70c760d14`. Main was behind this line. The receipt differed from the mathematical input only in the Phase 65 verification and checkpoint notes. All 65 manifest entries in the separate Phase 66 archive matched the loose files. The six earlier Lean source hashes matched its log. No standalone Phase 66 module was imported or newly replayed here. See [input pins and retrieval](Integration-plan.md).

The direct request to commit and push applies to the review package. The files are under `reviews/phase67/` only. No production Lean statement, generated index, registry, benchmark or archived paper changed. All production files in the frozen checkout were compared against the verified parent. No external formalization was independently rebuilt. Cross-model review is internal AI review and is not independent human peer review.

## Verification record

* Isolated Linux checkout on Hail, Lean 4.36.0, mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Python 3.14.4. The final source tree was clean before and after the checks. The Lean environment resolved each imported project module to that checkout. The new oleans were built in a separate temporary directory.
* Four standalone sources compiled and passed individual leanchecker replays. All 49 printed axiom reports use only subsets of propext, Classical.choice and Quot.sound. The source scan and replay found no added axioms or admitted proofs. The [decision ledger](Claims.md) distinguishes the checked statements from their paper applications. In particular the probability interpretation of the Markov recursions and the order-theoretic corollary of the digit lemmas remain on paper.
* All 13 Python programs ran under `python3 -I -B` and `python3 -I -B -O`. Both executions exited zero for each, with byte-identical outputs and empty stderr. The transcript lists the exact argument ranges, source digest, the two output digests and both stderr digests. The finite modular cycles in the root proof exhaust residue states. The separate digit scans are finite measurements only.
* The [full baseline log](V/baseline.log) records 393 passed tasks using `VERIFY_JOBS=8 nice -n 12 bash scripts/verify.sh` on the unchanged production input at the parent, exit zero. The standard tier excludes 501 optional phase verifiers. It was not rerun wholesale after adding the standalone directory. At the frozen commit the specific rechecks below and the complete standalone suite all passed.
* The frozen checkout passed `lake build` (9,242 jobs), `lake env lean Audit.lean`, and `lake env lean scripts/readme_theorems.lean` (4,113 public declarations). The production declaration index remains unchanged.
* The portal, occurrence benchmark, barrier, inventory and manuscript checks exited zero. They covered 744 registry entries, 485 portal Markdown files, 28 occurrence rows, all 744 inventory records and the 15 manuscript source companions, hashes, pins and history. Nonfatal pre-existing portal warnings include missing input annotations on mixed-evidence rows and the GF-526 audit-reference warning. The standalone review notes are outside the production portal.
* The site reference, catalogue, learning and site tests passed with their configured skips. The strict site build generated 799 files. The private-path error printed during the negative glossary fixture is expected. There were no changed production README equations to render.
* [The preliminary log](V/standalone.log) predates the final root sieve and the removal of an extra blank line in two files. The transcript below controls all final source hashes. The superseded exploratory cofactor search was replaced by integer binary search with complete boundary coverage, and the final replay includes the revised script.

## Replay

Use the frozen checkout and its pinned dependencies on Hail. The package can also be extracted outside the repository next to that checkout. After building the dependencies, from the repository root run

```sh
lake build
lake env lean Audit.lean
lake env lean scripts/readme_theorems.lean
bash reviews/phase67/V/replay.sh "$PWD"
python3 -B scripts/portal.py check
python3 -B scripts/occurrence_benchmarks.py check
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/phase38_validate_inventory.py
python3 -B papers/check_release.py --require-all --require-reviews --verify-pins --verify-history
python3 -B scripts/test_reference.py
python3 -B scripts/test_catalogue.py
python3 -B scripts/test_site_learn.py
python3 -B scripts/test_site.py
python3 -B scripts/site.py build --strict --out ../sitecheck
```

For an extracted copy, replace the replay script path with its extracted location. The ZIP adds SHA256SUMS covering every delivered file except itself. From inside the extracted Phase67 directory run `sha256sum --check SHA256SUMS`. The archive digest is reported separately so it does not enter its own hash.

## Final standalone transcript

Raw stdout SHA-256 is `12513caf81e655892d2d14b1abd3326d58d41c6561b5bb09086032721ca3aa1a`. The final command returned zero.

<details>
<summary>Source hashes, resolved imports, axiom reports, replay outcomes and exact checker outputs</summary>

```text
Input, toolchain, mathlib
cf0518968661cce579c2099689fb2188149928b0
b810759d845e99e1511571f842082cf6946c457c
fc4f59e577feb1a4956671bc04ac18aaaf8cd842
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
Python 3.14.4
Lean A/Suffix.lean
0a1c91349412bc52e35df6a87c975117dddc2c8185f39f41f901356461b30463  Suffix.lean
  resolved Init.olean
  resolved Init.olean
  resolved NormalityChecker/ClassicalDigitObstructions.olean
  resolved NormalityChecker/ClassicalDigitObstructions.olean
  resolved NormalityChecker/Phase56ClassicalRecurrence.olean
  resolved NormalityChecker/Phase56ClassicalRecurrence.olean
  resolved Mathlib/Tactic.olean
lean -o Suffix.olean Suffix.lean
'Phase67.Suffix.countOnes_stable' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.increment_allows_omission' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.decrement_allows_omission' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.suffix_eq_wordCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.doubledWidth_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.padePrefix_eq_div' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.padePrefix_signed_neighbor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.pade_band_count_stable' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.pade_two_ones_force_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.pade_omission_forces_language' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.padeCount_eq_countOnes_div' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.padeCount_unbounded_iff_recurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.padeCount_two_unbounded_iff_outer_recurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.padeCount_one_unbounded_iff_middle_recurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Suffix.padeCount_one_two_unbounded_iff_full_alphabet' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
lean exit 0
leanchecker Suffix
leanchecker exit 0
Lean R4/Peeling.lean
4bdd06d3a01405d815ab4e91f7c9da423f7d18bc845f3415348597862a74d97d  Peeling.lean
  resolved Init.olean
  resolved Init.olean
  resolved NormalityChecker/ConvergenceDynamics.olean
  resolved NormalityChecker/LambertDisjunctivity.olean
  resolved Mathlib/Tactic.olean
lean -o Peeling.olean Peeling.lean
'Phase67.Peeling.left_peel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Peeling.no_intermediate' depends on axioms: [propext, Classical.choice, Quot.sound]
lean exit 0
leanchecker Peeling
leanchecker exit 0
Lean R/General.lean
8bd591c24b1b2b42802dd2c0b239253ea641a7db50a54f8afe83ba5988eeec61  General.lean
  resolved Init.olean
  resolved Init.olean
  resolved Mathlib/Topology/Instances/EReal/Lemmas.olean
  resolved Mathlib/Analysis/SpecialFunctions/Pow/Real.olean
  resolved Mathlib/NumberTheory/Real/GoldenRatio.olean
  resolved Mathlib/Order/Interval/Finset/Nat.olean
  resolved Mathlib/Data/Nat/ModEq.olean
  resolved Mathlib/Data/Fintype/Pi.olean
  resolved Mathlib/Tactic/FieldSimp.olean
  resolved Mathlib/Tactic/Linarith.olean
  resolved Mathlib/Tactic/LinearCombination.olean
  resolved Mathlib/Tactic/Positivity.olean
  resolved Mathlib/Tactic/Ring.olean
lean -o General.olean General.lean
'Phase67.General.match_excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.aperiodic_of_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.match_iff_le_L' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.H_ceiling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.H_sublinear' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.envelope_sublinear' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.cluster' depends on axioms: [propext, Quot.sound]
'Phase67.General.finite_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.logarithmic_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.variable_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.density_of_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.truncation_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.lower_of_density' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.lower_iff_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.lower_iff_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.digit_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.match_approximation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.match_real_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.lower_of_rational_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.density_of_rational_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.small_error_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.quadratic_ceiling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.lower_of_constant_ceiling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.quadratic_density' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.sqrt_two_density' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.golden_density' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.quadratic_logarithmic' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.earliest_spacing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.proportional_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.General.proportional_density' depends on axioms: [propext, Classical.choice, Quot.sound]
lean exit 0
leanchecker General
leanchecker exit 0
Lean V/Memory.lean
16e5929df906c2b552fb655669b166e5e28de77e95e24251b5131d2ddec6fe68  Memory.lean
  resolved Init.olean
  resolved Init.olean
  resolved Mathlib/Analysis/SpecificLimits/Basic.olean
  resolved Mathlib/Tactic/Linarith.olean
  resolved Mathlib/Tactic/NormNum.olean
lean -o Memory.olean Memory.lean
'Phase67.Memory.envelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase67.Memory.maximumError' depends on axioms: [propext, Classical.choice, Quot.sound]
lean exit 0
leanchecker Memory
leanchecker exit 0
PASS standalone Lean
python3 -I -B D/certificate.py
5bec17e1fe563f86f4d7641ebe74897bf3930adcdfaee945d7bd073f5b95c12d  D/certificate.py
exit 0
python3 -I -B -O D/certificate.py
exit 0
d6b7f8e0d261dbd611376b92c28fa22741d4202eb91b39912b57d1fe216e715b  plain
d6b7f8e0d261dbd611376b92c28fa22741d4202eb91b39912b57d1fe216e715b  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
coefficients 768
coverage 1
diagonal 108
entry 216
input cross-check 9
interpolation checks 576
marginal 9
memory loss 9
pair balance 144
pair margins 36
quarter contacts 36
reference grid 9216
strict coefficients 327
total 9
uniform contacts 192
PASS
PASS D/certificate.py
python3 -I -B D/memory.py
2eec0009a498394a735a242db9c3af7c9aab0881f0956133478307334d24232f  D/memory.py
exit 0
python3 -I -B -O D/memory.py
exit 0
076b3133115ea1dbbf3072d14dfb38016f8afbc9cd8ba87e8d0bfc974691c7d5  plain
076b3133115ea1dbbf3072d14dfb38016f8afbc9cd8ba87e8d0bfc974691c7d5  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
coverage 1
grid 30720
hidden balance 234
one-step continuation 30
pairs 480
perturbation 30
positive mass 30
row 234
short continuation 114
stable continuation 216
total 30
PASS
PASS D/memory.py
python3 -I -B E/e_checks.py full
8eb4061d52f19ecc3da06d940f68ce9e40507e6a870328bb09a9b5095fe8cef2  E/e_checks.py
exit 0
python3 -I -B -O E/e_checks.py full
exit 0
dee80a15b398eded248a8d78851467b25bd5d5d8dfb28cfd26cc6e76368882f6  plain
dee80a15b398eded248a8d78851467b25bd5d5d8dfb28cfd26cc6e76368882f6  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
mode full NBITS 20000
sha256(e bits, fractional part, N=20000) = 7f921bfaaf8ac76e944ce4b861dbb0eb42e78834af095b9fd61a456c6914a03f
first 40 fractional bits: 1011011111100001010100010110001010001010
Pade table length 958 bits of last Q 10010
B1 Pade determinant / sign / error checks: 2869
B2 v_2(Q_k-Q_l)=1+v_2(k-l) for k=l mod 4, 0<=k<l<1200: 179400 pairs tested
B2 negative control: off-class pairs violating the formula: 360000 of 540000
C: number of binary changes of e below 20000 = 9925
C summary (pairs tested, pairs in shadow regime T>=2u+6) by distance r: {1: (9922, 0), 2: (9921, 3), 3: (9920, 3), 4: (9919, 3), 5: (9918, 3)}
C: shadow-regime pairs in true e (u>=2) are only at tiny u; no large-u instance exists in range
D1 doubling-block telescoping inequality: 20000 random sequences
D2 thinning lemma (exhaustive over subsets of {1..13}, s=2,3,4): 49146 cases
E model: every index 45..100 has a centered residue of size <= 2^9 modulo 2^200
E model: isometry v_2(q_k-q_l)=1+v_2(k-l) still holds for 364 same-class pairs
E (this is the obstruction: the isometry sees only about log2(K)+3 low bits of Q_k, k<=K)
F hybrid control (e prefix 300 bits, then runs ceil(0.45 t)): 642 pairs, algebraic identities all pass
F e-box |beta'|^2 < 9*2^(v-g'): holds for 606 pairs, fails for 36 pairs; first failing (v,u,g',T,r) = (300, 299, 135, 435, 1)
F rows (u,v,g',T,kappa,G=v-u,bits|beta'|,bits(box),box ok) for shadow-regime r=1 pairs past the prefix:
    (435, 631, 284, 915, 68, 196, 781, 175, False)
    (631, 915, 412, 1327, 93, 284, 1273, 253, False)
    (915, 1327, 598, 1925, 127, 412, 1983, 366, False)
    (1327, 1925, 867, 2792, 174, 598, 3015, 531, False)
    (1925, 2792, 1257, 4049, 239, 867, 4511, 769, False)
    (2792, 4049, 1823, 5872, 329, 1257, 6681, 1115, False)
    (4049, 5872, 2643, 8515, 453, 1823, 9819, 1616, False)
G true e below 20000: max gap 16, max g/t (t>=64) = 1/11, min t-g (t>=32) = 30
G changes below N: 9925  (N/2 = 10000): floor(log2 N) = 14
G #{j: t_j>=64, g_j >= 1/16 t_j} = 2 of 9883
G #{j: t_j>=64, g_j >= 1/8 t_j} = 0 of 9883
G #{j: t_j>=64, g_j >= 1/4 t_j} = 0 of 9883
RESULT pass=899735 fail=0
PASS E/e_checks.py
python3 -I -B LP/check.py
c957b410efb03bbda6c75297694fd764d9666642cddb35f8f9e611468cb72971  LP/check.py
exit 0
python3 -I -B -O LP/check.py
exit 0
03157de344948254119acd201c05bedec8b26efa7e0fcc34d3ecff8036223e11  plain
03157de344948254119acd201c05bedec8b26efa7e0fcc34d3ecff8036223e11  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
geometry grids=18563 threshold_instances=111378 passed
log2 head_pairs=4560 prime_survivals=57861 shared_cancellations=320 fresh=43805 binary=0
log2 rho=1/8 certified_edges=3434 optima=[8, 16, 32, 48] exhibited=[8, 16, 32, 48]
log2 rho=1/4 certified_edges=2261 optima=[8, 16, 32, 48] exhibited=[8, 16, 32, 48]
log2 rho=1/3 certified_edges=1503 optima=[8, 16, 30, 48] exhibited=[8, 16, 30, 48]
pi head_pairs=4560 prime_survivals=92529 shared_cancellations=385 fresh=69394 binary=4555
pi rho=1/8 certified_edges=3395 optima=[8, 16, 32, 48] exhibited=[8, 16, 32, 48]
pi rho=1/4 certified_edges=2277 optima=[8, 16, 32, 48] exhibited=[8, 16, 32, 48]
pi rho=1/3 certified_edges=1510 optima=[8, 15, 32, 48] exhibited=[8, 15, 32, 48]
all exact checks passed
PASS LP/check.py
python3 -I -B Q/sieve.py
f509e172310babe9f1231c4d0cc82270f09c4ed76faf83d9137fa11d01862f00  Q/sieve.py
exit 0
python3 -I -B -O Q/sieve.py
exit 0
c540d3a085544e767a67b34919b6febfbb7b4aebf1a2c30cfb8bcb30658c1afd  plain
c540d3a085544e767a67b34919b6febfbb7b4aebf1a2c30cfb8bcb30658c1afd  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
norm 7 (3, 1) 657 period 36 survivors [9, 648]
norm 7 (3, 1) 1971 period 36 survivors []
norm 7 (5, 3) 657 period 36 survivors [9, 648]
norm 7 (5, 3) 1971 period 36 survivors []
Lucas 183 period 60 survivors [3, 123]
Lucas 1647 period 180 survivors []
c,A 0 2 loss 0 sole exception through 4000 [1]
c,A 0 2 loss 1 sole exception through 4000 [2]
c,A -1 1 loss 0 sole exception through 4000 [1]
c,A -1 1 loss 1 sole exception through 4000 [2]
PASS
PASS Q/sieve.py
python3 -I -B Q/verify_q.py
0aaa7f78fd7c4d834d871bd3264ef9d42ce1463716420bc2c68fc290c3ad67c8  Q/verify_q.py
exit 0
python3 -I -B -O Q/verify_q.py
exit 0
a50c213314d5eb295a4113902f2de4f26c7f6b589d055518005eb58bb4405f64  plain
a50c213314d5eb295a4113902f2de4f26c7f6b589d055518005eb58bb4405f64  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
PHASE67_Q_VERIFY_PASS
support_margin_at_1.9862=18465445452956255280937631670989164669076242315316390557296679/12061205143036111973514124656625762589335441589355468750000000000
candidate_d_mod4_checked_400={'sqrt2': (2, 1, 261), 'phi': (1, 1, 281), 'sqrt5': (4, 1, 250)}
even_jump_phi_max_anchor=82 max_depth=44 peak_width=11 sqrt2_cut42=696
phi_dyadic_W512=10 sidon_4096_size=46 sidon_max_col=2
pell_s2_erasures=[(5, 7, -1), (7, 11, -1), (13, 20, -1)] fib_s1_zero_both=[(15, 12)] fib_s1_erasures=[(13, 11, -1), (14, 12, 1)]
reflected_zero_carries_512 sqrt2=[1, 4, 6, 9, 10] phi=[5, 12, 21]
PASS Q/verify_q.py
python3 -I -B R4/r4_arith.py 400 150 1500 1500
7a21022ded924bfbf3bb5f0c37187f6858432bb98197e67653bb7f13095d015c  R4/r4_arith.py
exit 0
python3 -I -B -O R4/r4_arith.py 400 150 1500 1500
exit 0
1be112f85a900a8623f5e326eb7473b368f2cd49896dcf832857585e73fd5c23  plain
1be112f85a900a8623f5e326eb7473b368f2cd49896dcf832857585e73fd5c23  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
A: rows t<400: factorial sums (t<80), odd E,Q, gcd(E,Q)=1, det=2(-1)^k: ok
B: primes <= 150: Pade-unit (divide no Q_t, exact period proof):
    [2, 3, 5, 17, 19, 23, 29, 37, 43, 47, 53, 59, 61, 67, 73, 83, 89, 109, 113, 127, 131, 137, 139, 149]
   non-unit (period in t, first zero indices t):
    l=7 period=14 first zeros t=[2, 4, 9, 11]
    l=11 period=22 first zeros t=[4, 6, 15, 17]
    l=13 period=26 first zeros t=[4, 8, 17, 21]
    l=31 period=62 first zeros t=[13, 17, 44, 48]
    l=41 period=82 first zeros t=[15, 25, 56, 66]
    l=71 period=142 first zeros t=[3, 67, 74, 138]
    l=79 period=158 first zeros t=[39, 118]
    l=97 period=194 first zeros t=[37, 59, 134, 156]
    l=101 period=202 first zeros t=[19, 32, 68, 81]
    l=103 period=206 first zeros t=[43, 59, 146, 162]
    l=107 period=214 first zeros t=[52, 54, 159, 161]
C: 1<=t<400: sign(Q_t e - E_t) = (-1)^t; 1/(2t+2) < c_t < 1/(2t+1/2); c_t > 1/(4t+3): ok
D: radix coincidences b^j-b^i = g Q_t (2<=t<1500, g^2 c_t < b^2); all i for t<400, proven-admissible i for t>=400:
   cross-check: proven-admissible window == exhaustive search on 5970 (b,t) cases
   b  t  i  j      g  iota  b|p   floor(10000*g^2c_t)
   2  2  0  3      1    0  False 1958
   2  2  1  4      2    0  True  7832
   2  2  2  5      4    0  True  31329
   4  2  0  3      9    0  False 158605
   6  2  0  2      5    0  False 48952
   7  2  1  2      6    1  False 70491
   8  2  0  1      1    0  False 1958
   8  2  0  2      9    0  False 158605
   8  2  1  2      8    0  True  125318
   13  2  0  2     24    0  False 1127863
   14  2  1  2     26    1  False 1323672
   15  2  0  1      2    0  False 7832
   15  2  0  2     32    0  False 2005090
   15  2  1  2     30    0  True  1762286
E: base 2, X=1500: E_b(X,K) for K=0..12: [2, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
   earliest offsets tested=9; earliest witnesses with i>=1 all satisfy d_i != d_j: 7; negative control (non-earliest i>=1 pairs with d_i=d_j, L>=1): 221
   max overshoot of earliest NONcoincident witnesses with j>=40 (finite measurement): -132
   earliest coincident witnesses (n,i,j,L,overshoot,t,g): [(2, 0, 3, 4, 1, 2, 1)]
   offsets j<=X with max_i L(i,j) - j >= 1: [(3, 1)]
E: base 3, X=1500: E_b(X,K) for K=0..12: [0, 1, 3, 3, 3, 3, 3, 3, 4, 5, 6, 6, 6]
   earliest offsets tested=7; earliest witnesses with i>=1 all satisfy d_i != d_j: 6; negative control (non-earliest i>=1 pairs with d_i=d_j, L>=1): 62
   max overshoot of earliest NONcoincident witnesses with j>=40 (finite measurement): -62
   earliest coincident witnesses (n,i,j,L,overshoot,t,g): []
   offsets j<=X with max_i L(i,j) - j >= 1: []
E: base 4, X=1500: E_b(X,K) for K=0..12: [0, 0, 1, 1, 1, 1, 2, 3, 3, 3, 3, 3, 4]
   earliest offsets tested=9; earliest witnesses with i>=1 all satisfy d_i != d_j: 9; negative control (non-earliest i>=1 pairs with d_i=d_j, L>=1): 87
   max overshoot of earliest NONcoincident witnesses with j>=40 (finite measurement): -35
   earliest coincident witnesses (n,i,j,L,overshoot,t,g): []
   offsets j<=X with max_i L(i,j) - j >= 1: []
E: base 6, X=1500: E_b(X,K) for K=0..12: [0, 0, 0, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2]
   earliest offsets tested=5; earliest witnesses with i>=1 all satisfy d_i != d_j: 5; negative control (non-earliest i>=1 pairs with d_i=d_j, L>=1): 1
   max overshoot of earliest NONcoincident witnesses with j>=40 (finite measurement): -57
   earliest coincident witnesses (n,i,j,L,overshoot,t,g): []
   offsets j<=X with max_i L(i,j) - j >= 1: []
E: base 10, X=1500: E_b(X,K) for K=0..12: [0, 1, 2, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
   earliest offsets tested=3; earliest witnesses with i>=1 all satisfy d_i != d_j: 3; negative control (non-earliest i>=1 pairs with d_i=d_j, L>=1): 5
   max overshoot of earliest NONcoincident witnesses with j>=40 (finite measurement): -487
   earliest coincident witnesses (n,i,j,L,overshoot,t,g): []
   offsets j<=X with max_i L(i,j) - j >= 1: []
E: base 7, X=1500: E_b(X,K) for K=0..12: [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2]
   earliest offsets tested=5; earliest witnesses with i>=1 all satisfy d_i != d_j: 5; negative control (non-earliest i>=1 pairs with d_i=d_j, L>=1): 5
   max overshoot of earliest NONcoincident witnesses with j>=40 (finite measurement): -70
   earliest coincident witnesses (n,i,j,L,overshoot,t,g): []
   offsets j<=X with max_i L(i,j) - j >= 1: []
RESULT: all checks passed
PASS R4/r4_arith.py
python3 -I -B Reviews/construction.py
206885b83c5290d00b7e9c4e852cb8e1ae8b36db7883b8ff96a69b0e0ab0df1a  Reviews/construction.py
exit 0
python3 -I -B -O Reviews/construction.py
exit 0
aa5860b1cf0615eff8142ff948f81929e4c87cb13d315bd79dfce49e62870e6e  plain
aa5860b1cf0615eff8142ff948f81929e4c87cb13d315bd79dfce49e62870e6e  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
prefix 10225 08c57a1222c1e7748e8373c9a2fcfe22a63faac6ea8b669333a7d532b078ca53
pairs 52270200 max truncated L-d 9
delta 1 10 X 2547 actual 450 planted 405
delta 1 4 X 2547 actual 1003 planted 953
delta 49 100 X 2547 actual 1665 planted 1610
delta 1 2 X 2547 actual 1693 planted 1636
delta 3 4 X 2547 actual 2180 planted 2118
PASS Reviews/construction.py
python3 -I -B Reviews/even.py
abe7b6fff4cf90fc056890819315b8cbc9245871f50545d46053c62b8973b376  Reviews/even.py
exit 0
python3 -I -B -O Reviews/even.py
exit 0
c0f3f708a6fa5e049a0deb07c5940f1c90761af03010bde0cb050a53029d20d7  plain
c0f3f708a6fa5e049a0deb07c5940f1c90761af03010bde0cb050a53029d20d7  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
Base 4 endpoint inequalities: 96
Bases 6 through 100: 384 examples, 284928 endpoint inequalities
PASS Reviews/even.py
python3 -I -B T1/candidate_a_check.py
f646e4ae2b3afb4eb68b6ab92bbec9acf8b2bd8c2d05cfaec247fbad513f9ba2  T1/candidate_a_check.py
exit 0
python3 -I -B -O T1/candidate_a_check.py
exit 0
3bcd9a71a0bf814736a68cad085ca1b2621ba7a564c1200c91a21eb5598d8dbe  plain
3bcd9a71a0bf814736a68cad085ca1b2621ba7a564c1200c91a21eb5598d8dbe  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
KMAX=90  factorial-series terms=900
factorial formulas, determinant, error sign (-1)^k, strict error: checked k<=KMAX
carry lemma: exhaustive, widths 0..7, n < 3^(L+1)+2
s=1: rows with B != A: 48; suffix-count 1->0 among them: 0; last-trit-1 false positives: 12
   k=3 m=9 B=A-1 pivot A-trit=2 B-trit=1 trailing-run=0 ones(A)=4 ones(B)=5
   k=5 m=20 B=A-1 pivot A-trit=2 B-trit=1 trailing-run=0 ones(A)=9 ones(B)=10
   k=6 m=25 B=A+1 pivot A-trit=0 B-trit=1 trailing-run=0 ones(A)=10 ones(B)=11
   k=7 m=31 B=A-1 pivot A-trit=1 B-trit=0 trailing-run=0 ones(A)=14 ones(B)=13
s=2: rows with B != A: 57; suffix-count 1->0 among them: 0; last-trit-1 false positives: 18
   k=6 m=25 B=A+1 pivot A-trit=1 B-trit=2 trailing-run=0 ones(A)=8 ones(B)=7
   k=7 m=31 B=A-1 pivot A-trit=2 B-trit=1 trailing-run=0 ones(A)=9 ones(B)=10
   k=8 m=37 B=A+1 pivot A-trit=0 B-trit=1 trailing-run=0 ones(A)=10 ones(B)=11
   k=9 m=44 B=A-1 pivot A-trit=2 B-trit=1 trailing-run=3 ones(A)=13 ones(B)=14
max v3(factorial term) vs doubled-scale exponent m (s=1):
   k=10 m=51 max_v3=6
   k=20 m=126 max_v3=10
   k=40 m=300 max_v3=19
   k=80 m=698 max_v3=40
FAILURES: 0
PASS T1/candidate_a_check.py
python3 -I -B T2/check.py
2936785f3ee11e28501da064a802ed71d278793caaa3f8964ee33aa95bc38e02  T2/check.py
exit 0
python3 -I -B -O T2/check.py
exit 0
ccf963f21fbf354af65daae241e3c82807087b7d174eb2f4488cbb2d0d554971  plain
ccf963f21fbf354af65daae241e3c82807087b7d174eb2f4488cbb2d0d554971  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
lattice cases 19800 including exact endpoint and strict-tail controls
first uniqueness depths for k=10,20,40,80 and M=1,6,36 [[4, 4, 4], [9, 8, 8], [17, 17, 17], [35, 35, 35]]
initialized cuts k=2..40, trit counts [(0, 681), (1, 951), (2, 1124)]
small joint control (7, 1, 6, 1, 2) middle-half pairs 24 of 27
joint (8, 1, 6, 1, 2) pairs 27 true prefix 1 late 0 and 1 followed by zeros (10071439, 869958529) (10082317, 865121791)
joint (10, 2, 6, 2, 2) pairs 81 true prefix 3 late 0 and 1 followed by zeros (10622818205, 1082998058577) (10622797655, 1093747065933)
common interval: anchors 8 and 30, second (r,p) (160615517180861804607941186969551568744881779131, 52918920765110842452059617768966899416233347113473)
short resonances k=2..15 at exponents 1/5 []
least-lift control k=3 m=0 r=1 p=2 gives zero predecessor without mod 6
packing checks 3119 resonant boxes rejected 1965
wrong determinant sign, variable translates, endpoint and unit controls passed
PASS T2/check.py
python3 -I -B V/independent.py
2efd10d750bfef4206168ee57cbc409fed6cbcbcca75d39d80562baf6558917b  V/independent.py
exit 0
python3 -I -B -O V/independent.py
exit 0
ed19f7b6f1470a784062dbb402615dbbdd98b02753319232763b405497700ef4  plain
ed19f7b6f1470a784062dbb402615dbbdd98b02753319232763b405497700ef4  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
widths 0..9 incl both wraps and empty 59048
A s, counts k=0..160 1 {'absent': 1, -1: 52, 1: 43, 0: 65} k,m,last ≤14 true/rational shown as A then B {'carry': (2, 5, '20102', '20110'), 'false-positive': (7, 31, '10122221020111', '10122221020110'), 'borrow': (9, 44, '02122220121000', '02122220120222')}
A s, counts k=0..160 2 {'absent': 1, -1: 40, 1: 61, 0: 59} k,m,last ≤14 true/rational shown as A then B {'false-positive': (2, 4, '1021', '1022'), 'borrow': (9, 44, '12022211012000', '12022211011222'), 'carry': (14, 79, '22200101122212', '22200101122220')}
B k=2..35 all backward depths, M=1,6,30,216 595
D c,A, first 600 digits 0 2 [(0, 208), (1, 189), (2, 203)]
D c,A, first 600 digits -1 1 [(0, 197), (1, 221), (2, 182)]
F exhaustive earliest positive-start checks b=2,3,4 lengths 2..8 95874
PASS V/independent.py
python3 -I -B X/checks.py
0da1ce74a09f3869be0c4a7e5fe9bd8f0c75befef4abbdcf1cfa28db209c70b1  X/checks.py
exit 0
python3 -I -B -O X/checks.py
exit 0
92c6a28c824f5fad3acd4fd636566e173c2d33c5e296d4b74a4b675190e815ee  plain
92c6a28c824f5fad3acd4fd636566e173c2d33c5e296d4b74a4b675190e815ee  opt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  err
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  opterr
golden cylinder deficit
golden base 3 quotients 1 depth 0 split 0/2 denom 1
golden base 3 quotients 2 depth 0 split 1/2 denom 2
golden base 3 new digits at quotients 3: [1]
golden base 3 quotients 3 depth 1 split 1/2 denom 6
golden base 3 new digits at quotients 4: [2]
golden base 3 new digits at quotients 5: [1]
golden base 3 quotients 6 depth 3 split 1/2 denom 104
golden base 3 new digits at quotients 8: [2, 0]
golden base 3 new digits at quotients 9: [0]
golden base 3 new digits at quotients 10: [1]
golden base 3 N=41 final_depth 34 productive_steps 26 bound 40
golden base 4 quotients 1 depth 0 split 0/2 denom 1
golden base 4 quotients 2 depth 0 split 2/3 denom 2
golden base 4 quotients 3 depth 1 split 0/1 denom 6
golden base 4 quotients 6 depth 3 split 1/3 denom 104
golden base 4 N=41 final_depth 26 productive_steps 20 bound 40
golden base 5 quotients 1 depth 0 split 0/3 denom 1
golden base 5 quotients 2 depth 0 split 2/4 denom 2
golden base 5 quotients 3 depth 0 split 2/3 denom 6
golden base 5 quotients 6 depth 2 split 1/2 denom 104
golden base 5 N=41 final_depth 23 productive_steps 18 bound 40
golden base 8 quotients 1 depth 0 split 0/4 denom 1
golden base 8 quotients 2 depth 0 split 4/6 denom 2
golden base 8 quotients 3 depth 0 split 4/5 denom 6
golden base 8 quotients 6 depth 2 split 3/6 denom 104
golden base 8 N=41 final_depth 17 productive_steps 15 bound 40
golden base 10 quotients 1 depth 0 split 0/5 denom 1
golden base 10 quotients 2 depth 0 split 5/8 denom 2
golden base 10 quotients 3 depth 0 split 5/6 denom 6
golden base 10 quotients 6 depth 1 split 1/2 denom 104
golden base 10 N=41 final_depth 16 productive_steps 12 bound 40
golden base 16 quotients 1 depth 0 split 0/8 denom 1
golden base 16 quotients 2 depth 0 split 8/12 denom 2
golden base 16 quotients 3 depth 0 split 8/9 denom 6
golden base 16 quotients 6 depth 1 split 13/15 denom 104
golden base 16 N=41 final_depth 13 productive_steps 12 bound 40
hand golden interval (3/2, 2) length 1/2 base 3 fractional depth 0 digits 1 and 2
square-root comparison
sqrt2 base 3 N=31 final_depth 47 productive_steps 22 exceeded_one_per_quotient True
sqrt2 base 4 N=41 final_depth 50 productive_steps 32 exceeded_one_per_quotient True
sqrt2 base 5 N=41 final_depth 43 productive_steps 27 exceeded_one_per_quotient True
sqrt2 base 6 N=26 final_depth 24 productive_steps 21 exceeded_one_per_quotient False
sqrt2 base 8 N=26 final_depth 21 productive_steps 16 exceeded_one_per_quotient False
sqrt2 base 10 N=26 final_depth 18 productive_steps 16 exceeded_one_per_quotient False
sqrt2 base 16 N=26 final_depth 15 productive_steps 12 exceeded_one_per_quotient False
factorial enclosure split
hand factorial n=3 base 3 interval (65/24, 49/18) depth 3 digits 0 and 1 witnesses 3515/1296 881/324
factorial base 3 n 2 depth 2 split 0/1 tail_leading (1, 2) reduced_denominator 2 terminates False
factorial base 3 n 3 depth 3 split 0/1 tail_leading (1,) reduced_denominator 3 terminates True
factorial base 3 n 4 depth 5 split 0/1 tail_leading (2,) reduced_denominator 24 terminates False
factorial base 3 n 5 depth 7 split 1/2 tail_leading (1,) reduced_denominator 60 terminates False
factorial base 3 n 6 depth 8 split 1/2 tail_leading (1,) reduced_denominator 720 terminates False
factorial base 3 n 7 depth 10 split 1/2 tail_leading (1,) reduced_denominator 252 terminates False
factorial base 3 n 8 depth 12 split 0/1 tail_leading (1,) reduced_denominator 40320 terminates False
factorial base 3 n 9 depth 14 split 1/2 tail_leading (1,) reduced_denominator 36288 terminates False
factorial base 3 n 10 depth 17 split 0/1 tail_leading (1,) reduced_denominator 3628800 terminates False
factorial base 3 n 11 depth 19 split 1/2 tail_leading (2,) reduced_denominator 4989600 terminates False
factorial base 3 n 12 depth 22 split 1/2 tail_leading (1,) reduced_denominator 95800320 terminates False
factorial base 3 n 14 depth 26 split 1/2 tail_leading (1, 2)
factorial base 3 n 20 depth 44 split 0/1 tail_leading (2,)
factorial base 3 nested_through 25 final_depth 58
factorial base 4 n 2 depth 1 split 2/3 tail_leading None
factorial base 4 n 3 depth 2 split 1/2 tail_leading (2, 3)
factorial base 4 n 4 depth 4 split 1/3 tail_leading (2,)
factorial base 4 n 5 depth 5 split 1/2 tail_leading (1,)
factorial base 4 n 8 depth 9 split 0/1 tail_leading (2, 3)
factorial base 4 n 12 depth 16 split 1/2 tail_leading (2,)
factorial base 4 n 20 depth 34 split 2/3 tail_leading (1,)
factorial base 4 n 22 depth 37 split 2/3 tail_leading (2, 3)
factorial base 4 n 23 depth 41 split 0/1 tail_leading (1, 2)
factorial base 4 nested_through 25 final_depth 44
factorial base 10 n 2 depth 0 split 6/7 tail_leading (1, 2)
factorial base 10 n 3 depth 1 split 0/1 tail_leading (4, 5)
factorial base 10 n 4 depth 2 split 6/7 tail_leading None
factorial base 10 n 5 depth 3 split 0/2 tail_leading (1,)
factorial base 10 n 6 depth 4 split 5/7 tail_leading (1, 2)
factorial base 10 n 8 depth 6 split 5/7 tail_leading (2, 3)
factorial base 10 n 9 depth 7 split 0/2 tail_leading (2, 3)
factorial base 10 n 12 depth 10 split 4/5 tail_leading (1,)
factorial base 10 n 14 depth 11 split 8/9 tail_leading (7, 8)
factorial base 10 n 15 depth 14 split 2/4 tail_leading (4, 5)
factorial base 10 n 20 depth 19 split 5/6 tail_leading (1, 2)
factorial base 10 n 21 depth 22 split 4/6 tail_leading (8, 9)
factorial base 10 n 22 depth 23 split 5/6 tail_leading (3, 4)
factorial base 10 nested_through 25 final_depth 27
PASS X/checks.py
PASS standalone checks
```

</details>

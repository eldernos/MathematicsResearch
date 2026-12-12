# Claim ledger: Candidate I, version 2.0

Manuscript: [paper.pdf](paper.pdf). Source pin for every Lean and script link: `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (receipt `b25ee4f`).
Labels: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`.
All AI review below is cross-provider AI review, which is not independent human peer review. "Novelty" is a provisional statement from AI-assisted searches; a failed search does not establish novelty.

## 1. Claims

| ID | Claim (manuscript location) | Evidence label | Novelty (provisional) | Where checked |
| --- | --- | --- | --- | --- |
| I2-1 | **Multi-clock algorithm.** For a rational combination of quadratic-exponent streams with coprime denominator *d*, every overlapping or stride-*h* word frequency exists, lies in the multiquadratic field *K* and is computed by an exact finite procedure (Theorem A(a); Steps 1 to 7 of the several-clock section). | Paper proof (registry GF-272, sections 1 to 4 and 6; AI review R3-Sonnet) | New in this version. v1 had one clock (one square class). No published statement known. | `independent_check.py` reproduces every stated value with an independent implementation. |
| I2-2 | Every word other than 0<sup>*L*</sup>, (*b*−1)<sup>*L*</sup> has a rational frequency; all frequencies are rational when every ratio of leading coefficients is a rational square (Theorem A(b)). | Paper proof | New | `independent_check.py` §5, §6 |
| I2-3 | At most *d*+1 words of each length occur with positive frequency; normality of order *k* is decidable; no such *Y* is normal (Theorem A(c)). | Paper proof; the finite word ceiling is Kernel-verified | The one-clock case was in v1 (GF-254 to GF-257) | Lean: `oriented_residue_word_ceiling`, `word_count_le_states` |
| I2-4 | Finite-state dimension and strong dimension are 0 (Theorem A(d)). | Paper proof (direct finite-state gambling argument, Phase 44; BHV is binary and cited for comparison only) | Step 7 of the proof of Theorem A(d) | None; no external input remains for this item |
| I2-5 | Explicit one-clock error O(log(2N)/√N) and extreme-discrepancy arc formula (Theorem A, last paragraph; Theorem 2.x). | Paper proof | As in v1 | Exact replay at *d* ≤ 101 |
| I2-6 | **Algebraic spectrum.** −*S*₁+*S*₂ has digit-1 frequency 1−√2/4; −*S*₁+*S*₂+*S*₃ has 1−√2/4−√3/6+√6/18 (quartic); *r* square-theta streams at distinct primes give degree exactly 2<sup>*r*</sup>; for −*S*<sub>*m*</sub>+*S*<sub>*n*</sub> the maximal-digit frequency is 1−*u*/2 (*u*≤1) and 1/(2*u*) (*u*≥1), dense in [0,1] (Theorem B(a)–(c),(e)). | Paper proof; the numerical values are Finite certificates (exact arithmetic in a multiquadratic field) | New (GF-272) | `independent_check.py` §5: exact win probabilities and 100,000-digit prefix checks (finite measurements only) |
| I2-7 | Site measure of −*S*₁/3+*S*₂+*S*₃ and the frequencies 1/4, 1/4, (1−*W*)/2, *W*/2 (Theorem B(d)). | Paper proof; Finite certificate | New | `independent_check.py` §5 |
| I2-8 | **Ceiling.** Order *k* implies *b*<sup>*k*</sup> ≤ *d*+1 (Theorem C(a)). | Paper proof (infinite series); finite ceiling Kernel-verified | The one-clock statement is in v1; the multi-clock extension is new | Lean `oriented_residue_word_ceiling` |
| I2-9 | **Attainment.** For *d* = *b*<sup>*k*</sup>−1 a one-stream series has uniform site measure, exact order *k* and extreme discrepancy 2*b*<sup>−*k*</sup> (Theorem C(b)). | Paper proof; finite uniformity Kernel-verified | As in v1 | Lean `sharp_oriented_word_uniformity`, `sharp_head_cycle`; `independent_check.py` §3 |
| I2-10 | Every *k* is the exact order of (*a*/*d*)φ(−*b*<sup>−*M*</sup>) with *M* = *b*<sup>*k*</sup>, *d* = *b*<sup>*M*</sup>−1 and de Bruijn digits (Theorem C(c)). | Paper proof | Existence of reals of every finite order is classical (Good 1946; de Bruijn 1946); the novelty is the explicit *q*-series family | `independent_check.py` §1 (*k* = 1, 2) |
| I2-11 | Least reduced odd denominators of exact order 1, 2, 3, 4 in the family *a*φ(−2<sup>−*h*</sup>)/*d* are 1, 5, 15, 255 (a free) and 1, 5, 15, 527 (*a* = 1); witnesses 11/255 and 1/527 at *h* = 8 (Theorem C(d)). | Paper proof; Finite certificate (exact laws of the witnesses: word 00000 has frequency 0, respectively 7/200) | New | `independent_check.py` §1 (witnesses and their exact laws) and §2 (minimality through order 3); minimality of 255 and 527 is certified by the repository verifier `scripts/phase42_automata_astra.py`, not by the independent script |
| I2-12 | **Denominator seven.** No binary series *a*φ(−2<sup>−*h*</sup>)/7 has order 2 (Theorem C(e)). | **Kernel-verified** | New | Lean `NormalityChecker.ArithmeticOptimization.theta_seven_order_two_exclusion` (with `theta_seven_forcing_period`, `theta_seven_head_cycle`); the arithmetic reason is 126 ≡ 2 (mod 4) |
| I2-13 | ψ(1/2)/*d* has binary exact order 0 for every *d* (Theorem D). | Paper proof | New | `independent_check.py` §4 (*d* ≤ 101) |
| I2-14 | φ(−1/2)/*d* is simply normal for every *d*; exact order 1 for prime powers, for the stated radix-order classes and for every *d* ≤ 50,000 (Theorem D). | Paper proof for the classes; Finite certificate to 50,000 (repository verifier `scripts/phase42_automata_astra.py`); independent replay to *d* ≤ 101 only | New | `independent_check.py` §4; VERIFICATION.md |
| I2-15 | **Joint laws.** Same-argument pairs have an exact joint digit law; (Ψ/3, *U*/3) has masses (2,3,1,2)/8 and rectangle discrepancy 9/16; ((*DE*)(1/2)/3, *V*(1/2)/3) has masses (4,3,2,3)/12 and discrepancy 5/9; neither pair is jointly simply normal (Theorem E, stated for admissible pairs with nonsquare leading-coefficient ratio or identical exponent polynomials, as proved in the general-form theorem of Section 6; the general quadratic-combination extension is a remark, not a claim). | Paper proof; 9/16 finite statements Kernel-verified; 5/9 Finite certificate | The 9/16 pair is in v1; the Euler-derivative pair is new | Lean `triangular_pentagonal_heads`, `triangular_pentagonal_joint_pairs`, `triangular_pentagonal_rectangle_discrepancy`; `independent_check.py` §6 |

## 2. Out of scope or not claimed

* The value 5/12 + √3/72 is a Candidate G1 result and is not claimed here.
* The CM coefficient section of the Phase 42 note GF-272 (digit laws of the powers of Euler's function through Serre's CM inputs) was audited later by `S0-Audit-Banks-CM-Automata-Sol` (Sound with repairs; the fourth-power digit implication is Conditional on a density-one carry hypothesis) but is **not used or claimed** in this paper. Those laws are `Open` for the purposes of this paper.
* The finite fact that φ(−1/2)/164365 has exact binary order 2 (Remark 6.3(iii)) is cited from `W1-EF-AutomataDiscrepancy-Gemini` (Finite certificate on a closed table of 10,672,200 oriented sites, reproduced by `R4-Sol`); it is not replayed by `independent_check.py` and is not part of any theorem here.
* No statement is made about normality of any constant of the benchmark roster; no benchmark status is changed.
* Finite digit prefixes (100,000 digits in `independent_check.py`) are finite measurements, not evidence for any limit statement.

## 3. Formal verification map

Lean declarations at the pinned commit (all in the project namespace `NormalityChecker`):

| Declaration | File and line | Used for |
| --- | --- | --- |
| `word_count_le_states` | [ArithmeticSynthesis.lean#L267](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L267) | at most *d*+1 positive-frequency words (finite step) |
| `pure_residue_word_ceiling` | [L280](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L280) | ceiling for pure residue automata |
| `oriented_residue_word_ceiling` | [L287](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L287) | ceiling *b*<sup>*k*</sup> ≤ *d*+1 for oriented sites |
| `sharp_oriented_word_uniformity` | [L317](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L317) | uniform site measure at *d* = *b*<sup>*k*</sup>−1 |
| `sharp_head_cycle` | [L326](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L326) | the head cycle of the sharp series |
| `theta_five_residues` | [L348](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L348) | residue table at denominator 5 |
| `triangular_pentagonal_heads`, `..._joint_pairs`, `..._rectangle_discrepancy` | [L463](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L463), [L475](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L475), [L492](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L492) | 9/16 joint example |
| `theta_seven_forcing_period` | [ArithmeticOptimization.lean#L1241](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticOptimization.lean#L1241) | forcing period at denominator 7 |
| `theta_seven_head_cycle` | [L1251](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticOptimization.lean#L1251) | head cycle at denominator 7 |
| `theta_seven_order_two_exclusion` | [L1275](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticOptimization.lean#L1275) | **no order two at denominator 7** |

What Lean does **not** cover: the passage from the finite automaton to the infinite series (periodicity, dominance of the next term, equidistribution of the √*t* phases), the multi-clock merging and phase-box arguments, the algebraic spectrum, the fixed-function classification and the dimension statement. Those are written proofs.

## 4. Remaining proof risks (named)

1. Human reading of the one-clock lemmas (periodicity, dominance, reading a word) and of the Weyl equidistribution step with independent uniform √*t* phases.
2. The multi-clock theorem is AI-reviewed only (R3-Sonnet repaired sections 1 to 4 and 6 of the Phase 42 note); the merging of bounded-distance terms and the polyhedral-volume formula are the steps most worth a human audit.
3. The finite-alphabet normalization of the block-entropy characterization of finite-state dimension (External input).
4. No human literature search for priority; the AI searches cannot exclude an earlier statement.

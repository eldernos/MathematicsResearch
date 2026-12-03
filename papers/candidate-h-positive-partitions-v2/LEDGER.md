# Claim ledger: Candidate H, version 2.0

Manuscript: [paper.pdf](paper.pdf). Source pin for every Lean and script link: `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (receipt `b25ee4f`).
Labels: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`.
All AI review is cross-provider AI review, which is not independent human peer review. "Novelty" is provisional: a failed search does not establish novelty.

**Standing gate.** Claims marked "BV/Dob" depend on Breuillard–Varjú Proposition 24 (Acta Math. 223 (2019), section 5.2) and on Dobrowolski's Mahler-measure bound. Neither primary text was read for this package. The Phase 42 reviewer R2-Gemini reports checking the proposition against the journal; that report is itself an AI statement and is unverified here. The primary-source audit `S0-Audit-Banks-CM-Automata-Sol` (Wave II/III) is pending. Until it is merged these claims are effectively `Conditional` on the correct statement of the two inputs.

## 1. Claims

| ID | Claim (manuscript location) | Evidence label | Novelty (provisional) | Where checked |
| --- | --- | --- | --- | --- |
| H2-1 | **Principal bound.** A positive dyadic partition of log 2 = ∑ 1/(*n*2<sup>*n*</sup>) with *M*<sub>*N*</sub> ≪ *N*(log *N*)⁴(log log *N*)²⁰ (Theorem A, first part; section "The partition"). Registry GF-269. | Paper proof; External input (BV/Dob, PNT); **primary-source audit pending** | Improves v1's *N*<sup>1+o(1)</sup> | `independent_check.py` replays the descent and widths at small cutoffs only |
| H2-2 | **Elementary bound.** A positive dyadic partition with *M*<sub>*N*</sub> ≪ *N*(log *N*)⁹(log log *N*)² (Theorem A, second part; Theorem C with *S* = *A* = 1). | Paper proof; External input (PNT, Chebyshev only) | New; no Breuillard–Varjú or Dobrowolski | `independent_check.py` §1 (exact least universal widths for primes ≤ 251, max 13) |
| H2-3 | **Uniform scalar bank.** For *H* = ⌈*L*⁴*l*²⁰⌉ and every *B* ≠ 0 the subset sums of *B*<sup>*m*</sup>/*m*, *H* ≤ *m* < 2*H*, fill 𝔽<sub>*p*</sub>; residue-class version with width *L*⁵*l*²⁰ (Theorem B). | Paper proof; External input (BV/Dob, PNT). The residue-class version is stated and its changes described, not reproduced | New | Finite instances: `independent_check.py` §1; repository `scripts/phase42_partitions_astra.py` (21,908 base tests, widths to *p* = 503) |
| H2-4 | **Elementary joint bank.** Vectors (*B*<sup>*m*</sup>/*m*, …, *B*<sup>*m*</sup>/*m*<sup>*S*</sup>) modulo *p*<sup>*A*</sup>, width ⌈*L*<sup>4*S*+5</sup>*l*²⌉ (Theorem C). Full proof given for *S* = *A* = 1 only; general (*S*, *A*) described, proof in the repository note. | Paper proof; External input (PNT, Chebyshev) | New | `independent_check.py` §1 (mod *p*² finite measurements) |
| H2-5 | **Lower bound.** Every positive dyadic partition has *M*<sub>*N*</sub> ≥ *N*(log₂*N* − 2log₂log₂*N* − *O*(1)); whether *M*<sub>*N*</sub> = *O*(*N* log *N*) is **Open** (Theorem D). | Paper proof; External input (PNT, Rosser–Schoenfeld ψ(*x*) < 1.04*x*) | As in v1 | none beyond the proof |
| H2-6 | **Quadratic partition**, *M*<sub>*N*</sub> ≤ 16*N*² for all *N*. | **Kernel-verified** (`quadratic_dyadic_partition`) | As in v1 | Lean; `independent_check.py` §2 replays the descent at *X* = 4, 8, 16 (closing indices 48, 160, 576) |
| H2-7 | **Prime-power descent lemma** and **Fermat self-similarity** (Section "Preliminaries", "The partition"). | Lean-supported paper proof (`dyadic_fermat_self_similarity`, `denominator_depth_add_integral`) | As in v1 | `independent_check.py` §2, §3 |
| H2-8 | **Several rows, radices, slots** (Theorem E(a), (b), Theorems "Several positive rows" and "Standalone positive slots"): finite pole tests, common partitions with exponent 4*S*+5, native radix-six rows of log 3 and *L*(1, χ₈), octal slots, radix-thirty hexadecimal slots. Proofs are outlines referring to the repository note. | Paper proof (outline) with four Lean algebraic helpers | Extends v1's radix-six results from a conditional to a standalone-slot form | `scripts/phase42_partitions_astra.py` finite stage replays; not replayed by `independent_check.py` |
| H2-9 | **Selective localization.** Li₃(2/3) and Li₄(3/4) have positive ℤ[1/6]-partitions with exponents 17 and 21 but none in ℤ[1/3], respectively ℤ[1/2] (Theorem "Selective localization"). | Paper proof; Finite certificate (valuations for *n* ≤ 255, witnesses) | New | `independent_check.py` §5 |
| H2-10 | **Doubled-logarithm floor** for the native pairs BC-13 and BC-24 kept whole. | Paper proof (sketch only in this manuscript; full argument in the note) | New | none here |
| H2-11 | **Factorial impossibility** in every radix *b* (top-pair lemma and Størmer) (Theorem F(a)). | Lean-supported paper proof (three kernel-verified prime-support lemmas); External input (Størmer) | As in v1 | `independent_check.py` §4: all 65,535 subsets of {1..16} for *b* = 2 and smooth-pair maxima for *b* = 2, 3, 5, 6 |
| H2-12 | **Conservation** of the odd denominator of the unfinished aggregate; its size; accuracy O(*N*/log *N*) bits (Theorem F(b)). | Lean-supported paper proof; External input (PNT) | As in v1 | `independent_check.py` §3 |
| H2-13 | Conditional *O*(*N* log *N*) if scalar widths were *O*(log *p*) (Remark). | **Conditional** and Open | New remark | none |
| H2-14 | GF-270 trade-offs: *R*<sub>*G*</sub> ≥ *M*<sub>*G*</sub> is false with (*M*<sub>*G*</sub>, *R*<sub>*G*</sub>) = (91, 88), (171, 163), (715, 702); bounded overlap synthesis. **Described in one paragraph only; deferred to a focused sequel, not claimed here.** | not claimed in this manuscript | — | repository note and `scripts/phase42_partitions_gemini.py` |

## 2. Out of scope or not claimed

* No statement about the digits of log 2, normality, or entropy of any expansion.
* No optimality of the exponent of log *N*; the proof of Theorem D cannot show more than *N* log *N*.
* The stretched-exponential independent bank (exp(*C* *L*^{2/3} *l*^{1/3})) of GF-270 is not used.
* Real-error transfer obstructions (GF-271) are not claimed.
* The "subpower" proof of v1 (*N*<sup>1+o(1)</sup>) is not reproduced; v1 is cited as the historical record.
* No benchmark status is changed.

## 3. Formal verification map

| Declaration | File and line | Used for |
| --- | --- | --- |
| `dyadic_fermat_self_similarity` | [ArithmeticSynthesis.lean#L78](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L78) | Fermat self-similarity |
| `denominator_depth_add_integral` | [L39](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L39) | descent step |
| `group_binary_depth_le`, `group_binary_depth_eq_of_unique` | [L118](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L118), [L127](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L127) | last binary position of a group |
| `unfinished_odd_denominator`, `regrouping_conserves_odd_denominator` | [L48](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L48), [L68](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L68) | conservation (Theorem F(b)) |
| `factorial_top_gap_prime_support`, `factorial_penultimate_prime_support`, `factorial_consecutive_prime_support` | [L202](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L202), [L217](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L217), [L245](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticSynthesis.lean#L245) | top-pair lemma (Theorem F(a)) |
| `subset_sums_cover_prime` | [JointArithmeticFrontiers.lean#L921](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/JointArithmeticFrontiers.lean#L921) | units cover (Cauchy–Davenport) |
| `prime_power_helper_bank`, `eliminate_prime_power_level`, `dyadic_subset_completion`, `quadratic_dyadic_partition` | [L1021](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/JointArithmeticFrontiers.lean#L1021), [L1203](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/JointArithmeticFrontiers.lean#L1203), [L1280](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/JointArithmeticFrontiers.lean#L1280), [L1390](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/JointArithmeticFrontiers.lean#L1390) | the kernel-verified 16*N*² partition |
| `twice_factorization_le`, `low_order_polylog_no_pole`, `unit_order_prime_lift`, `unit_bank_generation` | [ArithmeticOptimization.lean#L907](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticOptimization.lean#L907), [L923](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticOptimization.lean#L923), [L931](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticOptimization.lean#L931), [L950](https://github.com/eldernos/MathematicsResearch/blob/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker/ArithmeticOptimization.lean#L950) | algebraic helpers for several rows |

What Lean does **not** cover: the bank theorems (scalar and joint), the polylogarithmic construction, the lower bound, the several-row and slot theorems, Størmer's finiteness, the prime number theorem inputs. The Lean statement of the kernel-verified quadratic partition is the only formalized partition result.

## 4. Remaining proof risks (named)

1. **Breuillard–Varjú Proposition 24 and Dobrowolski** applied in the single-coordinate specialization: constants and hypotheses (genericity, natural logarithms, *n* ≥ 200 *L* log *L*) must be checked against the primary texts. This is the audit gate.
2. The small-order step of the scalar bank (primes in [*K*, 2*K*) and the count of good indices) and the exclusion of bounded-degree factors are paper proofs reviewed by AI only.
3. The residue-class bank (width *L*⁵*l*²⁰) and the (*S*, *A*) joint bank are described, not proved, in the manuscript; the full arguments exist only in the repository note.
4. The several-row and slot theorems (exceptional-prime handling by Vandermonde columns) are outlines.
5. No human literature search for priority.

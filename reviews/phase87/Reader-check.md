# Phase 87 · Reader check of the 27 registered results

**Revise four registration points before treating the record as reader-complete.** The 27 statements, evidence labels and Lean type pointers agree with the cited notes and reviews on the mathematics that was actually proved. The required repairs are the inclusive cube-root deadline in CC-81, the `depends_on` pointer from CC-81 to CC-78, the BF-06 links for the unrestricted ln 2 selections, and the stale BC-09 discrepancy summary. No benchmark status, roster identity or Phase 86 fingerprint needs to change. Cross-model review is not independent human peer review.

Reviewed at `60d6b2d55f895c56a2c54e177a2dab0166536e6a` under [dispatch H3](../../docs/phase87-dispatch.md#h3--one-complete-research-record). I read the 27 records in [CC.toml](../../docs/registry/CC.toml), [GF.toml](../../docs/registry/GF.toml) and [LS.toml](../../docs/registry/LS.toml), the four new barriers, the BC/BF/EOP/OB pointer changes, and the cited notes and Phase 87 reviews. I did not reprove the long interpolation argument or rebuild Lean. Finite checkers were not rerun in this pass. Hail Linux checks of the registration snapshot are recorded at the end.

| ID | Verdict |
| --- | --- |
| CC-78 | ACCEPT |
| CC-79 | ACCEPT; optional blurb |
| CC-80 | ACCEPT; optional blurb |
| CC-81 | Revise statement or cited notes; drop `depends_on` CC-78 |
| CC-82 | ACCEPT |
| CC-83 | ACCEPT |
| CC-84 | ACCEPT |
| CC-85 | ACCEPT |
| CC-86 | ACCEPT |
| GF-616 | ACCEPT; optional wording |
| GF-617 | ACCEPT |
| GF-618 | ACCEPT |
| GF-619 | ACCEPT |
| GF-620 | ACCEPT |
| GF-621 | ACCEPT |
| GF-622 | ACCEPT |
| GF-623 | ACCEPT |
| GF-624 | ACCEPT |
| LS-65 | ACCEPT |
| LS-66 | ACCEPT; optional blurb |
| LS-67 | ACCEPT |
| LS-68 | ACCEPT |
| LS-69 | ACCEPT |
| LS-70 | ACCEPT |
| LS-71 | ACCEPT |
| LS-72 | ACCEPT; optional blurb |
| LS-73 | ACCEPT |

## Required corrections

### CC-81 · inclusive $\delta=1/3$ is not in the cited notes

The registered statement says that each fixed $0<\delta\le 1/3$ permits tolerance $2^{-N^\delta}$. The blurb states the cube-root case. The cited [transfer note](../../notes/phase87/Transfer/README.md) still concludes $0<\delta<1/3$ from the common sufficient exponent $\nu=8$. [Sources.md](../../notes/phase87/Transfer/Sources.md) lists open endpoints for each published row.

The [D review](D-check.md) does justify the inclusive corollary: each of the five published measures is strictly below 8, so one may choose a working exponent strictly between the measure and 8 and include $\delta=1/3$. That argument is not written in the proof files named by the record. Repair by adding the inclusive corollary to those notes, or by restoring the open range $0<\delta<1/3$ in the statement and blurb. The separate clauses for $e$ and quadratic irrationals, with every fixed $0<\delta<1$, match the notes.

The same record has `depends_on = ["CC-78"]`. The transfer note states that it assumes no result from another Phase 87 package and reconstructs the one-run wait independently. Replace that typed relation by `related`.

### BF-06 · unrestricted ln 2 selections

[BF-06](../../docs/benchmarks/arithmetic-families.toml) is the finite-prime localized series. Its own frontier says that the unrestricted series for ln 2 is not covered and points to BF-23. LS-44, the nearest earlier selector, is linked from BC-09 and is absent from BF-06. The registration added LS-65, LS-66, LS-71 and LS-72 to BF-06. Those four results concern partitions of the odd series for ln 2, or harmonic selections built from ln 2, $\pi^2$ and $\zeta(3)$. Remove them from BF-06. Keep the existing BC-09 and EOP-08 links. BA-343 currently lists BF-06 for the same reason and should follow the corrected family.

### BC-09 · discrepancy summary still reports only logarithmic transition bounds

Statuses on BC-09 remain open, which is correct: CC-79 and CC-80 give a superlogarithmic count and no positive frequency. The `discrepancy_summary` still ends with the older single-block $O(\log N)$ transition bounds. After OB-10 recorded the new paper count, that sentence is the remaining classical-constant text that understates the binary evidence. Update the summary to the CC-79/CC-80 order, and keep the statement that positive density and $D^+(\ln 2)\le 0.9999$ remain open.

### Phase results page · preperiod cutoff

[Results.md](../../notes/phase87/Results.md) still says that periods through 4,096 are excluded for preperiod at most $4{,}566{,}633-h$. The registered GF-618 statement, the [natural-order note](../../notes/phase87/Natural/README.md) and the [repair recheck](Repair-check.md) use $4{,}566{,}660-h$, from the last five digits of the certified word. Align the results page with that finite certificate.

## Record audit

### Visits and transfer · CC-78–86

- **CC-78.** The waiting exponent $\nu^{r+1}$ is the terminal saving in [Visits/README.md](../../notes/phase87/Visits/README.md) and [A1-check](A1-check.md). The elementary range is $\delta<\log_6 2$. Marcovecchio’s published $\mu(\ln 2)<3.57455391$ includes $\delta=1/2$. The blurb reports that published square-root deadline and names the input. Status `paper` is right: the Lean companion CC-82 keeps the weaker $\nu^{r+2}$ bound. `improves = ["CC-76"]` matches the doubled elementary cutoff.
- **CC-79.** The count of order $(\log N)^{5/4}/(\log\log N)^{3/4}$ at $106/257$, the window $[\lceil\sqrt N\rceil,N)$, the gap form $g_j/n_j\to 0$, and the exclusion of density all match [Frequency.md](../../notes/phase87/Visits/Frequency.md) and [A2-full](A2-full.md). The listed classical inputs are the interpolation citations, not Krisman’s unrefereed theorem. `related = ["CC-77"]` is the right strength: CC-79 is unconditional and does not use CC-77. Optional blurb: name the explicit order, which OB-10 already uses.
- **CC-80.** [RationalLogs.md](../../notes/phase87/Visits/RationalLogs.md) gives the uniform-depth count for each $\ln(a/b)\ne 0$, the two shrinking-target orders, and the transition counts for $01$, $10$ and each binary digit. `depends_on = ["CC-79"]` matches the extension of the exception theorem. Optional blurb: the current sentence only says that the $\delta$-count grows without bound, and omits the transition order.
- **CC-81.** Apart from the inclusive endpoint and the dependency above, the five separate published rows, the logarithmic fixed-level count, the polynomial-tolerance count, and the clauses for $e$ and quadratic irrationals match the transfer notes. No common start across constants is claimed.
- **CC-82.** The Lean type of `power_wait` is $T<\nu^{r+2}(p+C_\nu)$ on the half-open miss interval. `sixth_wait` has additive constant $95/24$. `quadratic_wait` matches the displayed quadratic deadline. Status `lean` and the seven named declarations resolve in the declaration index and in [Phase87Visits.lean](../../NormalityChecker/Phase87Visits.lean). The sharper paper exponent is correctly left to CC-78.
- **CC-83.** `sqrt_two_moving` gives $N\ge 2048$, $h=\lfloor\log_2 N\rfloor\le n<N$ and a strict visit above $\theta-2^{-N/(12h)}$. The blurb matches that type.
- **CC-84.** [ShortDenominator.md](../../notes/phase87/Transfer/ShortDenominator.md) gives the fixed-start quadratic wait and the $\sqrt 2$ tolerance $2^{-N/8}$ for every $N\ge 8$. The comparison with the moving formal theorem is accurate.
- **CC-85.** The statement is conditional on the two-part denominator estimates, excludes a merely smooth-denominator theorem, and leaves $\kappa=1$ open. The blurb names the unrefereed inputs. `input_sources` are the two preprint keys, both still `preprint`.
- **CC-86.** The Kempner count $\log_2 N+O_c(1)$, the elementary $1/(32Q^3)$ separation, and the quadratic comparison through GF-28 match Frequency §1 and Boundary. The result does not bound the frequency for ln 2.

### Reciprocal primes · GF-616–624

- **GF-616.** The sharper interval of width $(1-1/b)(B-1)/B^3$, travel less than one, and the separate last-pair test match [Natural/README.md](../../notes/phase87/Natural/README.md). The conditions are necessary. Optional: replace “the interval of section 2” by the displayed width, already present later in the same sentence.
- **GF-617.** The kernel lemmas `nonwrapping`, `gap_margins` and `travel` prove the coarser interval under finite tail hypotheses. The narrower paper interval is correctly left outside Lean.
- **GF-618.** Status `computation` matches the finite word test. The blurb’s “certified” meets the computation cue. The cutoff $4{,}566{,}660-h$ is the repaired five-digit exclusion. Irrationality remains open.
- **GF-619.** [Arcs.md](../../notes/phase87/Natural/Arcs.md) gives the free-phase cancellation, the two-class minima, rational stabilization at $d/\mathrm{rad}(d)$, and the irrational product threshold. The first-prime tail guard required by [B-arcs](B-arcs.md) is now in the note. Neither side of the dichotomy is claimed.
- **GF-620.** The oscillating-schedule local dimensions, the four global dimensions, and the almost-sure finite-state lower bounds match [Reciprocal/README.md](../../notes/phase87/Reciprocal/README.md) and [C1-check](C1-check.md). `improves = ["GF-600"]` records the every-point upper law and the oscillating split.
- **GF-621.** `Pools.noAtoms_iff` is the infinite-nonsingleton criterion in the formal pool model. The swap gain, mass bound and finite-support converse are included. Status `lean` is right for that model.
- **GF-622.** Status `lean+paper` matches `decimal_six`, which still takes `PrimeTriples`. The published locator is Polymath Theorem 4(ii), preprint Theorem 1.4(ii), as checked in C1-check and [C-lean](C-lean.md). Six decimal digits are sufficient, with no minimality claim.
- **GF-623.** [Construction.md](../../notes/phase87/Reciprocal/Construction.md) gives two computable orders, prefix and tolerance, sparse budgets, transcendence of both sums, and a positive Liouville difference. Natural-order irrationality is not claimed.
- **GF-624.** [Perfect.md](../../notes/phase87/Reciprocal/Perfect.md) gives the perfect family, algebraic independence over $\mathbb Q(U)$, and the Liouville field of losses over $\mathbb Q$. The natural value need not lie in that field.

### Separation, reconstruction and nonlinear work · LS-65–73

- **LS-65.** The stage $r=\max(6,3(J+1),H)^3$ and gap $2^{-3\cdot 3^r}$ match [Separation/README.md](../../notes/phase87/Separation/README.md) and [E-linear](E-linear.md). No finite irrationality measure is claimed.
- **LS-66.** Height eight, including equality, and the unrestricted height-nine cancellation match [Dominance.md](../../notes/phase87/Separation/Dominance.md). The repair recheck records the nonnegative gap exponent now required for quotient guards. Optional blurb: say that the height-nine failure uses unrestricted slot assignments.
- **LS-67.** Cost $2^{d+1}-2$ and the partition classification match [Reconstruction/README.md](../../notes/phase87/Reconstruction/README.md) and [F-check](F-check.md). Formal indeterminates only.
- **LS-68.** The named reconstruction theorems, including torsion-free `recovery_equality`, match [Lean.md](../../notes/phase87/Reconstruction/Lean.md) and [FG-types](FG-types.md). Polynomial menus remain paper.
- **LS-69.** Costs $2,6,14,30,62$ and the cheaper $6$ and $2$ under other menus match the reconstruction note. `improves = ["LS-62"]` is the degree-four and degree-five extension of the Phase 86 triangular counts. Irrationality of ln 2 is the named input.
- **LS-70.** `scaled_remainder` is $36|h|T H^2 3^{2K-N+1}$. `square_vanish` and `mixed_vanish` are approximation theorems. `normal_of_frozen` still needs frozen cancellation. The scope states that remainder.
- **LS-71.** `square_normal` is absolute normality of the square of the class-zero SquareBin sum. [G-square](G-square.md) records that type. The selector is new; ln 2 itself is not settled.
- **LS-72.** Nine jointly normal values, arbitrarily large finite tuples, the dyadic order restriction on Harmonic86, and the open EqualRate86 harmonic claim match [Harmonic.md](../../notes/phase87/Nonlinear/Harmonic.md) and [G-harmonic](G-harmonic.md). `improves = ["LS-64"]` is the passage from seven coordinates to nine. Optional blurb: replace “stated order restriction” by dyadic packet orders at least one.
- **LS-73.** The correlation bound $O_M(w^{-M/2}+1/r)$ and the $o(K/\log K)$ description extension match Harmonic §§4–5. The obstruction does not prove cancellation on the original stream.

## Barriers

| ID | Verdict |
| --- | --- |
| BA-340 | ACCEPT. Kempner fixed-level counts stay logarithmic even with bounded partial quotients. Bypass cites CC-79. |
| BA-341 | ACCEPT. A free incoming phase can cancel a whole class. Linked to GF-619. |
| BA-342 | ACCEPT. Same-start short tests miss the harmonic phase on EqualRate86. Linked to LS-73. |
| BA-343 | ACCEPT as a limitation of first-slot dominance. Change the BF-06 pointer with the family repair above. |

The atlas count is 343. Categories and evidence labels match the cited notes. No barrier changes a benchmark status.

## Benchmarks, occurrence rows and fingerprint

The four rosters remain 50 BC, 27 BF, 15 EOP and 28 OB. No status, evidence label, cohort or `status_as_of` field moved. Finite GF-618 is correctly absent from status-bearing `registry_ids`.

- **BC-01, BC-08, BC-09, BC-10, BC-11, BC-12, BC-16, BC-22.** Pointers match the constants named in the new statements. BC-11 correctly receives CC-80 for ln 10. BC-16 receives CC-81 for the quadratic-or-better clause on $e$.
- **BF-21, BF-22, BF-23.** CC-86 belongs on the lacunary family. CC-81, CC-83 and CC-84 belong on algebraic irrationals. CC-78–81 and CC-85 belong on logarithms of rationals. BF-06 is the exception recorded above.
- **EOP-07–10.** Pointers follow the named constants. Status text is unchanged, as required while normality remains open.
- **OB-10.** The strongest binary count for ln 2 is now the paper order from CC-79 and CC-80. Evidence drops from Kernel-verified to Paper proof because that stronger count is a paper theorem; CC-05 remains the formal logarithmic baseline. Gap text records $g_j/n_j\to 0$ and withholds bounded mean gaps. Positive frequency stays open. This is the intended change of binary ln 2 evidence.
- **OB-01, OB-05, OB-14, OB-15.** Pointers were added. Occurrence answers stay put: the $\sqrt 2$ power counts, the logarithmic $\pi$ and $e$ counts, and binary disjunctivity of ln 2 are not improved by a visit theorem of logarithmic or moving-threshold type. OB-14 notes correctly record the new $01$/$10$ count.

`python3 scripts/reader_schema.py fingerprint --check notes/phase87/Integration/baseline-blurbs.tsv` reported 0 problems. All 876 Phase 86 records keep their identifiers, statuses and non-blurb fields. The 27 new blurbs are present, distinct, and between 180 and 239 characters. `reader_schema.py check --strict` reported 903 of 903 blurbs and 0 errors.

## Hail checks of the registration snapshot

On Hail, Linux, Python 3.14.4, a clean extract of `60d6b2d5` gave:

- fingerprint check: 0 problems
- blurb check: 903 present, 0 errors
- `portal.py check --strict --require-blurbs`: 903 results, eight inherited warnings
- occurrence, open-problem and barrier validators: 28, 15 and 343 records
- every Lean name listed on CC-82, CC-83, GF-617, GF-621, GF-622, LS-68, LS-70 and LS-71 is in `docs/data/declarations.json`
- `lean_units.py check`: 428 modules
- `reader_digest.py check --strict --on-disk`: 903 results

Lean kernel replay and the finite visit, natural-order and construction checkers were outside this reader pass. The earlier package reviews remain the replay evidence for those artifacts.

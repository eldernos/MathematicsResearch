# Phase 85 · D · Independent complexity review of the joint deterministic selector

*Complexity review of Package D §6. Reviewed commit `dd80b38724a057b026abaeadfc3eea7ed42164f1`, tree `543ab1976afaec1633a059b7f0226c04b1c0b6b2`. Identical Mixed source at `990aa3e12277c1113050f18e252e96739c8b50c3`, tree `6fcaacf52e3bcc9ac9c73d1b3481e2e3e14ca0ce`. Cross-model review is not independent human peer review. Finite computations establish finite facts only. No Lean claim is made. No benchmark status changes. Nothing here bears on the digits of the unpartitioned constants ln 2, ln 3 or π.*

[Dispatch D](../../docs/phase85-dispatch.md) · [C/D brief](../../docs/phase85-common-series.md) · [A/E potentials](../../docs/phase85-potentials.md) · [Mixed note](../../notes/phase85/Mixed/README.md) · [A note](../../notes/phase85/Efficient/README.md) · [LS-39](../../notes/phase84/Computable/README.md)

## 0. Verdict

The §6 greedy potential can be completed to a total label algorithm whose cold bit cost is polynomial in the numerical odd index *m*. The written §6 text is not yet a fully determined implementation-independent count. The polynomial order survives the local repairs listed in §8. The finite checker replay succeeds and certifies only the finite mixed-window, control and toy-forecast tests in §7 of the note.

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Mixed blobs at `dd80b387` and `990aa3e1` are identical | **Succeeds** | Same four blobs, listed in §1 |
| 2 | Finite checker, ordinary and optimized modes | **Succeeds** | Hail replay, §7 |
| 3 | Stage test family has size *N*<sup>o(1)</sup> | **Succeeds** after an explicit tally | Paper count, §2 |
| 4 | Histories, prefixes and earlier-shell recomputation | **Succeeds** | Paper count, §3 |
| 5 | Precision rule terminates with polynomial bit length | **Succeeds** after a Lipschitz repair | Paper count, §4 |
| 6 | Local permutation enumeration stays *N*<sup>o(1)</sup> | **Succeeds** | Paper count, §5 |
| 7 | Periodic schedules with *p*,*M* ≤ *K* | **Succeeds** for each fixed (*p*,*M*) after writing *L* = *MK* | Paper count, §6 |
| 8 | Polynomial bit cost in the numerical index *m* | **Succeeds** after the repairs in §8 | Paper proof of the completed algorithm |
| 9 | Same partition or same output as Package A | **Fails** | Distinct scores, clocks and outputs, §9 |
| 10 | Checker implements the §6 search | **Fails**, and the note already says so | `checker.py` |

**First incomplete written step.** Section 6 never restates that a periodic test uses window width *L* = *MK*. The bit count then treats the cut interval as contributing *O*(*K*) blocks. That block bound remains valid for *L* ≤ *K*², but the periodic restoration in §§2–3 needs the wider window. Until *L* is written into the algorithm, the periodic half of the deterministic claim is underspecified.

**Strongest defensible version.** There is a total algorithm, obtained by instantiating the §6 potential on the mixed and periodic lists with *L* = *K* on ordinary tests and *L* = *MK* on periodic tests, that outputs one shared label *λ*(*m*) in bit time polynomial in the numerical value of *m*. On that partition the centered grid sums are *o*(*N*) for every fixed test of the §6 syntax. The random-proof restoration of §§2–5 may then be applied pathwise. There is no onset uniform over post-selected patterns, no practical runtime claim, and no conclusion for a constant pattern.

## 1. Sources and identity

`HEAD` of this review worktree is `dd80b38724a057b026abaeadfc3eea7ed42164f1`. The four Mixed paths are identical at `990aa3e12277c1113050f18e252e96739c8b50c3`:

| Path | Blob |
| --- | --- |
| `notes/phase85/Mixed/.gitattributes` | `6313b56c57848efce05faa7aa7e901ccfc2886ea` |
| `notes/phase85/Mixed/README.md` | `2d232e2344a812d883a2efca834400f8e8000415` |
| `notes/phase85/Mixed/checker.py` | `158c523a3630031007e84fbe561f9adf16a41f1b` |
| `notes/phase85/Mixed/expected_output.txt` | `85a4a679f74a1d2fdbfe754686b92a4466837083` |

The two commits have different parents and different trees. `990aa3e1` sits on `dcde1c9b`. `dd80b387` sits on `53326d58` and also contains later Efficient and Recombination files. Only the Mixed source is identical. Working-tree hashes of the three reviewable Mixed files match those blobs.

The cube-root schedule used in §6 is *N* = 3<sup>*r*</sup>, *K* = max(3, ⌊*r*<sup>1/3</sup>⌋), *w* = max(1, ⌊*K*/3⌋). Then *w* = 1 through *r* = 215, and *w* = 2 first at *r* = 216. Nontrivial permutations therefore begin at the same stage as in Package A.

## 2. Independent tally of templates and restrictions

Section 6 lists bases 2 ≤ *b* ≤ *r*, ordinary or periodic source type, 1 ≤ *p*,*M* ≤ *K* in the periodic case, dimension 1 ≤ *d* ≤ *K*, a radix in [2,*K*] on each coordinate, a residue in [0,*p*) on each periodic coordinate, one common logarithm-or-pair convention at 5 in the ordinary case, all *dw* column entries in [−*K*,*K*], and the first *r* binary strings in each dimension.

A conservative upper bound that counts every displayed choice is

```math
T_r
\le
2(r-1)K^2
\sum_{d=1}^{K}
\bigl((K-1)K\bigr)^d
\cdot r
\cdot K(2K+1)^{Kw}.
```

The factors are: two source types, *r*−1 bases, *K*² choices of (*p*,*M*) after padding the ordinary case, at most ((*K*−1)*K*)<sup>*d*</sup> coordinate assignments, *r* templates, and at most *K*(2*K*+1)<sup>*Kw*</sup> restrictions. Grid prefixes contribute a further factor *r*+1, so *T*′ ≤ (*r*+1)*T<sub>r</sub>*.

The assignment factor is at most (*K*²)<sup>*K*</sup> = *K*<sup>2*K*</sup>. The restriction factor is (2*K*+1)<sup>*Kw*</sup>. With *K* = *O*(*r*<sup>1/3</sup>) and *w* = *O*(*r*<sup>1/3</sup>),

```math
\log\bigl((2K+1)^{Kw}\bigr)
= O(r^{2/3}\log r)
= o(r)
= o(\log N),
```

and *K* log(*K*²) = *O*(*r*<sup>1/3</sup> log *r*) = *o*(log *N*). The polynomial prefactors in *r* are likewise *N*<sup>o(1)</sup>. This is the content of the written bound

```math
T'\le r^{O(1)}(2K^2)^{O(K)}(2K+1)^{Kw}=N^{o(1)}.
```

The first *r* binary strings have length *O*(log *r*). Unary naturals decoded from those strings are therefore *O*(log *r*), which is stronger than the written *O*(*r*+1). Every fixed template still appears eventually, because a fixed encoding has fixed length.

An expanded enumeration of the same choices, counting ordinary assignments as 2(*K*−1)<sup>*d*</sup> and periodic assignments as ∑<sub>*p*≤*K*</sub>((*K*−1)*p*)<sup>*d*</sup>, gives the following finite upper bounds. These are finite counts of a syntactic family. They are not runtime measurements.

| *r* | *K* | *w* | *T*′ upper bound | *T*′/*N* |
| --- | --- | --- | --- | --- |
| 8 | 3 | 1 | 552384 | 8.42·10<sup>1</sup> |
| 27 | 3 | 1 | 2.154·10<sup>7</sup> | 2.83·10<sup>−6</sup> |
| 64 | 4 | 1 | 3.327·10<sup>10</sup> | 9.69·10<sup>−21</sup> |
| 125 | 5 | 1 | 4.685·10<sup>13</sup> | 1.07·10<sup>−46</sup> |
| 216 | 6 | 2 | 6.586·10<sup>16</sup> | 5.76·10<sup>−87</sup> |
| 1000 | 10 | 3 | 5.262·10<sup>29</sup> | ≪ 1 |

At *r* = 8 one has *N* = 6561, so the syntactic family is larger than the shell. The asymptotic comparison *T*′ = *o*(*N*) is already visible at *r* = 27. Package A’s family is smaller: one clock 3, frequencies |*h*| ≤ *r*, and no residues or periods. A’s bound *T<sub>r</sub>* ≤ 2*r*³ *m<sub>r</sub>* *K*(2*K*+1)<sup>*Kw*</sup> does not count D’s mixed assignments.

Every fixed mixed test is covered eventually: *K* → ∞, so every fixed radix, height, dimension, period and residue appears, and every fixed template string appears among the first *r* strings.

## 3. Histories, prefixes and earlier shells

A query for odd *m* recomputes shells 1 through *R* = ⌊log<sub>3</sub> *m*⌋. Index 1 is fixed at 0. Earlier labels occupy *O*(*N*) slots. A phase at stage *r* reads labels through the current upper cut *u* < 3*N*, so the frozen history is exactly the preceding shells together with the already chosen current blocks.

For each test the retained starts are found by scanning 0 ≤ *n* ≤ 3*NK*. The scan bound is legitimate: assigned radices lie in [2,*K*], bases are at least 2, and *α* = log<sub>*q*</sub> *b* ≥ log<sub>*K*</sub> 2 ≥ 1/*K* for every *K* ≥ 3. The largest *n* with *b<sup>n</sup>* < *q*<sup>3*N*</sup> is at most 3*N* log<sub>2</sub> *K* ≤ 3*NK*. Direct enumeration for *r* ≤ 400 confirmed both inequalities.

Grid prefixes are ⌊*j*′*A*/*r*⌋ for 0 ≤ *j*′ ≤ *r*, at most *r*+1 lengths after removing duplicates. For a fixed test the clock and base are fixed, so *A* = *O*(*N*) and a gap contains *O*<sub>*q*,*b*</sub>(*N*/*r*+1) increments of modulus at most 4. For a growing stage-*r* test one has only *A* = *O*(*NK*) and gap *O*(*NK*/*r*). Since *K*/*r* → 0, that interpolation error is still *o*(*N*). The deterministic restoration is claimed only for each fixed test, which is the correct quantifier.

Empty lists contribute zero. Coincident cuts contribute zero. The lower average is recomputed from the blocks after *s<sub>n</sub>*, so a trial choice after the lower cut is not treated as known history. Later blocks after *t<sub>n</sub>* are omitted. This matches A2–A3 of the potentials brief, including the prohibition on treating the selected path as a point mass.

The sum of stage costs over *R* = *O*(log *m*) shells with *N* ≤ *m* remains polynomial in *m* once each stage is polynomial in *N*.

## 4. Precision

The surrogate uses exact rational slot sums through the observation cut. Infinite totals appear only as template endpoints, together with *π* in the angle. The written cutoff is the least *t* with

```math
16\cdot 2^{-t}K^{3N}(1+B_*)\le 1/D_*,
```

where *D*<sub>*</sub> is the least power of two at least 4096*r*.

The factor *K*<sup>3*N*</sup> dominates *b<sup>n</sup>* < *q*<sup>3*N*</sup> ≤ *K*<sup>3*N*</sup>. The factor 2<sup>−*t*</sup> dominates every source radix *q* ≥ 2. Direct summation of the odd tails past *t* ∈ {0,1,2,5,10,20,40} for the logarithm weights at 2, 3, 5, 7 and the paired Machin weight stayed below 16·2<sup>−*t*</sup>. Those are finite tail checks.

The written majorant *B*<sub>*</sub> = *B<sub>P</sub>*(7/*a*+17*B<sub>Q</sub>*/*a*²) with *B<sub>P</sub>*, *B<sub>Q</sub>* built from (1+*k*)(16*K*+1)<sup>*k*</sup> is a plausible unary bound, and the box 16*K* covers the partial sums of §2. Two factors are missing from the displayed test:

1. a template may name several endpoints, and the first *r* strings allow *O*(log *r*) of them;
2. the sum of absolute partial derivatives needs the number of endpoint and input variables, which is *O*(*K*+log *r*).

Either omission multiplies the threshold by a polynomial in *r*. The cutoff then increases by *O*(log *r*), and the bit length of *t* remains *O*(*N* log *K*). For a generous derivative stand-in *B*<sub>*</sub> = 10<sup>6</sup>, the uncorrected test already forces *t*/*N* ≈ 3 log<sub>2</sub> *K*, hence *t* = *O*(*N* log *K*). Endpoint denominators through that cutoff have bit length *O*(*t*² log *K*) = *O*(*N*² log³ *K*). Slot denominators through 3*N* have bit length *O*(*N*² log(*K*+239)). Both are polynomial in *N*.

The separate *π* cutoff 16·2<sup>−*t*</sup> ≤ 1/(2*D*<sub>*</sub>) stops at *t* = 20, 22, 25 for *r* = 8, 27, 216. The Taylor degree with 7<sup>*k*+1</sup>/(*k*+1)! ≤ 1/*D*<sub>*</sub> is 25, 26, 28 at those stages. Both searches terminate in *O*(log *D*<sub>*</sub>) steps.

The 13/*D*<sub>*</sub> phase error and the 26/*D*<sub>*</sub> centered-increment error match the LS-39 budget after the Lipschitz repair. No second rounding of the conditional average is specified, which is the correct choice.

The precision repair is required for the written error claim. It does not change the polynomial bit order.

## 5. Permutations, local completions and scores

A retained window of width *L* contains at most 1+3*L*/(2*w*) whole blocks. On ordinary tests *L* = *K* and *w* ≍ *K*, so this is *O*(1). On periodic tests *L* = *MK* ≤ *K*², so this is *O*(*K*). The written *O*(*K*) therefore covers both schedules. Sample bounds:

| *r* | *K* | *w* | ordinary blocks | periodic blocks, *M* ≤ *K* | log<sub>2</sub>((*w*!)<sup>periodic</sup>) |
| --- | --- | --- | --- | --- | --- |
| 27 | 3 | 1 | ≤ 6 | ≤ 15 | 0 |
| 216 | 6 | 2 | ≤ 6 | ≤ 28 | 28 |
| 1000 | 10 | 3 | ≤ 6 | ≤ 51 | 131.83 |

In every displayed row the completion count is far below *N*. In general

```math
(w!)^{O(K)}
= \exp\bigl(O(K^2\log(K+1))\bigr)
= N^{o(1)},
```

because *w* log *w* = *O*(*K* log *K*) and *K*² log *K* = *O*(*r*<sup>2/3</sup> log *r*).

Package A’s local bound (*w*!)<sup>8</sup> uses a ternary window of width *O*(*K*) and at most eight hidden blocks. That constant does not transfer to D’s periodic windows.

There are at most *N* block steps and *w*! trials per step, hence at most *Nw*! trials. A direct implementation may rescan *O*(*NK*) starts and enumerate (*w*!)<sup>*O*(*K*)</sup> completions. The product remains *N*<sup>2+o(1)</sup> phase visits, each of polynomial bit cost.

A change at step *i* requires *m<sub>i</sub>*−*L* ≤ *B* < *m<sub>i</sub>*+2*L*. The number of affected starts is at most (3*L*+2)/*α*+1. With *α* ≥ 1/*K* and *L* ≤ *K*² this is *O*(*K*³). At *r* = 1000 the crude *α* = log<sub>10</sub> 2 already gives at most 108 ordinary changes and 1005 periodic changes, against *K*³ = 1000. The written *O*(*K*³) is therefore an asymptotic bound with a constant greater than 1. Each affected centered increment has modulus *O*(1), so one forecast changes by *O*(*K*³) and the potential increment is *O*(*T*′*K*⁶). After *N* steps the final grid sums are *O*(*K*³ √(*N T*′)) = *o*(*N*).

Forecast components may be written over the common denominator *D*<sub>*</sub>(*w*!)<sup>*B*<sub>0</sub></sup>. Even this loose denominator has bit length *O*(*N* log(*w*!)) = *O*(*N K* log *K*), which is polynomial in *N*. Score comparison is therefore polynomial-time in the bit model.

The note’s claim that storing all current tests and local completions uses polynomial space is acceptable: both *T<sub>r</sub>* and (*w*!)<sup>*O*(*K*)</sup> are *N*<sup>o(1)</sup>, and *N*<sup>o(1)</sup> is eventually smaller than *N*.

## 6. Periodic schedules

Section 2 sets *L* = *MK* for a periodic proof and requires *q*<sup>2*L*</sup> ≤ √*N* eventually. Section 6 includes 1 ≤ *p*,*M* ≤ *K* in the stage list, then says only “Use §2 cuts exactly”.

For each fixed radix *q* and fixed *M*, the mesh inequality holds at all large *r*. The first stage at which *K* ≥ max(*q*,*M*) and *q*<sup>2*MK*</sup> ≤ √*N* was:

| *q* | *M* | first such *r* |
| --- | --- | --- |
| 2 | 1 | 8 |
| 3 | 1 | 12 |
| 5 | 1 | 125 |
| 5 | 2 | 125 |
| 5 | 4 | 125 |
| 7 | 3 | 343 |

The growing corner *q* = *K*, *M* = *K* is a different statement. There *K*<sup>2*K*²</sup> ≤ √*N* failed at *r* = 27, 64, 125, 216, 343 and held at *r* = 512, 1000, 4096. Eventual success of that corner is consistent with *K* = *o*(*r*). It is not needed for a fixed periodic test.

The block-fitting inequality (*M*+1)*w*−1 ≤ *MK* held for every 3 ≤ *K* ≤ 39 and every 1 ≤ *M* ≤ *K*. Ordinary *M* = 1 is included.

The deterministic list contains every fixed *M* once *K* ≥ *M*. After the centered sums are *o*(*N*) for each fixed *M*, the same limit *M* → ∞ as in §4 removes the periodic limsup. That restoration requires the selector to score the *L* = *MK* windows.

## 7. Hail replay

A dedicated directory `/tmp/phase85-d-complexity.62Khxx` was created on Hail. The Mixed checker, expected output and note were copied there. Python 3.14.4 was used. Both modes were run from that directory.

```sh
python3 -B checker.py
python3 -B -O checker.py
```

Both processes exited 0. Both outputs matched `expected_output.txt` under `diff -u`, with diff exit 0. The SHA-256 of the expected file and of both outputs is

```text
6afd43ce6ca15cc1e12b2567f74d749bc43028f4e78b2dcb3cbe586648724260
```

as claimed in the note. The four output lines are

```text
cuts: retained=697, clocks=2/3/5, linear and nonlinear completions=16
controls: cancellation, exhaustive pair, singular slope, periodic 1/2 -> 1/8
toy width=2, paths=16, forecasts=31, chosen=[0, 0, 0, 0], potential=13/4
toy width=3, paths=1296, forecasts=1555, chosen=[0, 1, 2, 0], potential=89/81
```

The cut test uses the artificial width *N* = 81, *K* = 6. The toy forests use two-valued responses, not the §6 precision rule. The checker never builds the stage test list, never evaluates *B*<sub>*</sub>, and never selects a real shell. The replay confirms the finite certificate. It does not confirm the asymptotic bit bound.

An independent tally script was also run in both modes on Hail. The two tally outputs agreed. Those counts are the finite arithmetic behind §§2–6.

## 8. Required repairs

These repairs complete the written algorithm and its count. They leave the polynomial order unchanged.

1. In §6, state *L* = *K* on ordinary tests and *L* = *MK* on periodic tests, and use those cuts in the retained-start scan, the hidden-block count and the change count.
2. Replace *T*′ ≤ *r*<sup>O(1)</sup>(2*K*²)<sup>O(*K*)</sup>(2*K*+1)<sup>*Kw*</sup> by an explicit product of the displayed ranges, including source type, convention at 5, residues, templates and the *r*+1 grid.
3. Repair *B*<sub>*</sub> so that it bounds the sum of absolute derivatives in every endpoint and input, and multiply the cutoff test by the number of approximated endpoints. Keep *t* = *O*(*N* log *K* + poly(*r*)).
4. Write the change-count constant: (3*L*+2)/*α*+1 ≤ *C K*³ for an explicit *C*, then carry *C* into the potential increment.
5. Record that (*w*!)<sup>*O*(*K*)</sup>, rather than A’s (*w*!)<sup>8</sup>, is the local completion bound, and that the common denominator *D*<sub>*</sub>(*w*!)<sup>*B*<sub>0</sub></sup> is a polynomial-bit overestimate.
6. Keep the finite-certificate disclaimer: the checker does not implement §6.

**Next test.** After those sentences are written, implement the completed selector on an artificial mixed shell with two clocks, one periodic residue and a nontrivial remainder, and compare every local forecast with exhaustive completion. Separately, freeze the explicit tally as a second checker whose only claim is the syntactic count.

## 9. Comparison with Package A

The two algorithms share the cube-root schedule, the auxiliary product law, exact centering, local forecasts and quadratic minimization. Their outputs are different objects.

| Item | Package A | Package D §6 |
| --- | --- | --- |
| Series | Odd weights 2/(*m* 3<sup>*m*</sup>) for ln 2 | Shared labels on ln 3, ln 2, π, and periodic sources |
| Clock | Always 3 | Minimum assigned radix |
| Tests | Bases, frequencies, one-series columns, *r* templates | Mixed radices, residues, *p*,*M* ≤ *K*, mixed templates |
| Grid | 32*r*+1 lengths | *r*+1 lengths |
| Hidden blocks | At most 8, hence (*w*!)<sup>8</sup> | *O*(*K*) on periodic windows, hence (*w*!)<sup>*O*(*K*)</sup> |
| Precision | Ternary tails and 3<sup>3*N*</sup> | Mixed tails, 2<sup>−*t*</sup> and *K*<sup>3*N*</sup> |
| Output | One label function for the ternary logarithm classes | One label function used at every source |
| Checker output | Ternary local phase and artificial A miniatures | Mixed cuts, mixed controls, mixed toy forecasts |

A label *λ*<sub>A</sub>(*m*) computed from ternary scores need not equal a label *λ*<sub>D</sub>(*m*) computed from mixed scores. A’s own note records the mixed extension as conditional on a truncation and mean bound on the common filtration. D §6 proposes a separate joint selector for that gap. Neither checker emits the other’s labels. Neither finite output is a substitute for the other.

A’s §4 bit account remains pending its own complexity review. This report does not accept or reject A’s *m*<sup>7+o(1)</sup> claim.

## 10. Limits

The completed algorithm is polynomial in the numerical index *m*. It is exponential in the binary length of *m*. The argument gives no useful runtime at the first nontrivial width *r* = 216. It gives no effective onset uniform over post-selected patterns. Constant patterns remain translations by the original endpoints. Finite checker agreement is a finite certificate only.

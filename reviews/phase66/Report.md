# Phase 66 research report

**No individual digit of Euler's number has a new infinite-recurrence proof here in base three or higher.** In particular we still cannot specify a recurring ternary digit of $e$. Both binary digits were already known to recur. The strongest new result answers a different question about the first repeat.

In any fixed integer base $b\ge2$, choose any nonnegative integer allowance $h(n)$ with $h(n)/n\to0$. For a set of lengths $n$ of natural density one, **all length-$n$ windows within the first $2n+h(n)$ fractional digits of $e$ are distinct**. Start at digit one, slide by one, and allow overlaps. This holds even for $h(n)=\lfloor n/\log(2n)\rfloor$. The [limit theorem](Limit.lean) and the [finite count](AllBases.lean) are **Kernel-verified** in standalone modules. See the [human proof](Euler.md), [review guide](Review-guide.md) and [verification record](Verification.md).

With $h=0$, at most $O_b(\log^2(2X))$ lengths through $X$ are exceptional. In binary and decimal the explicit bounds are $(15+4L)(9+L)$ and $(15+4L)(10+L)$ respectively, where $L=\lfloor\log_2 X\rfloor$. In binary $r_2(4)=7$, so an unconditional claim for every positive length would be false. The set of exceptional lengths may depend on the base and allowance. Finiteness of that set is open.

## Before and after

| Constant and question | Phase 65 | Reviewed result and evidence | Remaining step |
|---|---|---|---|
| $e$ in all integer bases | Tail counts with a lower cutoff on the first offset | Every sublinear allowance on density-one lengths, including offset zero. **Kernel-verified** [proof](Euler.md) | Exclude or count the remaining Padé coincidences to go below the logarithm-squared order |
| $e$ in even bases | Eventual exclusion under $16(bj+4)<2^i$ | Explicit finite counts, and $3j<2J+2H_b(J)$ for distinct exceptional first offsets $16\le j<J$. **Kernel-verified** [R1](R1Proof.md) | An eventual result for every length |
| $e$ in bases 2 and 3 | A restart bound up to $n^{1/80}(\log n)^{79/80}$ times a small constant | Exponent $1/62$ with complementary logarithmic exponent $61/62$ for the actual first-hit restart. **Paper proof** [derivation](Referee-E.md) | Show enough actual departures fall in that range |
| $e$ in binary | Height-one and height-two exclusions | At fixed marking ratio and height, at most order $1+\log^* X$ adjacent marked pairs with bounded second coordinate through position $X$. **Paper proof** [spacing](Referee-E.md) | Treat unbounded coordinates and every fixed change-index distance. No superlogarithmic transition result |
| $e$ in ternary | Alternation and doubling tests, five-place trigger | Two threshold branches, sharp $1/4$ transfer from 111 in $8e$, local arithmetic obstruction. **Paper proof** with **External input** for the modular rectangle estimate [details](Ternary.md) | Prove infinitely many genuine hits for $e$ or for $2e$ separately |
| $\sqrt2$ in every base | Quadratic norm lower bound | $O(\log X)$ exceptional lengths at fixed allowance, density one for any sublinear allowance. **Paper proof** [§4](Euler.md) | This alone gives no ordinary digit conclusion |
| $\sqrt2$ in ternary | Balanced support lower limit greater than 1.975422 | Lower limit greater than **1.9862** after division by $n^{1/3}$. **Paper proof** and **Finite certificate** [proof](Support.md). Each switch orientation exceeds 0.9931 on the same scale **Conditional** on eventual omission | Exclude omission using the initialized carry, or bound long reflected gaps for the binary problem |
| Golden ratio in every base | Quadratic norm lower bound | Same fixed-allowance and density-one conclusions as for $\sqrt2$. **Paper proof** [§4](Euler.md) | Force a central-third passage on the actual orbit |
| Golden ratio and $\sqrt2$ in ternary | Unit-error false paths | Exact two-cut transport and parity rejection for jumps of size at most one. **Paper proof** [Q §§1–2](Q.md), [corrections](Checks-and-corrections.md) | Even jumps retain information lost in the relaxation. The exact lift recovers the prefix |
| $\log2$ in base 4 | Signed-increment criterion | Shared Taylor and atanh residuals. Infinitely many cuts with no majority would give $D^-\le4/5$. **Conditional** [proof](Signed-sums.md) | Positive upper density of deviations from each fixed mode |
| $\pi$ in base 16 | Same mode criterion | Shared BBP and Machin residuals. Analogous conditional bound $D^-\le16/17$. **Conditional** [proof](Signed-sums.md) | Same missing arithmetic implication |

The best independent theory result is the **exact maximum** $p=0.306303494012352\ldots$ for a stationary one-step base-four Markov law with discrepancy $p/4$, where $p$ is even minus odd first-digit probability. A continuum of laws attains it. [Review draft](Parity.md) · [Full proof](D-proof.md) · [Independent AI reconstruction](Referee-D.md). The upper bound has a Lean reduction. Attainment uses a paper proof and an exact finite certificate.

The strongest limitation is constructive. The [fresh-block example](Controls.md) has logarithm-squared exceptional counts even when all late near-threshold matches start very early. Separately, a sparse stream can satisfy any fixed multiplicative prefix test, omit ternary 1 and have limiting discrepancy one. This is why further digit work must use the initialized arithmetic. Appendix C gives no such separation on the true orbit. Its single-branch return equation is refuted and repaired.

## Evidence and scope

[Appendix verdicts and corrections](Checks-and-corrections.md) · [Literature and scope](Literature.md) · Baseline audit (archived separately) · [Prior receipt](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/verification.md).

**Benchmark diff is zero.** No registered status changed. No repository file, archive or public release was changed. Hail used the frozen Phase 65 mathematics as the input. These are standalone results. There was no Phase 66 repository-wide gate or remote CI run. The working papers are retained to show the objections and the proof search. Their unadopted claims do not override this report or the correction ledger.

**Contributions.** The supplied research brief and Dot provided the Appendix A–C proposals and tests. The existing project supplied the Phase 65 Lean and paper inputs. GPT-6.3 Astra coordinated the work and developed the single-interval proof, all-base and limiting Lean modules, sharpness construction, lower-tail and minimum improvements, and exact replays. Separate Astra workers built R1 and the Markov proof. GPT-6.2 Sol handled the generic Lean count, ternary doubling, moment audit and revised restart estimate. Claude Code Opus 5.5 reconstructed the endpoint proof and reviewed the overlap, sharpness, quadratic and Markov results. Sonnet 5.5 investigated the adjacent columns, signed sums, sharpness and ternary obstruction. Gemini 4 Neon and Carbon investigated ternary returns, general match ceilings and quadratic carries and reviewed the all-base and minimum arguments. Grok 4.7 provided the independent height-three route. Copilot MAI-Code-2 audited the baseline. Cross-model review is internal AI review and is not independent human peer review.

## Two sentences suitable for public use after approval

For every integer base at least two, a standalone Lean proof shows that for a density-one set of lengths, the first twice-the-length digits of Euler's number, even with any prescribed sublinear number of extra digits, contain no repeated block of that length. This extends a [permanently linked earlier result on variable lags](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase65EulerVariableLags.lean#L604-L622) and leaves recurrence of a specified ternary digit open.

The link is for the earlier theorem only. A permanent URL for the new proof requires an authorized repository commit and publication. No material was sent externally.

## Next mathematical decision

1. Prioritize a proof using the **actual** adjacent denominators and the global Euler initialization to distinguish the two return branches. A local proof must reject the finite surrogates in [Ternary](Ternary.md).
2. For a sharper first-repeat count, bound the weighted number of exact coincidences $b^j-b^i=gQ_t$ with the corresponding nearest numerator. Keep the factor $g^2$ and use the true lag.
3. For binary transitions, control growing inverse-lift targets at the balanced index and prove sparsity across all bounded change-index distances. A fixed-height adjacent-pair statement alone does not give this.
4. Seek human review of the carry measure limit and the Markov construction. The [patch plan](Verification.md) leaves main and all archived papers untouched.

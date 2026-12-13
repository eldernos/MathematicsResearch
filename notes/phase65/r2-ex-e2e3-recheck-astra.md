# R2-Ex-E2E3-Recheck-Astra

**Accept with minor fixes.** Of the 16 prior findings, 14 are closed and 2 have local residuals (M5 and n1). **Remaining counts including regressions are 0 Critical, 0 Major, 3 Minor, 4 Nit.** The seven numbered items below are the complete count. No verifier discrepancy remains. I cannot certify zero regressions in the prose.

I checked [the repaired note](w2-ex-e2e3-neon.md) (N) and [the verifier](../../scripts/phase65_w2_ex_e2e3_neon.py) (S) against [the prior review](r2-ex-e2e3-review-astra.md). The principal claims under review are the endpoint and tail bounds, the scope of the B3 comparison, the Padé row estimates and the single-column image theorem. The mixed balanced-index problem remains **Open**. Finite measurements give no asymptotic conclusion or benchmark change.

## Remaining findings

1. **Minor · M5 residual, N228.** Regime 1 lists the binary liminf floors “3/2, 9/2, 15/2 (Lean)” together. [The unsigned theorem](../../NormalityChecker/ComplementaryRadixBounds.lean#L1255) gives 9/2. [The 15/2 theorem](../../NormalityChecker/ComplementaryRadixBounds.lean#L1275) requires $2^n e-p>0$, hence rounding down for a nearest integer. Attach that restriction to 15/2. The stronger unsigned 353/2 paper result does not supply this Lean attribution. In the same row retain $J\ge4$ and $Q_{J+1}\le q$ alongside the divisibility cut for [E2 (4)](w1-e2-euler-lags-astra.md#L72-L78). These are the size conditions for the displayed finite loss.
2. **Minor · n1 residual, N42 versus N74–78.** The opening periodicity equivalence still ends at $2j-K$ with no integrality restriction. Use $j+\lceil j-K\rceil$ for real $K$, or restrict N42 to integral $K$. With binary $(i,j,K)=(1,3,5/2)$ the digits start 1011. Stopping at the last integer position below 3.5 leaves positions 2 and 3 with a vacuous period 2, whereas the required comparison fails at positions 2 and 4. The formal endpoint definition and the scan use the correct convention.
3. **Minor · exact versus asymptotic comparisons, N183, N195, N217.** In particular $l\le z^{1/80}$ gives $z^{l/32}\le\exp(z^{1/80}\ln z/32)$, with strict inequality for $l<z^{1/80}$. [E3b lines 160–164](w1-e3b-euler-greedy-astra.md#L160-L164) choose a multiple of four, so equality cannot be presumed. Use an upper bound as in N279. Likewise the specific two constants at N183 imply the logarithmic estimate, whose unspecified $O_b(1)$ cannot recover those constants. Write an implication. At N195 use $(-1)^k\Delta_k\to1/4$ for the alternating asymptotic. The actual cancellation calculation passes.
4. **Nit · N328.** Insert “such” in “including every residue whose bits …” to keep the $\pm1\bmod8$ qualification explicit. The preceding sentence correctly excludes 3, which also has a long zero run. The precise image theorem and the scoped refutation are correct.
5. **Nit · N242.** Name the full unscaled reference $n^{1/80}(\ln n)^{79/80}$ in the crossover sentence. At $10^{60}$ the power $n^{1/80}$ alone is between 5 and 6. The full reference has floor 730, as printed. This compares scales only, without fixing E3b's unspecified constant.
6. **Nit · N278.** Replace “Balance is necessary for (2)” with “The upper bound fails in general without balance.” For the same binary start the balanced index is 4. Index 2 violates the proposed bound, but unbalanced index 3 gives norm 860,307,561 below 3,288,334,336. The counterexample rules out uniform extension, not every individual unbalanced success.
7. **Nit · N172.** The summary row puts both eventual bonuses beside the $i_*$ start. Repeat $i_9(n+2;2)$ and $i_{17}(n+3;2)$ there. These are stricter cuts than $i_*(n;2)$, even though the leading asymptotics agree. N137–147 and N162 give the right cuts and lag restrictions.

## Disposition of every prior finding

| ID | Status | Re-check evidence |
|---|---|---|
| C1 | Closed | N323–339, N359, S1171–1189. A fixed class gives a bijection modulo $2^{g-3}$ in $t$, hence fixes $k\bmod 2^{g-1}$ and the next residue. The two free witnesses below cannot satisfy the example's $v+w\le241$. For $\rho=0,r=1$, $Q_0=1$ gives $t=0$ for every $g\ge3$. The false interval equivalence is explicitly rejected. Only unrestricted single-column image prohibitions are refuted. |
| M1 | Closed | N324–326, N359. At $h=1,2$ oddness and the image modulo 8 force $\lvert \beta'\rvert =1$. Its valuation bound $1+\log_2(k'+2)=o(g)$ excludes this eventually. The text's general bounded range includes an already settled endpoint, but explicitly identifies 3 as the first unresolved rounded case. The rounded test admits 7 there. A bounded second coordinate does not imply a product below 9. General bounded $h\ge3$ remains unresolved by this argument. |
| M2 | Closed | N188–197, S402–415. The B3 cutoff and the stated absolute estimates have the claimed ceiling. Both scale bounds are present. For $\alpha=\beta=k$, $x-y-2xy=1/(8k^2)+O(k^{-3})$, giving $\lvert \Delta_k\rvert \to1/4$ and $C(q)\sim k^2/2$. I checked nearestness and $0.24<\lvert \Delta_k\rvert <0.26$ at 49, 50, 99 and 100, including odd signs. No radix realization is inferred. |
| M3 | Closed | N198–202. Dividing the B3 majorant by the unconditional $J\gg\log N$ proves sufficiency. The converse comparison concerns the majorant under a transition-count upper bound only. |
| M4 | Closed | N211–215, S915–945. With $a\le v/2+O_b(1)$, the ratio is $O_b(b^{-3v/8})$. Thus $s\lVert qe\rVert\ge f_u-f_v$ yields the factor $b^{v-a}\ge b^{u+K}$. Independently $H_5=6$ and $t(5)=10$ in binary. No run/first-hit comparison is needed. |
| M5 | Partial, Minor 1 | N221–231. The greedy and literal estimates are two-sided, the general E2 estimate one-sided. The table separates unit primes, noncoincidences, reduced fractions, endpoints, early and late pairs, decimal thresholds, effective and asymptotic waits, and the separate control real. The remaining evidence qualification is local to Regime 1. |
| M6 | Closed | N233–242, S808–911. Both proxy constants, the positive-deficit balance check, all three logarithm conventions and the crossover reproduce independently below. No exact Euler threshold or universal dominance is claimed. |
| M7 | Closed | N268–281, S417–514. The row contains both squares multiplied by $b^{(m-d)_+}$. Adding $d$ to this exponent gives $\max(d,m)$. Index $k-1$ supplies $35/22$ for $k\ge2$ and $7/8$ at $k=1$. The upper estimate assumes balance. At $(2,20,22,0,2)$ the norm is 87,262,932,409 versus 1,677,721,600. The budget is E3b's balanced one and an exponential lower bound requires $d\ge\delta n$. |
| m1 | Closed | N256–266, S346–381. The weak $7/4$ and strict $10/11$ factors give a strict floor with $C_1=35/22$, distinct from $A_1=120/77$. Both factors in $A_k$ increase for $k\ge2$, starting at $56/33$ and tending in product to 2. |
| m2 | Closed | N116–125, S616–650. The guard precedes both counters. The empty set at $j=2$ contributes nothing. All 12 affected cells and all pair counts agree below. |
| m3 | Closed | N137–147, N162. For even bases the cuts use 16 and 32. The 17 branch requires $3\mid b^j-b^i$ for every candidate, automatic for positive starts in classes 0 and 1 modulo 3, and equivalent to even lag in class 2. The binary $+4$ is confined to even lags. |
| m4 | Closed | N47, N109–114. At $j'=t_j+1$ the match length is $g_j-1$, so the E2 deficit is $t_j-g_j+2$. Both $X=t_m+1$ and the two-unit enlargement of $K$ are present. |
| m5 | Closed | N341–346, S1191–1276. The two endpoint inequalities and the independent run check below cover all 460 indices. |
| m6 | Closed | N56, N205, N252, N268, N363 and S307–344, 417–520, 732–801, 947–993, 1356–1419. The diagonal interval uses both endpoints, the off-diagonal test compares the lower ratio against its upper end, and the distinct counts below agree. S labels the truncated coefficients $p$. |
| n1 | Partial, Minor 2 | N56–58, N74–89, N103–108. Integral multipliers, existential starts, rounded thresholds, the smaller window and fixed-$c$ dependence are present. Only N42 retains the unrounded endpoint. |
| n2 | Closed | N129–131, N164, N175. The proof counts every $j\le2Y$, including $j\le Y/2$, with $O_b(\log Y)$ possible lengths per endpoint. The deleted initial strip is logarithmic. |

## Independent finite checks and dependencies

I used consecutive continued-fraction convergents of $e$ at indices 2199 and 2200, checking their determinant and agreement on digit floors and nearest integers. S uses a factorial enclosure through 2200 instead. For each base I enumerated $1\le j\le600$ and every $0\le i<j$ with $i^2\ge j$ directly, storing endpoint sets and counting pairs. The entries are ordered by $K=0,2,4,8$.

| Base | Endpoints | Pairs |
|---:|---|---|
| 2 | 0, 2, 5, 7 | 0, 2, 7, 22 |
| 3 | 0, 1, 3, 8 | 0, 1, 4, 19 |
| 4 | 0, 0, 2, 8 | 0, 0, 3, 20 |
| 6 | 0, 0, 3, 7 | 0, 0, 4, 19 |
| 10 | 0, 0, 2, 6 | 0, 0, 3, 17 |
| 7 | 0, 0, 2, 7 | 0, 0, 3, 18 |

- **Coverage.** Direct enumeration without the coprime-part filter gave 720 distinct triples, 544 original and 176 boundary cases, minimum endpoint slack 1 and maximum pair ratio $5/12$. The two bases give 562 starts, 2,248 balanced rows and 2,248 distinct unbalanced checks (1,124 start/index combinations per base). There are 16 signed tests per base on 4 binary and 7 ternary edges. The hybrid has 201 changes below 900, hence 200 internal rows and 199 adjacent row pairs. Both enclosure endpoints confirm 24 diagonal and 552 off-diagonal cases in the $k=0$ box. The global minimum follows algebraically from $2(e-2)>1$ and $m=q+|P-2q|$.
- **Proxy reconstruction.** I bounded $\ln x$ for 2 and 10 by the odd series for $2\,\mathrm{atanh}((x-1)/(x+1))$ with a geometric tail, then compared integer 80th powers at both endpoints. For exponents 5, 6, 12, 20 the triples (natural log, floored binary log, binary log) are (12,17,18), (15,21,22), (37,52,53), (78,111,112). The 600, $2^{44}$ and cubic columns respectively give (4,7,25,51), (—,—,—,18) and (—,40,96,174). At $10^{60}$ the first two reference floors are 730 and 1047 against a cubic upper bound of 593.
- **Free columns.** Directly summing $(-1)^k\sum_{n=0}^{80}(-1)^n\binom{k}{n}\prod_{i=1}^n(k+i)$ modulo $2^{40}$ gives $(9,49449855433)$ at 375937624308 and $(-9,-478515202121)$ at 320274996778 for consecutive columns. N310 bounds every omitted coefficient by divisibility by $2^{40}$. [E3a Proposition 5.2](w1-e3a-euler-literal-opus.md#L275-L279) fixes the actual index and the signs. Rounding the strict magnitude bound gives a necessary test only.
- **Finite bridge.** At $\lambda=1/2$, $g\ge v/3$ and $w\ge v/2$ give $g-h\ge(v+w)/18-1-\log_2 3$. Balance gives $v+w\ge2(B-1)$. Thus the integer drop must reach at least $\lfloor(B-1)/9\rfloor-2$. The binary cap $H_N\le N+1$ also holds at the exceptional start 5 by the direct $H_5=6$ check. Consequently $v\ge242$, $g\ge v/3$ and $g\le(v+1)/2$. Squaring the recurrence values independently gives $485\le v+w\le9544$ and $\lfloor(\lfloor2(\operatorname{bitlen}(Q_{k'+1}^2)-1)/3\rfloor+1)/2\rfloor\le B$ throughout. Grouping equal bits across 1,102,734 bits gives maximum 19 at 301 and centered drop 19 at $g=337$. The minimum margin below even $\lfloor(B-1)/16\rfloor-2$ is 3 for $41\le k'\le500$.

These are **Finite certificate** checks. The general implications use [E2 §§2–3](w1-e2-euler-lags-astra.md#L114), [E3a §§4–5](w1-e3a-euler-literal-opus.md#L220) and [E3b §§1–4](w1-e3b-euler-greedy-astra.md#L20) as paper inputs with their existing evidence labels. I checked the relevant hypotheses and statements. I did not rebuild Lean, rerun the upstream polynomial certificate or re-review the external comparison literature.

## Windows replay receipt

The branch was `research/phase-65-classical-repetitions` at `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Both targets and the prior review were untracked. Raw bytes identify the revision. I read both targets immediately before launching the two processes and again after both completed. Both stages matched the requested fingerprints, with no BOM.

| Target | Stage | Bytes | LF | CR | SHA-256 |
|---|---|---:|---:|---:|---|
| N | Before | 76150 | 415 | 0 | 80dcc34bc66035b4e78ff85f53b39986feb7e59d24af0df537b1da044d4136ed |
| N | After | 76150 | 415 | 0 | 80dcc34bc66035b4e78ff85f53b39986feb7e59d24af0df537b1da044d4136ed |
| S | Before | 63072 | 1470 | 0 | d80c3dfcd1509b8ea6e6aa8e206a90d4ad3a4f497ba0333387908126e02a2a54 |
| S | After | 63072 | 1470 | 0 | d80c3dfcd1509b8ea6e6aa8e206a90d4ad3a4f497ba0333387908126e02a2a54 |

Windows 11 build 26300, AMD64, CPython 3.13.13 (Anaconda), repository root, 2026-12-13 UTC. No random sampling or external data. Both runs completed.

~~~powershell
python -I -B scripts/phase65_w2_ex_e2e3_neon.py
python -I -B -O scripts/phase65_w2_ex_e2e3_neon.py
~~~

| Mode | Start UTC | Seconds | Exit | Stderr bytes | Stdout bytes | LF / CR | Checks |
|---|---|---:|---:|---:|---:|---|---:|
| Ordinary | 13:55:03.828625 | 8.098 | 0 | 0 | 4065 | 34 / 0 | 1822359 |
| Optimized | 13:55:03.828981 | 7.723 | 0 | 0 | 4065 | 34 / 0 | 1822359 |

The captured stdout buffers compared byte-for-byte equal, pure ASCII with LF endings. Both have SHA-256 `5153a8cf1a1c56aba4964566e6e1d5b56d5fdd84c5bce82f9cda59bc1a6da019`. Both empty stderr buffers have SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The total counts successful calls to the live check function, including guards.

My separate Python AST walk parsed the raw source without importing S. Among 12,623 nodes there were zero float/complex literals, zero constructor calls, zero matching names, zero matching attributes, zero `ast.Div`, zero `ast.Assert` and zero `ast.Pow`. S35–38 checks integer types and a nonnegative exponent before ordinary exponentiation. S28–32 raises on failure in either mode.

Codex GPT-6.3 Astra high conducted this targeted re-check without delegation. Cross-provider AI review is internal review and **not independent human peer review**. Only this report was created. No audited file was edited and no commit was made.

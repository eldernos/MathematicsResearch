# Phase 84 · E · Recheck 1 of the Package E (Thin) repairs

*Wave 3 fresh recheck, written by Anthropic Opus 5.5 as an AI reviewer. Reviewed commit `368be02bbc9c0707e4edd772ef3dc0fc39754efa`, tree `112bcbd07bed005079f0e4f6b2a79fa3e0dc00e5`, both checked before any edit. The repair under review is `74914a59` (`git diff dc1b8f25..74914a59 -- notes/phase84/Thin/`, README only; `368be02b` does not touch the package). **Cross-model review is not independent human peer review.** Finite checks establish finite facts only. No benchmark status changes, and nothing here bears on the normality of ln 2 (`BC-09` unchanged).*

Inputs read: [`reviews/phase84/E-review.md`](E-review.md), [`notes/phase84/Thin/README.md`](../../notes/phase84/Thin/README.md) at the reviewed commit, and the repair diff above.

## 0. Verdict

**Overall: ACCEPT WITH MINOR REVISIONS.** Every finding of `E-review.md` is resolved, including the blocking E1.2 finding. The primary hypothesis $\rho\,T_{\rho-1} = o(X_\rho)$ is correct, and the proof now uses it at each step. The repair also introduced one new defect. The parenthetical generalization added to Corollary 2.2, "(more generally, $\rho\,\beta(T_{\rho-1}) - \tfrac12 T_{\rho-1} = o(X_\rho)$)", is false as stated (§1.1 below). The E-review itself recommended this form as the "sharp form", so the slip started in the review. A one-clause fix repairs it. Nothing else regressed. The finite-certificate files are byte-unchanged.

| # | Finding (E-review) | Location at `368be02b` | Status |
|---|---|---|---|
| 1a | E1.2: hypothesis $\rho\,T_{\rho-1} = o(X_\rho)$ in Cor. 2.2, ledger, summary item 2 | README l. 17, 28, 87–96 | **Resolved**, with the new defect R1 in the parenthetical (§1.1) |
| 1b | E1.2: sharp counterexample under $T_{\rho-1} = o(X_\rho)$ | Remark 2.3, l. 98 | **Resolved** (nit N1) |
| 1c | E1.2: "base-729 block counting" removed; Maxfield 1953 `External input` | l. 87, 89, 96, 328 | **Resolved** (no match for "block counting") |
| 2a | E2.1: $3 \le k \le 7$ values $8,6,6,4,5$ and $1/2,1/2,7/12,1/2,5/8$ | l. 130 | **Resolved**; recomputed independently |
| 2b | E2.1: triadic boundary terms; finite queue certificate described accurately | l. 121–125 | **Resolved**; arithmetic rechecked |
| 2c | E2.2: summary item 3 scoped to Thm 3.2 / Cor. 3.3 | l. 18, 104 | **Resolved**; "every finitely-…" and "Closing the open regime" are gone |
| 3a | E3.2: $B^*(n) \subset (l_n, B_n]$, citing `BA-320` | l. 204 | **Resolved** |
| 3b | E3.2: $K_r/5 \le w \le K_r/3$; boundary shell split by width | l. 198–200, 206 | **Resolved**; inequalities rechecked |
| 3c | E3.2: exceptional count "in the shell $[3^r, 3^{r+1})$" | l. 198, 202 | **Resolved** |
| 3d | E3.2: Azuma–Hoeffding and Weyl as `External input`; "binary" | l. 16, 32, 194, 206, 329–330 | **Resolved** |
| 4a | E4.1: base-3 scope; $10^{-9}$ tolerance in checker §D | l. 34, 231, 280 | **Resolved** |
| 4b | E4.2: `hmean` hypothesis in summary, ledger, "in particular", Cor. 5.3(1) | l. 14, 21, 35, 63, 267, 270 | **Resolved** |
| 4c | E4.2: per-class budget renamed $\gamma(X)$ | l. 21, 35, 62, 223, 271–274 | **Resolved**; no stray $\beta$ budget left |
| 4d | E4.2: "$X \ge 3$ / $X \ge X_0$"; §6 scope; §E labelled an illustration | l. 268, 287, 35, 267 | **Resolved** |
| 5 | E5: `BA-311` rationale; $m'$ defined; $\mathcal T$ `Open` | l. 61, 296, 36 | **Resolved** |
| 6 | Zero regressions; checker hashes unchanged | §2 below | Hashes **unchanged**; one regression (R1) |

## 1. Item-by-item audit

### 1.1 E1.2 (blocking): resolved, with one new defect

**Primary hypothesis.** Corollary 2.2, ledger row E1.2 and summary item 2 all state $\rho\,T_{\rho-1} = o(X_\rho)$. I rederived proof (1). $T_{\rho-1}$ is even for $\rho \ge 2$, so $\beta(T_{\rho-1}) \le T_{\rho-1}/2$, and the old classes supply at most $\rho\,\beta(T_{\rho-1}) - \tfrac12 T_{\rho-1} \le \tfrac{\rho-1}{2}T_{\rho-1}$ continuations. This yields $\beta(X_\rho) \ge \lceil\lfloor X_\rho\rfloor/2\rceil - (\rho-1)\beta(T_{\rho-1}) \ge \tfrac12 X_\rho - \tfrac\rho2 T_{\rho-1} - 1$, which is correct. Proof (2) uses $\tfrac{\rho-1}{2}T_{\rho-1} = o(J_\rho)$, which now follows from the hypothesis. The application $X_\rho = T_\rho/\rho$ gives $\rho\log_2 T_\rho = o(T_\rho/\rho)$, also correct.

**R1 (required, new in `74914a59`).** The parenthetical "(more generally, $\rho\,\beta(T_{\rho-1}) - \tfrac12 T_{\rho-1} = o(X_\rho)$)" is $\Sigma_\rho(T_{\rho-1}) = o(X_\rho)$. This condition alone does not imply either conclusion. Every class born by $T_{\rho-1}$ has count at most $\rho - 1$ there, so $\Sigma_\rho(T_{\rho-1}) \ge \beta(T_{\rho-1}) \ge T_{\rho-1}/(2(\rho-1))$. That is $o(X_\rho)$ whenever $T_{\rho-1} = o(\rho X_\rho)$, which still allows $X_\rho \asymp T_{\rho-1}$. Here is a counterexample:

- In each range $\rho - 1$, open classes on $(T_{\rho-2}, T_{\rho-1}]$ in consecutive groups of exactly $\rho - 1$ odd integers, and give each older class its one allowed continuation first. The older classes number $O(T_{\rho-2}) = O(\log T_{\rho-1})$. Then $\beta(T_{\rho-1}) = \tfrac{T_{\rho-1}}{2(\rho-1)} + O(\log T_{\rho-1})$, and $\Sigma_\rho(T_{\rho-1}) = \tfrac{T_{\rho-1}}{2(\rho-1)} + O(\rho\log T_{\rho-1}) = o(T_{\rho-1})$.
- Take $X_\rho = 2T_{\rho-1}$. On $(T_{\rho-1}, X_\rho]$, first give each old class one continuation, then make every remaining odd integer a fresh birth with no further element in $(T_{\rho-1}, X_\rho]$. Continue the next ranges by the same rule.

The construction is all-thin, and every class is infinite because it gains one element in every later range. The deferred-reuse clause holds, and $\Sigma_\rho(T_{\rho-1}) = o(X_\rho)$. However, $\beta(X_\rho) = \tfrac14 X_\rho + o(X_\rho)$ and $\beta(X)/X \le \tfrac14 + o(1)$ across range $\rho$, so $\limsup \beta(X)/X = 1/4 \ne 1/2$. Also, $|U_6 \cap [1, J_\rho]|/J_\rho \to 1/2 < 728/729$, so conclusion (2) fails and Phase 78 Theorem 4.2 at $r = 1$ cannot be invoked.

*Fix:* delete the parenthetical, or replace it by "more generally, $\Sigma_\rho(T_{\rho-1}) = o(X_\rho)$ **and** $T_{\rho-1} = o(X_\rho)$". With both conditions, $(\rho-1)\beta(T_{\rho-1}) \le \Sigma_\rho(T_{\rho-1}) + \tfrac12 T_{\rho-1}$ gives $\beta(X_\rho) \ge \tfrac12 X_\rho - o(X_\rho)$. At most $\Sigma_\rho(T_{\rho-1}) = o(J_\rho)$ windows are unserved, so the proof goes through. The primary hypothesis $\rho\,T_{\rho-1} = o(X_\rho)$ implies both. The correction to E-review §1.2 is that its "sharp form" needs the same second condition.

**Remark 2.3 (counterexample).** I rechecked it. With $g_\rho = \lfloor\sqrt\rho/2\rfloor \ge 2$ for $\rho \ge 16$:

- $\#(\mathcal O \cap (T_{\rho-1}, X_\rho]) = \tfrac{g_\rho - 1}{2}T_{\rho-1} \ge \tfrac12 T_{\rho-1} \ge \beta(T_{\rho-1})$.
- The room of the range-$(\rho-1)$ cohorts is $(\rho - \lfloor\sqrt\rho\rfloor)\cdot\tfrac{(1-o(1))T_{\rho-1}}{2\lfloor\sqrt\rho\rfloor} \ge (\sqrt\rho - 1)(1-o(1))\tfrac{T_{\rho-1}}{2}$. This exceeds $\tfrac{g_\rho-1}{2}T_{\rho-1}$ because $g_\rho \le \sqrt\rho/2$.
- Groups have size $s_\rho = \lfloor\sqrt{\rho+1}\rfloor \le \rho$, and later continuations are single elements, so every class is thin and infinite.
- Births are $o(X)$ in every range, so $\beta(X)/X \to 0$ and the served cuts have density 0.

*Nit N1:* "falsifying both conclusions" overstates it. The remark falsifies the density claims of (1) and (2), $\limsup\beta/X = 1/2$ and $U_6$ upper density 1, which are what the corollary's proof needs. It does not show that the nonnormality claim in (2) fails. Suggested wording: "falsifying conclusion (1) and the density claim in (2)". The ad hoc start "$X_{15} := T_{14}$ with standard tower-block grouping up to $T_{14}$" is harmless.

**Secondary repair.** "Base-729 block counting" no longer appears. Maxfield 1953 is cited only for the optional base-3 clauses, as `External input` (l. 87, 89, 96, 139, 328). $\mathcal T$ is refuted directly in the admissible base 729.

### 1.2 E2.1 and E2.2: resolved

**$3 \le k \le 7$ enumeration.** I reran the checker's criterion, unserved iff `(k*j % 48) + k <= 24` on the cycle $C_k = 48/\gcd(k,48)$, in a separate script. Results:

| $k$ | $C_k$ | max served run | served density |
|---|---|---|---|
| 3 | 16 | 8 | 1/2 |
| 4 | 12 | 6 | 1/2 |
| 5 | 48 | 6 | 7/12 |
| 6 | 8 | 4 | 1/2 |
| 7 | 48 | 5 | 5/8 |

These match l. 130 exactly. Each value is below $(1-3^{-k})^r$ for $r \le$ max run; for example $(26/27)^8 > 0.73$.

**Boundary terms.** The Stage-1 count $12\lfloor n_t/24\rfloor + \min(n_t \bmod 24, 12) \le n_t/2 + 6$ holds in both cases of the remainder. For Stage $s \ge 2$, $L_s = \sqrt{3P_s/128} \le \sqrt{3\nu/2048} < \sqrt\nu/26$ holds, with $0.03828 < 0.03846$, and $\sum_{s \le s_{\max}} L_s/2 < L_{s_{\max}}$ holds because the $L_s$ grow geometrically with ratio 2. At $X = 120001$, $T + 1 = 11$, $\sqrt{\nu(X)}/26 < 13.4$, and $11(6 + 13.4) < 215 < 0.0018X$. Then $\tfrac12 - \tfrac{513}{2048} - 0.0018 > 0.2477 > 0.247 > \tfrac7{32}(1 + 2/X)$. The finite part is now described accurately: `forced_hole_births == 0` on $[33, 120001]$ and $\beta(120001) = 30011$. The induction starts at the least failure $m \ge 120003$, which is sound.

**Summary item 3 and §3 intro.** Both now claim only "every layout satisfying some $(\mathrm H_{k,M,a,r})$", in particular Prop. 3.1's witness at $(6,8,4,1)$. Both record the equidistributed-hole layout as open, and §7 lists it as next test 2. No overclaim remains.

*Nit N2 (Cor. 3.3, l. 151):* the proof writes "$48 \mid P_s$ and $24 \mid L_s$". The step "the block $[48q+24, 48q+30)$ meets the hole only when $48q \bmod P_s < L_s$" uses $48 \mid L_s$. That is true, since $L_s = 3\cdot 2^{s+2}$ is divisible by 48 for $s \ge 2$, and E-review §2.2 stated it. Write $48 \mid L_s$.

*Nit N3 (pre-existing, Thm 3.2 proof, l. 143):* "non-9-repeating representation" should read "the expansion not ending in repeated digit $b - 1$".

### 1.3 E3.2: resolved

- **Block position.** At l. 204, $B^*(n)$ is chosen in the retained half $(l_n, B_n]$, whose exponents form an interval $I_n \subset [0, K_r)$. The text cites the third clause of `BA-320` for why a block near $u_n$ fails. The block exists because the half-window holds $K_r$ odd integers and $2w - 1 < K_r$.
- **Width.** For $\rho \in \{L-1, L\}$ with $L = L(3^{r+1})$ and $\rho \ge 4$, the chain is $w_\rho \ge \rho - 1 \ge \tfrac35(\rho+1) \ge \tfrac35 L = K_r/5$, and $w_\rho \le \rho \le L = K_r/3$. The boundary shell is split by width, with LS-28 §3 (1) applied to each part (l. 206).
- **Wording.** "In the shell $[3^r, 3^{r+1})$" is fixed. Azuma–Hoeffding (Zhao 2022, Thm 9.2.8) and Weyl's criterion (Weyl 1916) appear as `External input` in the theorem header, the proof, the ledger and the references. Summary item 1 and ledger E3.2 say "binary".

### 1.4 E4.1 and E4.2: resolved

- **`hmean` hypothesis.** It appears in the summary preamble (l. 14), summary item 4 (l. 21), the prior-results row (l. 63), ledger E4.2 (l. 35), the Cor. 5.3 preamble (l. 267) and the "in particular" sentence (l. 270). The §5 lead (l. 223) is phrased as "discharge `hmean`", which is accurate.
- **Budget.** The budget is $\gamma(X)$ throughout. It is explicitly marked "distinct from the birth count $\beta(X)$" (l. 21, 271), and the conclusion reads $\gamma(X) = \omega(\sqrt X)$. Every remaining $\beta$ denotes the birth count.
- **Cutoff.** "For every real cutoff $X \ge X_0$" replaces the contradictory "$X \ge 3$" wording, and "$X_0 \ge 3$" is only a threshold.
- **§6 scope.** §6 (l. 287) limits the barrier to `hmean` at logarithmic lag, and to `hmean` plus a step-$\Delta_r$ progression Azuma union bound at any lag. It explicitly leaves open the non-`hmean` mechanisms and the non-Azuma large-lag routes, such as the conditional second-moment route.
- **§E and §D.** §E is labelled a "finite-scale illustration of (5.5)". The E4.1 ledger and §6 state the $10^{-9}$ `isqrt` margin, and §6 keeps "$> 4/5$" as the exact check at $r = 5$.
- **Base-3 scope.** Def. 5.0 states the base-3 scope with the routine base-$b$ extension (l. 231).

### 1.5 E5: resolved

- **`BA-311` row (l. 61).** The row now gives the correct reason. E1 and E2 steer through births and (1.1) alone, and they are consistent with `BA-311` because they work at positive birth density. E3.3 and E4 are method limitations at zero density.
- **$m'$.** It is defined at l. 296 as $m' := m/3^{v_3(m)}$, with $\mathrm{ord}_1(3) := 1$.
- **Status.** $\mathcal T$ remains `Open` (ledger E5, §0, §6).

## 2. Regressions and certificate files

- `git diff --stat dc1b8f25..368be02b` on `checker.py`, `expected_output.txt` and `inputs.json` is empty. Only `README.md` changed, with 71 insertions and 55 deletions.
- LF SHA-256 at the reviewed commit:

| File | SHA-256 | Matches E-review §6 and README §8 |
|---|---|---|
| `checker.py` | `d2909755f8305d81c3f3734f61e20a61bec16fc78b03b1fa05a5a668b96ab5b0` | yes |
| `expected_output.txt` | `1f253185a39a4a9c037badf4b6dfb23a930b76e4b8e3c3ed481dad62a0ba29ae` | yes |
| `inputs.json` | `f85659e9181db317ffccd970a04e28aee3ce0e028fdeaa0998507e9ecbbdca7a` | yes |
| `.gitattributes` | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` | yes |

- CR bytes: 0 in `checker.py`, `expected_output.txt`, `inputs.json` and `README.md`. I did not run a new Hail replay in this recheck. Because the checker inputs and outputs are byte-identical, the Wave 2 and Wave 3 Hail replays (byte-identical under `-I -B` and `-I -B -O`) still apply.
- New anchors resolve. `#21-the-tower-range-carry-forward-slack-bound` matches the renamed §2.1 heading, and no link to the old `…-slack-identity` anchor remains.
- **Regression search.** I read every hunk of the diff. The only regression is R1, the unproved and false "more generally" parenthetical in Cor. 2.2, which was not present at `dc1b8f25`. N1 and N2 are nits.

## 3. Required repairs

1. **R1 (Cor. 2.2, l. 87).** Delete "(more generally, $\rho\,\beta(T_{\rho-1}) - \tfrac12 T_{\rho-1} = o(X_\rho)$)", or add "and $T_{\rho-1} = o(X_\rho)$" to it.
2. **N1 (optional).** In Remark 2.3, change "falsifying both conclusions" to "falsifying conclusion (1) and the density claim of (2)".
3. **N2 (optional).** In the Cor. 3.3 proof, write $48 \mid L_s$.
4. **N3 (optional, pre-existing).** In Thm 3.2, write "not ending in repeated digit $b - 1$".

After R1, no claim in the package has a failed step that I could find, and $\mathcal T$ remains `Open`. Benchmark statuses are unchanged. **Cross-model review is not independent human peer review.**

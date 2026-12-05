# Phase 49 Lane C — Cross-provider adversarial review of `w2-c-lambert-global-sol.md`

- **Reviewer:** `R-C-Global-Sonnet` (`claude-sonnet-5-5`), branch `research/phase-49-infinite-digit-laws`.
- **Targets (authored by Sol / Codex):** [`w2-c-lambert-global-sol.md`](w2-c-lambert-global-sol.md) (20,021 bytes, SHA-256 `bba21c7c88a1d080cb8a251e1ad3447677ec432d59ede70b5ae9c07fba948efc`) and [`scripts/phase49_c_lambert_global_sol.py`](../../scripts/phase49_c_lambert_global_sol.py) (17,380 bytes, SHA-256 `3a03004d7756e6d116a70f5c6f2b21755f389ba8f0831637571ea13705484be0`).
- **Owned file:** this note only. No other file was edited, no git command was run, no `lake build` was run. All independent code lives in the session scratchpad (outside the repository); the core of it is reproduced in Appendix A.
- **Environment:** Windows host, Python 3.13.13. The Lean file was read, not rebuilt.
- **Evidence labels:** project standard (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). A finite computation is a finite certificate and nothing more.
- **Status of this review:** it is **cross-provider AI review. It is not independent human peer review.** No step of this note, of Sol's note, or of the replay scripts has had human peer review. No finite digit statistic is used anywhere.

## 0. Verdict

### **Accept with minor fixes** — 0 Critical, 0 Major, 8 Minor, 2 Informational

I looked for a false implication, a counterexample, a hidden infinite branching, a soundness leak through negative residuals, and a circular or unsound script check. I found none. Every mathematical claim in the note survived a line-by-line reading and a battery of independent exact computations (§2–§6). The remaining issues concern the *definition and significance* of the "signed stratum" statement (F1, F2), evidence labelling (F3), presentation of the effective bound (F4), and the scope of the replay script (F5, F6).

| # | Claim in the note | My verdict | Recommended label |
| --- | --- | --- | --- |
| 1 | Every odd-denominator rational in $(1/2,5/8)$ is attained | **Verified.** Proof checked; independent exact replay on 20,504 odd-denominator fractions, 0 failures | `Lean-supported paper proof` (block identities, carry laws, upper enclosure, `c₂=3` kernel-verified; the rational forward rules are paper, not formalized) |
| 2 | For each fixed $e$, finitely many members of $E$ with $v_2(q)\le e$, effective bound $Q(\max(0,e-2))$ | **Verified.** Induction is sound; every ingredient inequality checked numerically with 0 violations. The bound is valid but astronomically weak (§3.4) | `Lean-supported paper proof` |
| 3a | Every excluded rational has a finite signed continuation certificate | **True** by Kőnig; the statement is existential and no signed certificate is produced (F2) | `Paper proof` (existence) |
| 3b | Every fixed-depth signed stratum is finite, for all $k\ge0$, beyond $k=424$ | **True under every reading** of the stratum, because the proof uses an explicit *positive* path and never steers an arbitrary chain; but the set is not precisely defined and its significance differs by reading (F1) | `Paper proof` |
| 4 | $|E^{(2)}|=102$, $|E^{(3)}|=118$; 19 new exclusions; max denominator 5,308,416 | **Verified.** All 118 killed by my independent tree with the profile 12/59/31/16; dead-state sets re-derived by brute force; the 19 new roots terminate inside kernel-verified positivity (levels ≤ 4) | `Finite certificate` conditional on Phase 48 `Paper proof` inputs (§5.3); 5 of the 118 are `Kernel-verified` in Lean |

## 1. Reproduction receipts

I ran every mode under `python -B` and `python -B -O`. All eight runs exited 0 with empty stderr, and stdout is byte-identical across `-B`/`-B -O` in every mode. Sizes and SHA-256 digests equal the note's §6 exactly.

| Mode | Bytes | SHA-256 (both interpreters) |
| --- | ---: | --- |
| default | 913 | `5b32340e600a06af8ac0a5b1de2ccac3fb24ff62ab2a0eb3448cfe97b7acd01e` |
| `--trees` | 70,953 | `d56b0671b6126d646ab9cc77fdeb435f8bd8e746c06fde3aad8685aed3ea3ae3` |
| `--budget-two` | 1,373 | `bf1d434c64b29aae59394af8fbd5627abf354a6d51cc56fe17136f0b39cebf8b` |
| `--budget-three` | 1,784 | `894f271ac17c087dad3d9bf21bf6e950558850416a10757f8f8c1957fc7c9d59` |

(The default run takes about 6.5 s here.) The printed counts, budget profiles, leaf census (752 `G`, 27 `range`), prime support `{2,3,5,7,11}`, odd parts and valuation range `2..13` for the 99 prior exclusions all match the note.

**Static checks (AST).** Zero float literals; zero `assert` statements; no `float`, `round`, `open` or `math.sqrt` calls; imports are `collections, fractions, functools, math (gcd, isqrt), pathlib, re, sys`. The script has 30 true-division sites; by inspection each has a `Fraction` operand (`h`, `v`, `z`, `u`, `s`, `mesh`), and one is `Path / str`, so no int/int division can leak a float. All checks use `require(...)`, which raises, so `-O` does not disable them. This confirms the note's "zero floats, zero `assert`" statement.

## 2. Claim 1 — every odd-denominator rational in $(1/2,5/8)$ is attained

### 2.1 Proof audit

Notation as in the note: $z=bx-1$, $h=1-pz$, block output $v=c-jh$, $[y]_<=\lceil y\rceil-1$.

1. **Even-product rule.** For $0<z<1/4$ and $p=2[1/(2z)]_<$: $p\ge4$ is even (since $1/(2z)>2$), $pz<1\le(p+2)z$, so $0<h\le 2/(p+2)\le1/3$ and $h\le 2z$. ✓
2. **Strict floor.** $j=[c/h]_<$ gives $0<c-jh\le h$. ✓ **Multiplier bounds:** $j\ge2$ always: carry 1 has $1/h\ge3$; carry 2 has $2/h\ge6$ so $j\ge5$; carry $\ge3$ even-product rows have $p\ge6$, $h\le1/4$, so $j\ge11$; the $p=4$ row has $h<5/16$ so $j\ge9$; negative rows use $j=2$ with $t\ge3$ (because $s<5/16$ gives $(c-2)/s>3.2$); the $1/5$ rule has $j=5c-1\ge14$. All $b\ge4$, $p$ even $\ge4$ with ordered factorization $(2,p/2)$, $p/2\ge2$. **The multiplier formula is integer-valued and $\ge2$ for every $c\ge1$.** ✓
3. **Initial step.** $p_0=2[1/(2z)]_<$ with $z=2f-1\in(0,1/4)$, factorization $(2,p_0/2)$, $j_0=[2/h]_<\ge5$. $h=1/3$ forces $p_0=4$, $z=1/6$, $f=7/12$. Otherwise $j_0\ge6$ and $0<u_1\le 2/7<5/16$ (if $h\in(2/7,1/3)$, $u_1=2-6h<2/7$; if $h\le2/7$, $u_1\le h$). The denominator of $u_1=2-j_0-j_0p_0+2p_0j_0f$ divides $q/\gcd(q,2p_0j_0)$, and $4\mid 2p_0$. ✓ (Checked on 342,023 fractions with $q\le3000$: $\operatorname{den}(u_1)\mid q/\gcd(q,4)$ always, and $q\le8D^3$ with $D=\max(\operatorname{den}u_1,4)$ always, maximum ratio $0.656$.)
4. **Carry 1, carry 2, carry $\ge3$ rows.** I re-derived each interval of the table. $(0,1/6)$: $z\le x<1/6$. $(1/6,59/320)$ with $b=6$: $z<17/160<1/6$. $(59/320,25/128)$ with $b=5$: $z\in(-5/64,-3/128)$. $(25/128,1/5)$ with $b=6$: $z\in(11/64,1/5)$, $h\in(1/5,5/16)$. $(1/5,59/256)$ with $b=5$: $z<39/256<1/6$. $(59/256,1/4)$ with $b=4$: $z\in(-5/64,0)$. The fixed rule at $x=1/5$: $z=1/5$, $p=4$, $h=1/5$, $v=c-(5c-1)/5=1/5$. ✓
5. **Failure set.** Failures of the canonical rule occur only at: $x=1/4$ at carry 1; the cuts $1/6,59/320,25/128,59/256$ at carry $\ge3$; and raw outputs $1/3$ (from $h=1/3$) or $1/4$. All of these have **even reduced denominator** (details in §2.2). A positive output of an odd-denominator input has odd denominator because $v=bpj\,x+c-j(p+1)$ so $\operatorname{den}(v)=B/\gcd(B,bpj)$.
6. **Invariant of the odd tail.** From an odd-level input $x\in(0,5/16)\setminus\{1/4\}$ the output lies in $(0,1/4)$ (odd denominator, so $\ne 1/4,1/3$). From an even-level input in $(0,1/4)$ the output lies in $(0,5/16)$ ($\le 2/7$ at carry 2; $\le\max(h,s)<5/16$ at carry $\ge3$). So the invariant "odd level: $(0,5/16)\setminus\{1/4\}$; even level: $(0,1/4)$" is self-propagating for odd-denominator inputs, and no cut, $G$ point, or exceptional output can be hit. No odd-denominator $x<5/16$ lies in $G$ (the odd-denominator elements of $G$ are $1/3,2/3,1$, all $>5/16$).
7. **Convergence to $f$.** Residuals are bounded in $(0,5/8)$ and $a_{4R+4}\ge 2^{4R+4}$, so the remainder $u_{R+1}/a_{4R+4}\to0$. The identity underlying this is the Phase 48 block identity (`blockTail_recursion`, kernel-verified) plus carry causality (`blockCarry_causal`, kernel-verified). I did not take it on trust; see §2.3.

**Relation to the Lean cover.** `cover_carry_one`, `cover_carry_two`, `cover_large_carry` prove `x = blockMap(u)` with $u$ the *next* residual: `blockImages c E` is the set of current residuals $x=F(u)$, so those theorems are exactly the **forward** choice "given $x$ pick a block, land in $u$" for **irrational** $x$, with the same cut constants $1/6,59/320,25/128,1/5,59/256$. Sol's rational rules are a faithful strict-floor adaptation (the Lean proofs use `⌊·⌋₊` and irrationality to avoid ties). They are not kernel-verified (F3).

### 2.2 Exact classification of every exception (independent computation)

For all reduced $x=A/B$ with $B\le700$ in $(0,5/16)$ and $c\in\{1,2,3,4,7,12\}$ I listed every input whose canonical output leaves the required zone:

- carry 1, output $1/3$: $x\in\{1/6,7/24,7/30,7/36\}$ — exactly $7/(6b)$ with $b=7,4,5,6$ ($h=1/3$, $p=4$);
- carry 1, output $1/4$: $x=9/(8b)$ and $19/(16b)$ forms ($h=1/4$), e.g. $1/8,3/16,9/32,9/40,9/56,9/64$ and $19/64$;
- carry 2, outputs $1/3$ and $1/4$: $7/(6b)$ ($b=5,6,7$) and $9/(8b)$, $19/(16b)$ forms, plus inputs with $h=7/24$ giving $v=2-6\cdot7/24=1/4$ (e.g. $113/480$);
- carry $\ge3$: output $1/4$ from the $h=1/4$ forms and from the negative-$z$ rows ($x=3/16$ via $b=5$, $x=15/64$ via $b=4$, with $t=\lfloor (c-2)/s\rfloor_<$), and the four cuts.

**All of them have even reduced denominator** (the numerator of $x$ is odd and the denominator contains $2$, e.g. $4jp+4j-7$ over $4jpb$). The stress run over 402,320 $(x,c)$ evaluations ($B\le300$, $c\in\{1,\dots,40,64,100,213,426,777,1000,1707\}$) recorded **0** odd-denominator domain failures and **0** odd-denominator output-zone violations. This agrees with Sol's text, and a full table of exceptional families would sharpen the note (F8).

### 2.3 Exact replay of the infinite construction (independent code)

I wrote my own chain/word/carry machinery from the Lean definitions (Appendix A; not imported from Sol's script): $a_1=2$, $a_{k+1}=m_ka_k$, $w_1=1$, $w_{k+1}=w_k\sum_{i<m_k}2^{ia_k}+1$ modulo $2^{700}$, $t_k=v_2(w_k+1)$, $c_r=t_{4r+3}-1$ read off the prefix with placeholder $2$s, then **checked after the fact against the actual multipliers**. For each $f$ I ran the canonical path for $R$ blocks and tested the **exact** identity

$$f-\Bigl(\tfrac12+\sum_{k=1}^{4R+3}\frac{1-t_k}{a_{k+1}}\Bigr)=\frac{u_{R+1}}{a_{4R+4}}$$

in rational arithmetic, plus: all multipliers integer $\ge2$, all residuals in the zone, all denominators odd.

| Run | Fractions | Blocks | Result |
| --- | ---: | ---: | --- |
| all odd $q\le601$, every numerator | 9,196 | 24 | 0 failures; identity exact |
| endpoint-adjacent numerators for every odd $q\le3001$ (4 smallest and 4 largest valid $a$), named cases `3/5, 4/7, 5/9, 6/11, 7/13, 8/13, 8/15, 9/17, 10/17, 11/19, 13/21, 13/23, 17/29, 19/31, 19/33`, highly composite odd $q$ (15015, 255255, $3^7$, $5^7$, $7^5$, $3^4 5^3 7$, 1155·13·17, $3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19$), 1,500 random odd $q<10^6$ | 11,148 | 22 | 0 failures; identity exact |
| 160 random odd $q<2000$ | 160 | 72 | 0 failures; organic carries reached $\{1,\dots,7,10\}$; identity exact |

Observed first blocks for the named cases: $3/5\mapsto(2,2,9)$, $u=1/5$ with blocks $(6,2,2,5c-1)$ (the Phase 48 D2.3 control); $4/7,5/9,6/11,7/13,9/17,11/19,13/21,13/23$ land on the unit residual $1/q$ at level 1 and stay there; $10/17$ goes $u_1=4/17\to2/17\to1/17$ and then fixes $1/17$ (a different route from Phase 48's $(2,2,5)$, residual $9/17$); $17/29$ and $19/31$ similarly funnel into unit residuals. Carry causality (`c_r` equals $t_{4r+3}-1$ recomputed from the *actual* multipliers) held at every block.

**Carry cross-check.** Sol's `carry()` and my independent word-recursion carry agree on 600 random multiplier prefixes ($r\le39$, 0 mismatches). On the chain $(5,2,2,\dots)$ my machinery gives $c_{426}=12$, $t_{1707}=13$, $u_{426}=-9/80$, $u_{425}=711/1280$ and every $u_r\in(0,5/8)$ for $1\le r\le425$, matching Phase 48 and the note's signed control.

### 2.4 What is new relative to Phase 48

Kernel-verified in `LambertDivisibilitySpectrum.lean`: all irrationals in $(1/2,5/8)$ (`irrational_mem_lambertSpectrum`); the adaptive fixed-point machinery and families (`adaptive_fixed_mem`, `d23_family_mem`, `three_fifths_mem`, `ten_seventeenths_mem`, and the two $(2,2,5)$ families, whose *residual* denominators are $2n+1$ resp. even — the frequencies $47/80+1/(80B)$ themselves have even denominators); and five exclusions (`nine_sixteenths_not_mem`, `seven_twelfths_not_mem`, `nineteen_thirty_seconds_not_mem`, `thirteen_twenty_fourths_not_mem`, `twenty_nine_forty_eighths_not_mem`). Phase 48 notes certified odd $q$ only by finite computation ($q\le200$ and the boundary family $\tfrac12+\tfrac1{2q}$). **"Every odd-denominator rational" is genuinely new**, covers the "remaining" cases such as $10/17$ and the odd-denominator part of the forced window $W_7$ (there $w=56f-33$ has odd denominator and the odd tail applies), and is not formalized in Lean.

## 3. Claim 2 — effective finiteness at fixed 2-adic valuation

### 3.1 The descent step is genuinely strict

$\operatorname{den}(u_{r+1})=B/\gcd(B,b\,p\,j)$ and every rule uses **even** $p$ (even-product rows, $p=2t$ in negative rows, $p=4$ in the $p=4$ row and the $1/5$ rule). If $B$ is even, $\gcd(B,bpj)$ is even, so $v_2$ drops by at least one at **every** block; the output is a non-integer in $(0,5/16)$ so there is no degenerate case. Initially $v_2(\operatorname{den}u_1)\le\max(0,v_2(q)-2)$. With $k=\max(0,e-2)$ the denominator at level $k+1$ is odd; if the canonical path survives that long it is in the odd-tail regime, and the tail theorem applies. ✓

### 3.2 The obstruction list is complete

The canonical path through level $k+1$ can fail only through (i) a state in $G$ or the carry-1 input $1/4$ or a carry-$\ge3$ cut (denominators $\le320$), or (ii) a raw block with output $1/3$ or $1/4$ (input denominator $\le D_0=6C\cdot4^4=1536C$ by §3.3). My exception census (§2.2) shows exactly these. The $59/320$, $25/128$, $59/256$ cuts have $v_2=6,7,8$, which is why they cannot occur when $v_2\le4$ (used in the exact small-valuation classification).

### 3.3 Bounded-preimage lemma, checked numerically

The lemma (input denominator $\le6CD^4$ when the output has denominator $\le D$, $D\ge4$, carries $\le C$) is the only place where an algebra slip could hide. I tested every ingredient on 440,922 $(x,c)$ pairs ($B\le400$, carries $\{1..30,64,100,213,426,1000,1707\}$), splitting by row type as the note does:

- even-product rows: $p\le2D-2$, $j<cD$, $b\le2D+1$ (reciprocal rows) or $b\le6$, slope $bpj\le6cD^3$;
- negative-$z$ rows: $b\le5$, $j=2$, $t=p/2\le(c-2)D$, slope $\le20cD$;
- the $1/5$ rule: slope $=24(5c-1)\le120c$;
- and the consolidated $B\le6cD^4$, with $\operatorname{den}(v)=B/\gcd(B,bpj)$ asserted on every pair.

**0 violations**; the maximum observed $B/(6cD^4)$ is $0.096$ (even-product rows), $0.0625$ (negative rows), $4.4\cdot10^{-4}$ (the $1/5$ rule). One presentational caution: a naive uniform test "$p\le2D$" *does* fail in negative rows (e.g. $x=3/13$, $c=7$, $p=32$, $D=13$), exactly as the note says those rows use $t\le(c-2)D$ instead; this must stay separated in any write-up (F4).

### 3.4 What the bound is worth

$C=4k+6$, $D_0=1536C$, $D_{i+1}=6CD_i^4$, $Q(k)=8D_k^3$ evaluates to $Q(0)=6.26\cdot10^{12}$, $Q(1)\approx2.98\cdot10^{56}$, $Q(2)\approx5.3\cdot10^{237}$, $Q(3)\approx6.4\cdot10^{981}$ (doubly exponential in $k$). The bound is valid and explicit, but for $e=3,4$ the true maxima are $24$ and $1680$, and for $e\le2$ the exact answer is the single point $7/12$ (so $Q(0)$ is never used). This is not an error; it should be stated so the word "effective" is not over-read.

### 3.5 Independent confirmation of the structure on even $q$

- **Late-failure test.** For every $q\le700$ (18,627 fractions, all valuations) the canonical path never fails at a level $>k+1$ (0 late failures; exact identity on all survivors, 16 blocks). A late failure would have falsified the odd-tail structure.
- **Edge cases $q=2^e m$.** For $e\le13$ and $m\in\{1,3,5,7,9,15,21,27,35,63,81,105,231\}$ (2,958 fractions: all numerators when $q\le700$, otherwise 6 smallest, 6 largest and 60 random numerators): 892 canonical failures, **0 late failures**; 31 failures are members of Sol's 118-roster; the other **861 failures all admit an explicit inclusion chain** (my own DFS to depth $\le4$, then the canonical tail for 8 more blocks, exact frequency identity verified).
- **Exact small-valuation classification.** For every $q\le2300$ with $v_2(q)\le4$ there are 20 canonical failures. My search finds **no inclusion** (depth $\le5$) for exactly $25/48,13/24,9/16,7/12,199/336,997/1680,29/48$ and an explicit verified inclusion chain for the other 13; all 20 lie in Sol's 54-element candidate set (obtained from `small_valuation()`), as the finite-candidate argument requires.

## 4. Claim 3 — signed continuation tree, Kőnig, and the positivity barrier

### 4.1 Finite branching (the Kőnig worry)

I re-derived every bound. Fix a signed state $x$ (carry $c$, level $r$, $L=4(r+1)+1$) and look for children with $v\in[-L,5/8)$. Since $c-v>0$ and $j\ge2$, $h>0$.

- $x>0$: $h>0$ and $p\ge4$ force $z<1/4$, i.e. $b<5/(4x)$. If $z>0$ then $p<1/z$; if $z<0$ then $c-v=jh\ge2(1+p|z|)$ gives $p\le((c+L)/2-1)/|z|$. And $2\le j\le(c+L)/h$.
- $x<0$: $z=bx-1<-1$, $h=1+p(1+b|x|)\ge5+4b|x|$, so $c-v\ge10+8b|x|$ and $b\le(c+L)/(8|x|)$; then $p$ and $j$ as above.

Two places where infinite branching could occur are both excluded by construction: $x=0$ (then $b$ is free) lies in $G$ and is pruned; $z=bx-1=0$ (then $p$ is free) means $x=1/b$ is a unit state, which is *absorbed* (included if $\operatorname{den}\nmid24$, dead if it divides $24$). Numerical audit: 400 random positive and negative states, every $(b,p)$ with $b\le120$, $p\le200$ that admits a child in $[-L,5/8)$ (72,660 pairs) satisfies the claimed bounds; **0 violations**. The root is finite by $p_0<1/(2f-1)$, $j_0<2/h$, using kernel-verified $U_4>0$ (`blockTail_four_bounds`). So **Kőnig's lemma applies**: the signed tree of an excluded rational is finite.

### 4.2 Why "finite tree" is the right conclusion

An infinite branch gives a bounded-growth ($|u_r|\le4r+1$, lower bound by Neon's Lemma B3.0(1), a Phase 48 `Paper proof`) residual sequence satisfying the block identities with causal carries and multipliers $\ge2$, hence the telescoping remainder $u_{R+1}/a_{4R+4}\to0$ and $f\in\mathcal S$. So $f\in E$ implies every branch is finite. ✓ This is an existence statement (F2).

### 4.3 How the proof avoids the $k=424$ barrier

W1-C's Appendix A proved finiteness of $E^{(k)}$ by *steering the realizing chain of an irrational*, which needs "every chain has $0<U_{4r}$ for $r\le425$" (sharp at $r^*=426$, where $u_{426}=-9/80$). Sol's argument never touches an arbitrary chain. For $q>Q(k)$ it exhibits one explicit path of **positive** residuals in $(0,5/8)\setminus G$, with all multipliers prescribed, through level $k+1$. That path is a branch of **every** variant of the tree: pure signed (positive residuals are in $[-L,5/8)$), hybrid, and positive-state. Negative residuals therefore never enter the steering/transfer argument, and the negative branch at $r=426$ is irrelevant to *survival*. Negative residuals matter only to the *soundness of leaf rules* (the $G$-leaf obstruction), and Phase 48's proof handles them through the Negative-Escape Lemma (late positive blocks). The note's signed control $711/1280\to-9/80\to1/5$ is reproduced by the script, and by my machinery in §2.3.

### 4.4 What the strata mean — and what they do not (F1)

My replication of the **pure signed** tree (leaves: $G$, no admissible child; no positivity input) shows that **none of the 19 new roots is dead in it at its positive-state budget** (2 or 3): the signed tree keeps negative non-$G$ children alive at the terminal level, which the kernel-verified positivity $U_{4r}>0$ ($r\le4$) removes. Consequently pure-signed strata are plausibly empty or nearly empty at small $k$, and a pure-signed certificate for a given excluded rational may sit at a depth far beyond anything computed. The finite exclusions in this note are **positive-state** results made sound by kernel-verified positivity through level 4. The genuinely new content of "all $k$" is therefore finiteness of the **positive-state** sets $E_{\rm pos}^{(k)}$ for every $k$ (W1-C: $k\le424$), together with the existence statement $E=\bigcup_k E^{(k)}_{\rm signed}$. Both are correct; the note should say which is which.

**Observation (mine, not in the note).** Because every node has finitely many computable children and every excluded rational has a finite tree, the signed search is a semi-decision procedure for exclusion: $E$ is computably enumerable. This is a `Paper proof` remark; it was not checked by code.

## 5. Claim 4 — the 102 / 118 strata and the 19 new exclusions

### 5.1 Independent replication of the exclusions

I wrote my own positive-state tree from the semantics (all $b\ge2$ with $b<5/(4x)$, $z\ne0$, all composite $p$ with ordered factorizations, $j\ge2$, $0<v<5/8$, actual carries from the prefix, $G$ leaves, no-child leaves, depth cut at level $k+1$). Alive rules: unit residual $1/B$ with $B\nmid24$, the universal fixed criterion (composite $p\mid B-1$ with $A\mid B+(B-1)/p$), **and** (stronger than Sol) any odd-denominator state in the odd-tail zone. On the 118-roster it reproduces **the profile $12,59,31,16$ by minimal budget exactly**; each root is killed at its stated budget and not earlier, the 102 budget-2 members are exactly the roots killed at budget $\le2$, and all 118 are killed at budget $\le3$. Since my tree treats odd-denominator tail states as alive, no root's tree contains one (as it must, since otherwise $f\in\mathcal S$).

Valuation of the 118 by minimal budget (my computation):

| $v_2(q)$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| budget 0 | 1 | 1 | 3 | 3 | 4 | | | | | | | | | | |
| budget 1 | | | 2 | 3 | 11 | 16 | 13 | 7 | 3 | 2 | 2 | | | | |
| budget 2 | | | | | | 1 | 4 | 8 | 6 | 6 | 2 | 3 | 1 | | |
| budget 3 | | | | | | | | | | 3 | 4 | 4 | 1 | 3 | 1 |

The 19 new exclusions have $v_2\in\{11{:}4,12{:}3,13{:}6,14{:}2,15{:}3,16{:}1\}$; the largest, $3168215/5308416$, has $5308416=2^{16}\cdot81$. (The note's "2 to 13" refers to the 99 prior exclusions only; F9.) Exclusions occur for every $v_2\in\{2,\dots,16\}$.

### 5.2 Completeness of the candidate lists (the "exact count" claim)

The exact counts $102$ and $118$ rest on the backward inversion (necessary-condition argument along the canonical prefix with carries $1,3,1$). I verified the logic and then tested the sets by brute force with my own search (carries $1,3,1$; alive rules: unit residual only, i.e. *weaker* than Sol's, so my dead sets can only be supersets of the true ones). I extracted Sol's internal sets by patching his source **in memory** (his file was not modified):

| Level | Budget | Range brute-forced | Brute-force dead set | Sol's set | Agreement |
| --- | --- | --- | ---: | ---: | --- |
| 1 (carry 1) | 2 and 3 | $B\le600$ | 46 states each | 65 / 77 states in total (max den 3456 / 82944) | identical on $B\le600$ |
| 2 (carry 3), $(0,1/4]$ | 2 | $B\le1200$ | 11 | max den 96 | identical (the only difference is the boundary point $1/4$, which Sol adds separately) — **complete** |
| 2 (carry 3), $(0,1/4]$ | 3 | $B\le1200$ | 18 | max den 3840 | identical on $B\le1200$ |
| 3 (carry 1), $(0,5/16]$ | 3 | $B\le1200$ | 42 | max den 576 | identical (difference is the boundary point $5/16$, outside the canonical range) — **complete** |

So the level-2 (budget 2) and level-3 sets are fully verified, and the level-1 and level-2 (budget 3) sets are verified on all denominators up to 600 and 1200 respectively. States with larger denominators rest on the finite-inversion argument, which I checked by reading (and which the checks above support) but not by exhaustive search. Together with the per-root replication of §5.1, I find no evidence that either count is off.

### 5.3 Soundness of the 19 new exclusions (negative-state escapes)

A budget-$k$ exclusion is a statement about a tree of depth $k+1\le4$. It is sound if (a) every chain has $0<U_{4r}<5/8$ for $r\le4$, (b) states with denominator dividing $24$ are dead, and (c) no-child leaves are real.

- (a) **Kernel-verified**: `blockTail_four_bounds` ($U_4$), `blockTail_eight_lower` ($U_8$), `blockTail_twelve_bounds` ($U_{12}$), `blockTail_four_pos` ($U_{16}>0$, Lean `private theorem` at L806: kernel-checked but not exported), with the upper enclosure $U_{4r}<5/(4m_{4r})\le5/8$ from the public `blockTail_upper` (L743; its corollary `blockTail_lt_five_eighths`, L764, is also `private`). So **no negative-state escape exists in a tree of depth $\le3$ expansions**, and the 19 new roots all terminate by level 4 ($U_{16}$), inside this horizon. The positive pruning cut-off cannot miss a negative branch.
- (b) The divisor-of-24 obstruction is Phase 48 Neon B3.1 (`Paper proof` + finite search, not Lean). I re-derived the $D=24$ case, which the shorter Proposition B2.4 in $w1\text{-}b2$ does not list: $b_{\min}(24)=5$, $V_{24}=\{a/24:\gcd(a,24)=1,\ a/24<26/125\}=\{1/24\}$, forcing $b_0\in(24,624/25)$, which contains no integer. So all eight divisors of $24$ are impossible stabilized denominators, and a state with denominator dividing $24$ has no infinite continuation, even a negative state (stabilization $D_{r+1}\mid D_r$).
- (c) A positive-state no-child leaf is sound for levels $\le4$ by (a).

Sol's text states exactly this ("The positivity enclosure through level 4 makes these budget tests sound"). My only edit request is to cite the Lean names and say which are `private` (F3).

I also checked the rank-two structure of the table in §5 of the note (frequencies $10999/18432$, $22001/36864$, $22003/36864$, $17863/29568$): third multipliers and first residuals, e.g. $10999/18432$: $j=7\mapsto961/2304$ (in $\Gamma$, no child), $j=8\mapsto55/288$; all my independent trees agree.

## 6. Script audit

- **Zero floats, zero `assert`, `-O` safe, byte-identical modes:** confirmed (§1).
- **No circularity in the logic.** `roster_replay` recomputes the minimal budget of each of the 99 roots (`positive_certificate(f,depth-1) is None` and `positive_certificate(f,depth) is not None`); `budget_classification` derives the candidate sets by inversion and then evaluates `positive_certificate` on each candidate; the hard-coded expectation sets `BUDGET_TWO_NEW` and `BUDGET_THREE_NEW` and the count tuples are regression expectations compared against computed values, not inputs. The 95-root prior roster is parsed from `notes/phase48/w2-b-lambert-deep-sonnet.md` by a regular expression after the heading `### 6.4`, which is brittle to reformatting (F6).
- **What the script does not check.** The "constructive replay" checks the block map and carry function on $d\le140$ (unit and odd/even blocks), and 8 blocks for $q\le500$, $v_2(q)\le3$. It never reconstructs $f$ from the word recursion, so the frequency identity of §2.3 is *not* part of the replay; `short_inclusion` returns a prefix and a state but does not continue the chain. I added exactly those checks independently (§2.3, §3.5). Recommend folding the exact-identity check into the script (F5).
- **Soundness of the building blocks I re-derived independently:** `carry()` (600 random prefixes, 0 mismatches against my word recursion), `children()` (equal to my generator on all 118 trees and in the bounded-branching test), `fixed()` (equals the Phase 48 B2.1 criterion), `unit_block()` (the identity $1/B\to1/d$, $p=(B/d)(d-1)$, $j=cd-1$, $b=B+1$ verified algebraically and by the script on $d\le140$, $c\in\{1,2,3,4,17,426\}$).

## 7. Findings

No Critical and no Major finding. Items are ordered by importance.

| ID | Severity | Finding | Suggested fix |
| --- | --- | --- | --- |
| **F1** | Minor | **The signed stratum is not precisely defined.** §2 defines $E^{(k)}_{\rm signed}$ as "the roots killed at budget $k$ using these signed bounds, optionally using the certified positivity horizon where available". That covers three different sets (pure signed; hybrid with positivity up to level 425; the positive-state sets of Phase 48 / W1-C). Sol's proof shows finiteness for all of them (an explicit positive path is a branch of each), but their meaning differs: the pure-signed set is probably empty or tiny at small $k$ (my replication: the 19 new roots are *not* dead in the pure signed tree at their positive budgets), while the positive-state sets are the ones that carry the computed exclusions (sound only for $k\le3$ kernel-verified, $k\le424$ via Phase 48 paper positivity). | State the three sets, state that finiteness holds for each and for every $k$, and say explicitly that the improvement over W1-C is finiteness of the positive-state strata for **all** $k$ (no positivity of arbitrary chains used), while exclusions remain sound only inside the positivity horizon. |
| **F2** | Minor | **"Every excluded rational has a finite certificate in a signed continuation tree" is existential.** It follows from Kőnig plus "infinite branch $\Rightarrow$ attained". No signed certificate is computed for any of the 118 roots and the signed depth needed is unknown; the explicit certificates are positive-state trees of depth $\le4$ made sound by kernel positivity. A reader can take the abstract sentence to mean a computed signed tree. | Label it "existence (`Paper proof`, Kőnig)" and say the replay supplies positive-state certificates only. Optionally record the corollary that $E$ is computably enumerable. |
| **F3** | Minor | **Evidence labels are not per-claim, and two Lean pointers are loose.** (i) Only 5 of the 118 exclusions are `Kernel-verified`; the rest rest on the Phase 48 divisor-of-24 obstruction (`Paper proof` + finite search) and kernel positivity for $r\le4$. (ii) The lower bound $u_r\ge-(4r+1)$ is a Phase 48 `Paper proof` (Neon B3.0, with B3.1 for the $G$-leaf obstruction), while $u_r<5/8$ is the public `blockTail_upper` (kernel). (iii) The link `NormalityChecker/LambertDivisibilitySpectrum.lean#L919` points at the definition `irrationalBlockInterval`; the cover theorem is `irrational_two_block_cover` (L1139), which rests on the `private` lemmas `cover_carry_one` (L1016), `cover_carry_two` (L1037) and `cover_large_carry` (L1081), and covers irrationals only, so the rational rules are not kernel-verified. (iv) `blockTail_four_pos` ($U_{16}>0$, L806) and `blockTail_lt_five_eighths` (L764) are `private`; the exported positivity lemmas are `blockTail_four_bounds`, `blockTail_eight_lower` and `blockTail_twelve_bounds`. | Add a claim/label table (my §0 table is a draft): Claims 1–2 `Lean-supported paper proof`; the 19 exclusions `Paper proof` + `Finite certificate`; the 5 Lean exclusions (`nine_sixteenths_not_mem`, `seven_twelfths_not_mem`, `nineteen_thirty_seconds_not_mem`, `thirteen_twenty_fourths_not_mem`, `twenty_nine_forty_eighths_not_mem`) `Kernel-verified`; fix the anchor; say which positivity lemmas are exported. |
| **F4** | Minor | **The effective bound is correct but compressed and weak.** The proof of $Q(k)=8D_k^3$ is three paragraphs; the lemma needs to be stated (hypotheses $D\ge4$, $c\le C$, positive output) with the row-by-row bounds (even-product rows $p\le2D-2$, $j<cD$; reciprocal $b\le2D+1$; negative rows $t\le(c-2)D$, $bpj\le20cD$; the $1/5$ rule slope $\le120c$) and the induction (bad state or bad raw output, then $\le k$ pullbacks, then the initial step). The numerical values are $Q(0)=6.26\cdot10^{12}$, $Q(1)\approx3\cdot10^{56}$, $Q(2)\approx5\cdot10^{237}$ against true maxima $24$, $1680$ ($e=3,4$) and the exact $e\le2$ answer $\{7/12\}$. | Add the lemma and its verification summary, the table of $Q(k)$, and the sharp statements for $e\le4$ next to the generic bound so "effective" is not over-read. |
| **F5** | Minor | **The replay script does not close the loop on $f$.** The constructive replay checks the block map and carries on a small range ($d\le140$; $q\le500$, 8 blocks) and never verifies $f-S_N=u_{R+1}/a_{4R+4}$; `short_inclusion` stops at a state. | Add the exact frequency-identity check for a representative family (my harness: all odd $q\le601$ at 24 blocks in about 16 s). |
| **F6** | Minor | **Script robustness.** `prior_roster()` parses Markdown by regex (`### 6.4 `, `Budget profile`, `\tfrac` patterns); the hard-coded "new" sets act as regression expectations. | Read the roster from a data file or the registry, or at least fail with a clear message if the pattern count changes; say in the note that the "new" sets are regression expectations compared against recomputed values. |
| **F7** | Minor | **Wording.** (a) The closing sentence of §3 ("an infinite excluded family in $W_7$ must have unbounded $v_2(\operatorname{den}w)$ and cannot be achieved by any fixed-depth mechanism") is true but is a consequence of Claims 2–3 for *any* infinite family, not specific to $W_7$. (b) $G$ is used both for $(1/24)\mathbb Z$ and for "$G$ leaf" / the obstruction. (c) "In particular no assumption on the global positivity of arbitrary chains enters this inclusion proof" is correct and valuable; keep it, and state that the same applies to every finiteness statement. | Reword (a), disambiguate (b), promote (c) to the abstract. |
| **F8** | Minor | **The odd-denominator tail theorem lacks a one-line statement of its invariant and its exceptional set.** The invariant (odd level: $(0,5/16)\setminus\{1/4\}$; even level: $(0,1/4)$; output zone) and the exhaustive list of even-denominator exceptions (§2.2) are what make the proof airtight, but they are scattered through §1. | Add a lemma with this invariant and the exception table (it would also be the natural Lean target `rational_odd_mem_lambertSpectrum`, reusing `blockMap_iff_scaled`, `positive_branch`, `floor_residual`). |
| **F9** | Informational | The valuation range "2 to 13" in §5 describes the 99 prior exclusions only; the 19 new exclusions reach $v_2=16$ (§5.1). No exclusions are missing for any $v_2\in\{2,\dots,16\}$. | State both ranges. |
| **F10** | Informational | Positive observations worth recording: all exceptions of the canonical rule have even denominators, so **every exclusion has even $q$** and in fact $v_2(q)\ge3$ except $7/12$, $v_2(q)\ge5$ except for the seven small-valuation points of §3. | — |

## 8. Limits of this review

- **Not rebuilt.** I did not run `lake build`, did not check the Lean module on Hail, and did not rerun the script on Hail. Lean statements were read in the source.
- **Inputs taken from earlier work.** Positivity $U_{4r}>0$ for $5\le r\le425$ (Neon B1.1, `Paper proof`), the Negative-Escape Lemma and the finite search behind B3.1 for denominators other than $D=24$ (I re-derived only the $D=24$ step), and the lower bound $u_r\ge-(4r+1)$. None of them is used by the *finiteness* arguments of this note in an essential way beyond $G$-leaf soundness; the 19 new exclusions need only $r\le4$.
- **Partial brute-force.** The dead-state brute force of §5.2 covers $B\le600$ (level 1) and $B\le1200$ (levels 2, 3). The extremal denominators (82,944 at level 1, budget 3; 3,840 at level 2, budget 3) rest on the inversion argument. The edge-case and small-valuation sweeps are finite ($q\le700$ for all valuations, $q\le2300$ for $v_2\le4$, 2,958 sampled $2^e m$ fractions).
- **Not independent human peer review.** This review is by a model from a different provider than the author, with its own independent code, and is cross-provider AI work only.

## Appendix A — independent harness (core)

Written from the Lean definitions; it shares no code with `scripts/phase49_c_lambert_global_sol.py`. (The repository contains only this note; the full harness, `aud_search.py` for the generic positive tree and the test drivers, lives in the session scratchpad.)

```python
from fractions import Fraction as F
from math import gcd, isqrt
PREC = 700; MASK = (1 << PREC) - 1
QUARTER, TOP = F(1, 4), F(5, 8)

def sfloor(x):                      # [x]_< = ceil(x) - 1
    x = F(x); return -((-x.numerator) // x.denominator) - 1
def v2(n): return (n & -n).bit_length() - 1

class Chain:                        # a_1=2, a_{k+1}=m_k a_k, w_1=1, w_{k+1}=w_k*sum_{i<m_k}2^{i a_k}+1 (mod 2^PREC)
    def __init__(s): s.m=[None]; s.a=[None,2]; s.w=[None,1]
    def copy(s):
        c=Chain(); c.m=s.m[:]; c.a=s.a[:]; c.w=s.w[:]; return c
    def push(s, mk):
        assert mk >= 2
        k=len(s.m); ak=s.a[k]; wk=s.w[k]; s.m.append(mk)
        if ak >= PREC: G = 1
        else:
            nn = min(mk, (PREC-1)//ak + 1)
            G = ((1 << (nn*ak)) - 1) // ((1 << ak) - 1)
        s.w.append((wk*G + 1) & MASK); s.a.append(ak*mk)
    def t(s, k):
        x=(s.w[k]+1) & MASK; assert x != 0; return v2(x)
    def carry_lookahead(s, r):      # c_r = t_{4r+3}-1 from m_1..m_{4r-1}; placeholders 2 for block r
        assert len(s.m)-1 == 4*r-1
        tmp=s.copy()
        for _ in range(3): tmp.push(2)
        return tmp.t(4*r+3) - 1

def freq_partial(ch, N):            # 1/2 + sum_{k=1}^N (1-t_k)/a_{k+1}
    s=F(1,2)
    for k in range(1, N+1): s += F(1-ch.t(k), ch.a[k+1])
    return s

def even_mesh(z):                   # z in (0,1/4)
    p = 2*sfloor(1/(2*z)); h = 1 - p*z
    assert p >= 4 and 0 < h <= F(2, p+2); return p, h

def canon_block(x, c):              # Sol's Sec. 1 rules, written from the prose
    if c == 1:
        if not (0 < x < F(5,16)) or x == QUARTER: return None, "domain"
        b = 4 if x > QUARTER else int(1//x)+1
        p, h = even_mesh(b*x-1); j = sfloor(1/h)
    elif c == 2:
        if not (0 < x < QUARTER): return None, "domain"
        b = int(1//x)+1; p, h = even_mesh(b*x-1); j = sfloor(2/h)
    else:
        if not (0 < x < QUARTER): return None, "domain"
        if x in (F(1,6), F(59,320), F(25,128), F(59,256)): return None, "cut"
        if x == F(1,5): b, p, j, h = 6, 4, 5*c-1, F(1,5)
        elif x < F(59,320) or F(1,5) < x < F(59,256):
            b = int(1//x)+1 if x < F(1,6) else (6 if x < F(59,320) else 5)
            p, h = even_mesh(b*x-1); j = sfloor(c/h)
        elif F(59,320) < x < F(25,128) or F(59,256) < x:
            b = 5 if x < F(25,128) else 4; z = b*x-1; s = -4*z
            t = sfloor(F(c-2)/s); p = 2*t; j = 2; h = 1 - p*z
        else:                       # (25/128, 1/5)
            b = 6; p = 4; h = 1 - 4*(6*x-1); j = sfloor(c/h)
    return (b, 2, p//2, j, c - j*h), None

def canonical_initial(f):
    s=2*f-1; p0=2*sfloor(1/(2*s)); h=1-p0*s; j0=sfloor(2/h)
    return (2, p0//2, j0), 2 - j0*h

def run_canonical(f, R):            # R blocks, then the exact identity f - S_N == u_{R+1}/a_{4R+4}
    ch=Chain(); (m1,m2,m3),u = canonical_initial(f)
    for mk in (m1,m2,m3): ch.push(mk)
    for r in range(1, R+1):
        c = ch.carry_lookahead(r); res, why = canon_block(u, c)
        if res is None: return dict(status="fail", level=r, state=u, why=why)
        b,a1,a2,j,v = res
        for mk in (b,a1,a2,j): ch.push(mk)
        assert ch.t(4*r+3) - 1 == c  # carry causality
        u = v
    N=4*R+3
    return dict(status="ok", identity=(f - freq_partial(ch,N) == u/ch.a[N+1]))
```

## Appendix B — test log (all exact rational arithmetic; zero floats)

| Test | Parameters | Result |
| --- | --- | --- |
| A. canonical path, odd $q$ | $q\le601$, all numerators, $R=24$ | 9,196 fractions, 0 failures, identity exact |
| A′. boundary / named / large | endpoint numerators $q\le3001$; 15 named; highly composite; 1,500 random $q<10^6$; $R=22$ | 11,148 fractions, 0 failures |
| A″. deep chains | 160 random odd $q<2000$, $R=72$ | 0 failures, carries $\{1..7,10\}$ |
| A‴. row stress, synthetic carries | $B\le300$, $c\in\{1..40,64,100,213,426,777,1000,1707\}$ | 402,320 evaluations; 0 odd-denominator failures; all exceptions even-denominator |
| A⁗. exception census | $B\le700$, $c\in\{1,2,3,4,7,12\}$ | exactly the $7/(6b)$, $9/(8b)$, $19/(16b)$, cut and negative-row families |
| B. late-failure test | all $q\le700$, $R=16$ | 18,627 fractions; 0 failures at level $>k+1$; early failures by $v_2$: $2{:}1,3{:}3,4{:}9,5{:}17,6{:}21,7{:}32,8{:}16,9{:}32$ |
| C. branching bounds | 400 signed states, $b\le120$, $p\le200$ | 72,660 child-bearing $(b,p)$ pairs; 0 violations |
| D. bounded preimage | $B\le400$, carries up to 1707 | 440,922 pairs; 0 violations; max $B/(6cD^4)=0.096$ |
| D′. initial step | all $q\le3000$ | 342,023 fractions; $q\le8D^3$ always (max ratio 0.656); $\operatorname{den}u_1\mid q/\gcd(q,4)$ |
| E. exclusions | my positive tree on Sol's 118 | profile $12,59,31,16$ exactly; all killed; budget-2 list exactly the $\le2$ ones |
| E′. pure signed tree | the 19 new roots at their positive budgets | **not dead** (negative non-$G$ leaves survive); expected, see §4.4 |
| F. dead-state sets | level 1: $B\le600$ (b=2,3); level 2: $B\le1200$; level 3: $B\le1200$ | identical to Sol's sets on the tested range (boundary points aside) |
| G. small valuations | all $q\le2300$, $v_2\le4$ | 20 canonical failures $\subset$ Sol's 54 candidates; 7 with no inclusion; 13 explicit verified inclusion chains |
| I. $q=2^em$ | $e\le13$, 13 odd $m$, 2,958 fractions | 892 failures, 0 late; 31 in roster; 861 non-roster failures all with explicit verified inclusion |
| J. carries | 600 random prefixes; chain $(5,2,2,\dots)$ | 0 mismatches vs `carry()`; $c_{426}=12$, $u_{426}=-9/80$, $u_{425}=711/1280$ |
| K. script hygiene | AST scan; four modes under `-B`/`-B -O` | 0 floats, 0 asserts, 30 divisions all `Fraction`; receipts match |

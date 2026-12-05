# Review R-B-Quadratics-Sonnet: binary zeros of √2 and φ

**Reviewed:** [w1-b-quadratics-astra.md](w1-b-quadratics-astra.md) and [phase50_b_quadratics_astra.py](../../scripts/phase50_b_quadratics_astra.py) (author: Astra / Codex).
**Reviewer:** Sonnet 5.5 (Anthropic), adversarial cross-provider review, 2026-12-05.

> **Evidence status of this review.** This is a cross-provider AI review. It is **not** independent human peer review and it is **not** kernel verification. Nothing here changes a benchmark or registry status.

## Verdict: **Accept with minor fixes**

* **Critical findings: none.**
* **Major findings: none.**
* Nine Minor or Informational findings (F1–F9, §6). All concern presentation, citation hygiene, script coverage or wording. None touches the correctness of the theorem.

I could not break the theorem as stated.

* **Zero-count theorem.** It is correct as a paper proof, using Ridout's theorem as external input. Every step I could test I also re-derived or re-computed independently (§2, §5).
* **Remaining dependencies.** The Dubickas citation and the priority question rest on a source I could not retrieve (§3, F3, F6).
* **Ternary section.** It is correct but modest. Its exact claims are weaker than the surrounding prose might suggest (§2L).

| Claim in the note | My status |
|---|---|
| $\liminf V(N)/N\ge 2$ (ordered pairs) | verified (§2A–H) |
| $\liminf S(N)/\sqrt N\ge\sqrt2$ | verified |
| $\limsup S(N)/\sqrt N\ge\sqrt{8/\pi}$ | verified, via my own re-derivation of the convolution lemma, because Dubickas's text was unreachable |
| interval estimate for products of one bits | verified |
| 3x ⇒ equal adjacent pairs ⇒ $C_{00}+C_{11}$ lower bound | verified bit by bit (§2K) |
| ternary defect algebra and period-$p$ bound | verified (§2L) |
| script: exit 0, byte-identical stdout, hash | confirmed locally and on Hail (§4) |

---

## 1. What the proof actually is (and a premise correction)

The brief assumed the proof runs through the finite complement square $M^2$ and the factor $3\cdot2^nM$, with carries of $M^2$ forced to be at least 2. **The note's theorem does not use the finite identity.** The section "What the finite complement identity gives" is expository. It says explicitly that the high-part identity "alone demands just $S(n)-1$ set bits" and that for $c=1$ "multiplication by $3Q$ itself involves addition", so the proof "gets a linear demand by summing over cuts".

The theorem is proved on the **infinite series** for $y=1-x$. This is the same method as Bailey–Borwein–Crandall–Pomerance (BBCP), Bugeaud and Vandehey. The proof has these ingredients:

* Let $y=\sum_{i\in A}2^{-i}$. It satisfies $y^2-Ly+c=0$ with $L=c+2\in\{4,3\}$ for $\sqrt2$ and $\varphi$.
* Let $r_j$ be the ordered square coefficients and $w_j=r_j-La_j$. The identity says $\sum_j w_j2^{-j}=-c$, an **integer**.
* So the *target bits are all 0*. The tail $T_k=\sum_{j>k}w_j2^{k-j}$ is exactly the integer carry entering column $k$ from the right, and $T_k=2T_{k-1}-w_k$.

**Why this answers the "can a carry of 1 persist?" worry.**

* The brief's picture is a forward carry $c_{k+1}=\lfloor(w_k+c_k)/2\rfloor$ with a nonzero target bit.
* In Astra's formalism the recursion runs the other way, $T_k=2T_{k-1}-w_k$, with target bit $0$ everywhere. Hence $T_k\equiv w_k\pmod 2$ **exactly**. This does not depend on the neighbouring carries.
* The parity of $w_k$ is $r_k+La_k$. Off-diagonal pairs cancel in pairs, so $r_k$ is odd only at $k=2i$ with $i\in A$.
* So an odd carry can occur only at $k\in 2A\cup(A\text{ if }L\text{ odd})$. That is at most $S(N/2)+S(N)\le2S(N)$ columns up to $N$. Everywhere else $T_k$ is even.
* So a carry of 1 can persist only on a set of size $O(S(N))$. In the sparse regime this is $o(N)$, which is exactly what the proof uses.

**Why $\varphi$ (the "$3\cdot2^nM$, two shifted copies" worry) is handled with no hidden gap.**

* The linear term enters only as $-La_j$, with $L=3$. It lies wholly in the negative part of $w_j$, so no carry analysis of $3\cdot 2^n M$ is needed.
* The only property used is the crude bound $\bigl|\sum_{j\ge b}La_j2^{k-j}\bigr|\le 2L\,2^{k-b}\le 8\cdot2^{k-b}$, against a positive contribution $\ge16\cdot2^{k-b}$ (§2D).
* For $L=3$, parity picks up the extra $a_k$ term, so the odd set grows from $S(N/2)$ to $\le 2S(N)$. This is still $o(N)$.

**How Ridout is used** (the brief's "gaps of length $\sqrt N$" worry).

* Ridout is not used to forbid gaps of length $\sqrt N$. Such gaps are allowed, and in the hypothetical sparse regime they are typical.
* It is used on the **early** part of $A$, at the scale $d$ of a gap: the ratio $s_{h+1}/s_h\to1$ gives a member of $A$ in $[(1-\varepsilon)d,\,d-4]$. That member is the witness.
* The error is $\varepsilon d$ per gap of length $d\ge D$. It is not an $o(N)$ statement about runs of identical bits.

---

## 2. Line-by-line audit

### A. Finite complement identity (expository; verified anyway)
I re-derived each item below. The script's `check_prefixes` also checks them, and the check is not circular, because `nk` comes from the direct defect while the recurrences are checked against it.

* $K=t(\sqrt{c^2+4}\,Q-t)=(c+2)QM-cQ^2-M^2$ with $0<K<\sqrt{c^2+4}\,Q$. Correct. Use $2x+c=\sqrt{c^2+4}$ and $H=Q-M$.
* $v_2(K)=2v_2(H)$ for $0<H<Q$. Correct. Write $H=2^eH'$ with $e<n$. Then $v_2(H^2)=2e<n+e\le v_2(cQH)$ and $2e<2n=v_2(Q^2)$.
* The zero count is the weight of $M-1$. Correct, because $M-1=(Q-1)-H$ is the $n$-bit complement of $H$.
* For $c=2$, $\lfloor M^2/(4Q)\rfloor=M-1-Q/2$. Correct. $K/(4Q)\in(0,\sqrt8/4)\subset(0,1)$, and $M-1\in[Q/2,Q)$ because $2-\sqrt2>1/2$. The weight drops by exactly one.
* The note's treatment of $\varphi$ (fractional bits are `1` followed by those of $\{\sqrt5\}$) is correct: $\varphi-1=\tfrac12+\tfrac12\{\sqrt5\}$.

### B. Series set-up
$T_0=-c$ and $T_k=2T_{k-1}-r_k+La_k$ are correct. $T_k\in\mathbb Z$ by induction. Absolute convergence holds because $r_j\le j-1$.

### C. Parity
Verified. See §1. Numerically, I verified $T_k\equiv r_k+La_k\pmod 2$ and $r_k\equiv[k\text{ even},a_{k/2}=1]$ for all $k\le3000$, for both numbers.

### D. Gap witness lemma
*Statement:* $a\in A$, $b>a$, $A\cap(a,b)=\emptyset$, $i\in A$, $i\le b-a-4$. Then $T_k>0$ for $a\le k<a+i$.

*Proof check.*

* For $j>k\ge a$, $a_j\ne0$ forces $j\ge b$. So the negative part is $\le L\sum_{j\ge b}2^{k-j}=2L\,2^{k-b}\le8\cdot2^{k-b}$.
* The pair $(a,i)$ gives $r_{a+i}\ge1$ (including $i=a$), with $a+i>k$ and weight $2^{k-a-i}\ge16\cdot2^{k-b}$. All other $r_j$ are $\ge0$.
* So $T_k\ge(16-8)2^{k-b}>0$. Correct for both $L=3$ and $L=4$.
* The artificial endpoint $b=N+1$ is also valid, since the lemma needs only $A\cap(a,b)=\emptyset$.

I tested this beyond the script (§5): all witness triples exhaustively on the actual data, and on 3734 random finite sets with exact rationals, for $L\in\{3,4\}$.

### E. Ridout step
Truncation after bit $s_h$ gives $p/2^{s_h}$ with $p$ odd (already reduced) and error $<2^{1-s_{h+1}}$. If $s_{h+1}\ge(1+\delta)s_h$ infinitely often, this violates Ridout with $S$-unit denominators. So $s_{h+1}/s_h\to1$. Then with $s_m=\max(A\cap[1,d-4])$ we have $s_m\ge(d-3)/(1+\eta)$, and $m\to\infty$ as $d\to\infty$. Correct. This applies to $y=2-\alpha$, an irrational algebraic number.

### F. Coverage count
The gaps are $[s_m,s_{m+1})$ and $[s_{S(N)},N+1)$, at most $S(N)$ in all. A gap with $d\ge D$ leaves $\le d-i^*\le\varepsilon d$ uncovered indices. A gap with $d<D$ leaves $<D$. Add $[0,s_1)$. The total is $\le\varepsilon(N+1)+DS(N)+s_1$. Correct, and $D$ depends only on $\varepsilon$, not on $N$.

### G. Sum bound
$\max(T_k,0)\le\sum_{j>k}r_j2^{k-j}$, so $\sum_{0\le k<N-h}\max(T_k,0)\le V(N)+2^{-h}\sum_{j>N}(j-1)2^{N-j}\le V(N)+2^{-h}(N+2)\le V(N)+1$. Correct. Also $h=\lceil\log_2(N+2)\rceil=(N+1).\texttt{bit\_length}()$, which matches the script.

### H. Removing the sparsity assumption
If $V(N)/N\le B$ along a sequence, then $S(N)\le V(N)/S(F)+F\le BN/S(F)+F$, so $S(N)=o(N)$ there. On any sequence with $S/\sqrt N$ bounded (hence sparse) one gets $V(N)\ge2N-o(N)$. Hence the global $\liminf V/N\ge2$. Correct.

### I. $V\le S^2$ and the $\sqrt{8/\pi}$ limsup
$V(N)\le S(N)^2$ is correct. For the limsup I could not read Dubickas, so I **re-derived the lemma**.

*Lemma.* If $S(t)\le\lambda\sqrt t$ for all large $t$, then $V(N)\le\tfrac\pi4\lambda^2N+O(\sqrt N)$ (ordered pairs, diagonal included).

*Proof.*

* Write $V(N)=\sum_{m}S(N-s_m)$.
* For all but $O(1)$ values of $m$, $S(s_m)=m\le\lambda\sqrt{s_m}$ gives $s_m\ge m^2/\lambda^2$. Hence $S(N-s_m)\le\lambda\sqrt{N-m^2/\lambda^2}$.
* The sum is at most the integral $\int_0^{\lambda\sqrt N}\lambda\sqrt{N-u^2/\lambda^2}\,du=\tfrac\pi4\lambda^2N$, plus $O(\sqrt N)$ from monotonicity.

*Consequence.* $\liminf V/N\ge2$ forces $\tfrac\pi4\Lambda^2\ge2$, that is $\Lambda\ge\sqrt{8/\pi}$.

*Checks.*

* This is consistent with Vandehey's Remark 7.1, which says that splitting into $m$ intervals and letting $m\to\infty$ should reach $\sqrt{8/\pi}$ through an integral. (The text extraction of his integrand was garbled, so I do not quote it.)
* Numerically, the extremal sets $s_m=\lceil m^2/\lambda^2\rceil$ give $V/N=0.7823,\,1.7625,\,3.1227$ against $\tfrac\pi4\lambda^2=0.7854,\,1.7671,\,3.1313$ for $\lambda=1,1.5,2$.
* The ordered-pair convention in the note is essential. A convention with unordered or strict pairs would change the constant by about a factor of 2. The note states it correctly.

### J. Interval estimate for products of one bits
Verified: $T_0=1$, $T_k>0$, $T_k\equiv r_k+ca_k\pmod2$, $h=\lceil\log_2(v+2+c)\rceil$. The tail sum is $\sum_{j>v}(r_j+ca_j)2^{v-j}\le(v+1+c)2^{-h}\le1$. The displayed inequality follows. The script checks it for every $1\le u<v-h$, $v\le1024$.

### K. The 3x equal-adjacent-pair argument (bit by bit)
* $3x-a_1=\sum_{i\ge1}(a_i+a_{i+1})2^{-i}$ is correct.
* The tail at each cut lies in $[0,2)$, strictly below 2 because the string is not eventually all 2. So the incoming carry is $0$ or $1$.
* The output digit is $e_i=(d_i+c_i)\bmod2$ and the outgoing carry is $\lfloor(d_i+c_i)/2\rfloor$. For $d_i=1$ the carry is transmitted unchanged and $e_i=1-c_i$. The note says "transmits the incoming carry unchanged" about the carry, not the output bit. This is correct.
* If $a_i\ne a_{i+1}\ne a_{i+2}$ then $d_i=d_{i+1}=1$, so $e_i=1-c_{i+1}=e_{i+1}$.
* Contrapositively, a change at $(i,i+1)$ with $i\le N-2$ implies an equal pair among the first $N$ bits of $x$, and each equal pair is touched by at most two changes. So $\mathrm{changes}_{3x}(N-1)\le2(C_{00}+C_{11})(N)$. Correct.

I stress-tested this on 2000 random 140-bit strings, half biased towards alternation, with exact big-integer multiplication. No failure. The script runs the same implication on the actual bits of $\sqrt2$ and $\varphi$.

### L. Ternary section
* $K'=9K-3(2H+cQ)j-j^2$ and $U'=2(3H+j)+3cQ+1-K'$ are correct. $j=0\Rightarrow K'=9K$ and $j=2\Rightarrow U'=9U$. "Digit 1 iff both defects are units mod 3" is correct for $n\ge1$. I re-verified this over 400 ternary depths for both constants, with the digits computed by independent binary search.
* The period-$p$ bound $3^t<(c+2)3^n(3^p-1)^2$ is correct.
  * The rational $z=H_n/3^n+3^{-n}W/(3^p-1)$ has denominator dividing $D=3^n(3^p-1)$.
  * $|z-x|<3^{-n-t}$, strictly, including constant words.
  * $D^2(z^2+cz-1)$ is a nonzero integer, and $|z^2+cz-1|=|z-x|(z+x+c)\le(c+2)|z-x|$.
  * I checked all periods $p\le24$ at all starts to depth 2500, for both $c$. No violation. The longest observed period-$p$ runs are short (for example 7–13 digits for $p\le4$).
* Ridout gives $t=o(n)$ for fixed $p$. The argument is correct. The reduced denominators are $S$-units, and finitely many reduced fractions cannot approximate $x$ to errors tending to zero.
* The "every modulus" cycle claim is a pigeonhole fact on a deterministic finite-state update. It is correct and, as the note says, it only shows that congruences alone cannot exclude $\{0,2\}$-words. It proves no further obstruction. The note does not claim more.

---

## 3. Literature and priority audit

Sources I could read in this environment: Vandehey (arXiv v1), Rivoal (2008), Bugeaud's book (2012), BBCP (2004), Kaneko (2010, 2012), arXiv abstracts of Stephan and Gilson.
**Not retrievable by me:** Dubickas (2019). The publisher host refused the connection and no mirror was found by search. Statements below about Dubickas are therefore **unverified by me**. The one dependency on it (equation (4)) I re-derived (§2I).

| Source | What it proves | Does it already give the note's zero result? |
|---|---|---|
| Vandehey 2017 (v1) | ones of $\sqrt2$: $\liminf\ge\sqrt2$ (Thm 1.1), limsup $\ge2/\sqrt{2\sqrt2-1}$ (Thm 1.2), Remark 7.1 says $\sqrt{8/\pi}$ is reachable by the integral argument | **No.** Ones only. $T(R)$ is positive for free, since the square is exactly $2$ (all-nonnegative case). |
| Rivoal 2008, Cor. 2(i) | class S ($a_0<0$, $a_j\ge0$), constant $B(a_d)^{-1/d}$, which is 1 for monic | **No.** The complements have $a_0>0$: $y^2-4y+2$ and $y^2-3y+1$. Rivoal also notes (p. 97) that Ridout improves the BBCP constant to $a_d^{-1/d}$. |
| BBCP 2004, Thm 7.1 | $(1-\varepsilon)(2A_D)^{-1/D}N^{1/D}$ (Kaneko's example confirms the form); normalises $y$ into $(1,2)$ by a dyadic shift | Gives $1/\sqrt2$. Astra's remark that $2y$ and $4y$ are algebraic integers is exactly the BBCP normalisation. Correct. |
| Bugeaud 2012, Thm 8.5 and the Ridout remark (p. 177) | $\mathrm{NZ}(n)\ge(1-\varepsilon)(n/A_d)^{1/d}$ with $A_d$ the leading coefficient of the minimal polynomial of $1+\{\alpha\}$ (monic here: $x^2-6x+7$ and $x^2-5x+5$); effective version gives $\sqrt{n/6}$ | **Constant 1** for zeros of $\sqrt2$ and $\varphi$, via the complements. This is the "published bound 1" the note improves. No parity doubling. |
| Kaneko 2010 Thm 1.1, 2012 Thms 2.1, 2.2 | power bounds for changes and for $00+11$, when an odd prime (resp. $u>1$) divides the leading and middle coefficients | **No.** Monic polynomials fail the hypotheses. The "worked example for $1/\sqrt5$" is Kaneko 2012 Thm 2.1, a different expansion from $\sqrt5$. Accurate. |
| Dubickas 2019 | ones of $\sqrt d$ (as cited by the note) | **Unverified.** |
| Stephan (2611.16536), Gilson (2601.11799v3) | the abstracts match the note's one-line descriptions ($\eta<1/2$ with Lean claim; withdrawn exit and separation conclusions) | n/a |

**Important observation for the priority wording (F6).** The mechanism used here for positivity of the carry is already in BBCP Theorem 7.1 and Bugeaud Theorem 8.5. There:

* the gaps are those of the $(d-1)$-fold coefficient $r_{d-1}$;
* a witness $j_i$ with $a_{j_i}\ge1$ is found inside each gap, from Liouville or Ridout;
* then $r_d(R_i+j_i)\ge r_{d-1}(R_i)\,r_1(j_i)\ge1$.

Astra's version is that mechanism specialised to $d=2$. What is new in the note, to my knowledge, is the combination "**parity doubling in the sign-indefinite (complement) setting**". It extends the Vandehey/Dubickas method from ones of $\sqrt d$ to zeros of $\sqrt2$ and $\varphi$. That is a plausible and modest advance, but it also means that someone with the same idea could well have written it down. The note's own "priority outside the sources checked is undetermined" is the right stance.

---

## 4. Script audit

| Check | Result |
|---|---|
| `python -B` and `python -B -O`, Windows, Python 3.13.13 | exit 0 in both; stderr empty |
| stdout | 174 bytes, identical in both modes |
| stdout SHA-256 | `fbb5befab90d9d989c1ac2e7409c380544a04cbe80a7f9f7b258b2b25e42d2d3` (matches the note) |
| script SHA-256 | `141e0dfd3f4f1c83e43b1e09ea669df991bb176abfd460b49bf0940146c960c3` (matches the note) |
| Hail, Python 3.14.4, script on stdin, `-B` and `-B -O` | exit 0; stdout SHA-256 identical to the above in both modes |
| AST | 0 `Assert`, 0 float constants, 0 `Div`, imports are only `bisect`, `itertools`, `math.isqrt`, `sys` |

Note on the stdout capture: my first PowerShell redirect mangled the newlines. The hash above is from raw bytes (Python `subprocess`), as is the Hail run.

**Circularity.**

* `check_prefixes` is not circular. It computes the actual prefix by `isqrt`, then checks the defect recurrences, the complement identity and the weight identities against directly computed defects.
* `check_columns` computes $T_k$ by the **recursion**. It never checks that this equals the true series tail $\sum_{j>k}(r_j-La_j)2^{k-j}$. The identity is a theorem, so this is not a flaw in the mathematics. But the finite certificate does not exercise that link (F5). I closed it independently (§5).
* `check_cycles` verifies a polynomial identity modulo $m$ for the update it just performed. It is tautological by construction. It does confirm that the state space is finite, but not more.

**Coverage of the certificate.** "Gap witnesses certify positivity at 40 (resp. 49) cuts" is correct but small relative to $N=1024$. The gap lemma is proved for arbitrary sets, so this is not an issue for the theorem. A randomised test on arbitrary finite sets would test the lemma far more strongly than the 40 and 49 actual cuts. See F5.

---

## 5. Independent checks I ran

Script: `indep_check.py` (my own code, scratchpad; it does not import or reuse Astra's script). Bits come from binary search on $h^2+cqh<q^2$, a different method from the `isqrt` formula.

1. **Series versus recursion.** For both constants, with exact rationals: $T_k$ by recursion equals $\sum_{j=k+1}^{700}(r_j-La_j)2^{k-j}$ to within the truncation bound, for all $k\le200$.
2. **Actual data, 3000 bits, both constants.**
   * Parity: all $k$.
   * **Gap lemma, every witness $i\le d-4$, not only the maximal one:** 59 triples ($\varphi$) and 125 triples ($\sqrt2$), including the artificial endpoint $b=n+1$. No failure.
   * Sum bound $\sum_{k<N-h}\max(T_k,0)\le V(N)+1$ for every $N\le3000$. Minimum slack 1 ($\varphi$) and 2 ($\sqrt2$).
3. **Abstract gap lemma on 3734 random finite sets** (densities 0.02–0.6, $L\in\{3,4\}$, exact rationals, no algebraic structure). No failure. This confirms the lemma is purely combinatorial.
4. **Abstract sum bound on 3120 random finite instances.** No failure; minimum slack 0.98.
5. **Convolution lemma** (§2I): the extremal sets are tight to within 0.5%.
6. **3x carry claim** (§2K): 2000 random strings, no failure.
7. **Ternary** (§2L): defect recurrences, mod-3 digit test, and the period-$p$ bound for $p\le24$ at depth 2500, both constants. No failure.

---

## 6. Findings

### Critical
None.

### Major
None.

### Minor / Informational

| ID | Severity | Finding | Suggested fix |
|---|---|---|---|
| F1 | Minor (rigor) | Ridout is cited but never stated in the exact form used. The uniformity of $D$ (it depends on $\varepsilon$ only) and the step "$m\to\infty$ as $d\to\infty$" are left implicit. | State the corollary: for irrational algebraic $y$ and $\delta>0$, only finitely many odd $p$ and $m$ with $\lvert y-p/2^m\rvert<2^{-(1+\delta)m}$. Then derive $s_{h+1}/s_h\to1$ and $\max(A\cap[1,d-4])/d\to1$ in two lines. |
| F2 | Minor (presentation) | The proof is correct but compressed. The $o(N)$ bookkeeping is one sentence. | Split into Lemma 1 (gap positivity), Lemma 2 (coverage: $\le\varepsilon(N+1)+D\,S(N)+s_1$ uncovered), Lemma 3 (sum bound), Lemma 4 (sparsity removal). Give the explicit final display $V(N)\ge2\bigl(N-h-\varepsilon(N+1)-(D+2)S(N)-s_1\bigr)-1$ along sparse sequences (the extra $2S(N)$ counts the possibly odd $T_k$). |
| F3 | Minor (dependency) | The limsup step cites Dubickas Theorem 1, eq. (4). I could not retrieve that text. The inequality is true and elementary for ordered pairs including the diagonal. I re-derived it (§2I). | Include the six-line proof in the note, or a footnote, and keep the ordered-pairs convention explicit. This removes the dependency on a hard-to-reach citation. |
| F4 | Minor (labels) | The header label "Paper proof using external input" merges two labels that the project requires to be kept separate. | Use `Paper proof` and list `External input` separately: Ridout 1957, Bugeaud–Evertse 2008 (for the $00{+}11$ remark), Dubickas eq. (4) (if the lemma stays cited). Keep the existing statement that no human peer review or kernel verification was done. |
| F5 | Minor (script scope) | The certificate does not check that the recursion-defined $T_k$ equals the series tail. The gap lemma is exercised at only 40 and 49 actual cuts. `check_cycles` is tautological. | Add (i) a series-versus-recursion check with an extra 512 bits, (ii) a randomised gap-lemma test on arbitrary finite sets, (iii) a one-line comment that `check_cycles` only confirms finiteness of the state space. Both (i) and (ii) are in my `indep_check.py`. |
| F6 | Minor (priority wording) | "Improves the general published estimate" is accurate for the sources I read (Bugeaud p. 177: constant 1). But BBCP and Bugeaud already contain the gap-witness positivity mechanism; the novelty is parity doubling in the complement setting. Dubickas's text was not checked by me. | Write "to our knowledge" and describe the novelty as parity doubling in the sign-indefinite case. Before any priority claim, check the citation chains ("cited by") of Vandehey 2017 and Dubickas 2019, and read Dubickas Theorem 3 and its remarks for treatment of complements or general quadratics. |
| F7 | Informational (structure) | The section "What the finite complement identity gives" precedes the proof but is not used in it. A reader (as I did, from the brief) can assume the proof runs through $M^2$ or $3\cdot2^nM$. | Retitle as "Remark (not used in the proof)" and move it after the theorem, or add one sentence at its start. |
| F8 | Informational (extension) | The gap lemma needs only $16>2L$, so $L\le7$. The parity and integrality inputs hold for any monic quadratic with a root in $(0,1)$. The note does not claim an extension. I have not reviewed one. | Optional remark, labelled as unreviewed. |
| F9 | Informational (unverified citations) | I could not verify the *Integers* 18 (2018) A30 publication details for Vandehey, nor Dubickas's pagination, Theorem 3 text or the "exceeds $\sqrt{2N}-2$" statement. Stephan's "machine-verified in Lean 4" is an external claim I did not check beyond its abstract. | Re-check these against the published versions when accessible. |

---

## 7. Limitations of this review

* **Dubickas (2019) was not read.** The consequence is F3, F6 and F9. The theorem's logic does not rest on it, since the only dependency is re-derived.
* I checked statements in Bugeaud, Rivoal, Kaneko, Vandehey and BBCP against their text, but only to the depth needed for the comparison table. I did not re-verify their own proofs.
* All numerical checks are finite measurements. They test identities and lemma statements, never the asymptotic theorem. The asymptotic content rests on Ridout's theorem and the proof above.
* This is an AI review by a single model, with no independent human peer review.

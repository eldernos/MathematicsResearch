# Reviewer packet (version 2.0) — NOT SENT

**Status:** Draft candidate package for independent human specialist review (**Gate G3: Open, unscheduled**). Nothing has been sent or submitted. **Cross-provider AI review is not independent human peer review.**

## 1. Files included

* [`paper.pdf`](../paper.pdf) — **49 pages**, US Letter, 803,632 bytes, deterministically double-built on Hail 12 December 2026 (`SOURCE_DATE_EPOCH=1795547923`, `SHA-256: 45d474c5f7f0d985970f4197b4732a9ceccb07394786291ee89de9457971ab91`), 0 undefined references/citations, 0 BibTeX warnings, 0 overfull boxes.
* [`paper.tex`](../paper.tex) & [`references.bib`](../references.bib) — LaTeX source (37 bibliography entries, 31 pinned Lean link occurrences / 29 distinct targets).
* [`CHANGES.md`](../CHANGES.md) — exact correspondence from posted v1.0, Paper XII split boundary, and the 12 December 2026 audit repairs.
* [`VERIFICATION.md`](../VERIFICATION.md) — statement-by-statement map across the seven official evidence labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`).
* [`LEDGER.md`](../LEDGER.md) — literature comparison and exact remaining primary-text gaps.

## 2. Exact section and page anchors (`paper.pdf`, 49 pages)

| Component | Section / Statement | `paper.pdf` pages | `paper.tex` lines | Highest-value check |
| --- | --- | --- | --- | --- |
| Main statements | Theorems A–F (§1) | pp. 1–4 | [L65–L213](../paper.tex#L65-L213) | Theorem D linear-maximizer condition (p. 3) & Theorem F scope (p. 4) |
| Uniform short orbits | §2.1, Lemma 2.7 & Corollary 2.8 | pp. 8–9 | [L432–L519](../paper.tex#L432-L519) | Base-uniform induction in $A(G)$, sharpness $\sin(\pi/10)/(\pi/10)>0.983$, literature check |
| Model quadratic case | §§7.1–7.4, Theorems 7.1–7.8, Remark 7.9 | pp. 17–22 | [L1029–L1380](../paper.tex#L1029-L1380) | Unchanged from v1.0; Theorem 7.1 explicitly preserves $d\ge3$ |
| **$r$-fold mass & freezing** | **§7.5**, Lemmas 7.10–7.11 | **p. 23** | [L1382–L1433](../paper.tex#L1382-L1433) | Freezing threshold $J_0(L)=\lceil L/s+L/d\rceil$ |
| **Anchors, derivatives & isolation** | **§7.6**, Lemmas 7.12–7.16, Prop. 7.17 | **pp. 23–27** *(Prop. 7.17 wholly on p. 27)* | [L1435–L1660](../paper.tex#L1435-L1660) | Lemma 7.6 ($q=3$) & Titchmarsh 5.13 ($q\ge4$) row exponents $E_1,E_2$, dyadic piece cuts, regular/irregular split |
| **Small-ball estimate** | **§7.7**, Theorem 7.18 | **pp. 27–28** *(Thm 7.18 on p. 27; closing comment on p. 28)* | [L1662–L1701](../paper.tex#L1662-L1701) | Component count recursion $N_j$, Bernoulli step $y_{j+1}\ge y_j+ac_1$ |
| **Normality for $r<d$** | **§7.8**, Theorems 7.19–7.20 | **pp. 28–30** | [L1703–L1834](../paper.tex#L1703-L1834) | Freezing threshold $J_1(L)$ `eq:freezeJ`, $r_*=1\iff T=\{X_{a_*}\}$, bounded-part peeling, minimal-slot lattice count |
| **Rates & weighted isolation** | **§7.9**, Thm 7.21, Cor. 7.22, **Lemma 7.23**, **Theorem 7.24** | **pp. 30–34** *(Lemma 7.23 ends p. 33; Thm 7.24 on p. 33; proof & Thm D finish p. 34)* | [L1836–L2057](../paper.tex#L1836-L2057) | Parameter order in Lemma 7.23, row import, regular/irregular split, trimmed runs & Erdős–Turán |
| Boundary $d=r$ & irrationality | §9, Prop. 9.1 – Remark 9.19 | **pp. 36–44** *(DEKKM p. 40, Thm 9.13 p. 41, packets pp. 42–43, Prop. 9.18 p. 44)* | [L2201–L2663](../paper.tex#L2201-L2663) | DEKKM Thm 1 black-box use, innovation law, packet barrier, conditional cubic |
| Open questions & Lean scope | §§10–12 | **pp. 44–46** | [L2665–L2757](../paper.tex#L2665-L2757) | 31 pinned Lean link occurrences (29 distinct targets) & AI disclosure |

*(All page and line numbers verified against the deterministic 49-page build `45d474c5f7f0d985970f4197b4732a9ceccb07394786291ee89de9457971ab91`.)*

## 3. Proof synopsis, dependency roadmap, and literal small-ball excerpt for §§7.5–7.9 (Gate G3 target)

The following items are a **synopsis and dependency roadmap** of the primary human-review target on **pp. 23–34** ([`paper.tex` L1382–L2057](../paper.tex#L1382-L2057)), which upgrades Theorem D from quadratic qualitative normality to full-range multivariate rates for $r < d$, followed by the literal `paper.tex` excerpt for the weighted small-ball argument of Theorem 7.24:

1. **Freezing & reduction (§7.5, p. 23, [L1382–L1433](../paper.tex#L1382-L1433)).**
   - Define the $p$-adic mass $M_r(u)=\sum_{z\in\Gamma^r,\,S(z)\le u} p^{s\lambda(z)}\in\Z_p$ for all $u\in\R$ (avoiding boundary effects near $1$ and $p^d$).
   - **Lemma 7.10** ([L1397–L1415](../paper.tex#L1397-L1415)): For $J(n)\ge J_0(L)=\lceil L/s+L/d\rceil$, $p^{rsJ}b^{-n}R_n(P_0(C))\equiv A\,M_r(u)\pmod{p^L}$, since lower degrees carry $p^{sJ}\equiv0\pmod{p^L}$ and surviving degree-$r$ coordinates satisfy $\lambda_c < L/s$, hence $v_p(b^{ti_c^d}-1)=v_0+d(J-\lambda_c)>L$.
   - **Lemma 7.11** ([L1417–L1433](../paper.tex#L1417-L1433)): Reduces normality of $P(C)$ for $d\ge r+1$ to $|\{u\in[1,p^d):M_r(u)=0\}|=0$ via Proposition 4.4 (which uses the kernel-verified fixed-support orbit bound Lemma 4.3).

2. **Dominant anchors, derivative tests, and averaged isolation (§7.6, pp. 23–27, [L1435–L1660](../paper.tex#L1435-L1660)).**
   - **Dominant vectors & centres** ([L1441–L1452](../paper.tex#L1441-L1452)): $h_1\ge h_{\min}$, $h_2\ge\max(2h_1+1,\lambda H)$, $h_j\ge2(h_1+\cdots+h_{j-1})+1$, $k=\sum h_j\le\kappa H$, $v=H-k$, anchor $y_j=a_j/p^{h_j}\le\theta=(2r)^{-1/d}$, centre $(y,z)$ with $\xi=B_y+z^d\in[1,p^d)$.
   - **Lemma 7.12** (p. 24, [L1459–L1472](../paper.tex#L1459-L1472)): At an isolated centre (no non-permutation relevant tuple with $\ell\le H+\lfloor e_r/s\rfloor$ within $\delta_H=\epsilon/(H^{r-1}p^H)$), $M_r\bmod p^{\pi_H}$ ($\pi_H=sH+e_r+1$) jumps by $r!p^{sH}\not\equiv0$ across $\xi$ (finite core in Lean `PowerSumPeeling.truncMass_jump_of_isolated` L483).
   - **Lemmas 7.13–7.15** (pp. 24–25, [L1474–L1527](../paper.tex#L1474-L1527); Lemma 7.15 ends on p. 25): $q$-th derivative test for $q\ge3$ (Lemma 7.6 for $q=3$, Titchmarsh Theorem 5.13, p. 107 for $q\ge4$, **External input**); exact derivative formula $f_B^{(q)}(x)=(d-1)Bx^{d-q}(x^d+B)^{1/d-q}\Phi_q(x^d,B)$ (degree/leading coefficient of $\Phi_q$ in Lean L222–242); and exponent margins $\max(e_1(q),e_2(q))\le 1-\sigma_r$ for $\beta/r\le\alpha\le\beta\le1$ with $\sigma_2=1/12$, $\sigma_r=1/(r(2^{r+1}-2))$ ($r\ge3$).
   - **Lemma 7.16** (pp. 25–26, [L1529–L1632](../paper.tex#L1529-L1632)): On any union $X\subset[1,p^d)$ of $N$ disjoint intervals, centres number $\ge A^{-1}|X|H^{r-1}p^H - ANH^Ap^{\kappa H}$ and non-isolated centres number $\le A\epsilon(\tau^{1-d}|X|+\tau)H^{r-1}p^H + ANH^Ap^{(1-\mu)H}$. Splits competitors into:
     - $B=0$ (peeling via Lean `dominant_loss_unique_top_coord` L372 + divisor bound `card_pow_diff_eq_le_divisors` L79, saving $p^{-\lambda H/3}$);
     - $0<|B|<p^{-cH}$ (coarse denominator forces $g>cH/d$, saving $p^{-(c/d-\kappa)H}$);
     - $|B|\ge p^{-cH}$ (remove $x\le\eta=p^{-2\kappa H}$ and $|\Phi_q|\le\eta^{d(q-2)}$, cut into $N+O(qH)$ dyadic/monotone pieces, apply Erdős–Turán + Lemma 7.13 with $\alpha=\min(1,v'/H)$, $\beta=\min(1,H'/H)$, yielding $E_1,E_2\le(1-\sigma_r/2)H+O(1)$);
     - main term split into regular competitors (some coordinate $\ge\tilde\tau$ of loss $\ge H/(2r)$ gives $\partial S/\partial x_m\ge d\tilde\tau^{d-1}$) and irregular competitors (bounded globally by $O(\tilde\tau H^{r-1}p^H)$).
   - **Proposition 7.17** (p. 27, [L1637–L1655](../paper.tex#L1637-L1655)): Explicit counterexample at $p=3,d=4,r=3,H\ge6$ showing uniform isolation fails on an interval of length $\asymp H^{-8/3}$ (also certified in `scripts/phase21_nonlinear.py`).

3. **Small-ball recursion (§7.7, pp. 27–28, [L1662–L1701](../paper.tex#L1662-L1701)).**
   - **Theorem 7.18** (p. 27, [L1664–L1698](../paper.tex#L1664-L1698)): Iterates Lemma 7.16 on geometric levels $H_0=H_*+\lceil C'\log\log L\rceil$, $H_{j+1}=\Gamma_0 H_j$ ($\Gamma_0=\lceil 4/\mu\rceil+1$) with $\tau=(x/p^d)^{1/d}$, $\epsilon=x^{(d-1)/d}/(8p^dA^2)$, keeping $N_j\le AH_j^Ap^{H_j}(j+1)$ and shrinking $|X_{j+1}|\le x(1-c_1 x^{(d-1)/d})$ ($c_1=1/(40p^dA^3)$). Bernoulli's inequality on $y_j=x_j^{-(d-1)/d}$ gives $y_{j+1}\ge y_j+ac_1$ for $m(L)\gg\log L$ steps, hence $|\{M_r\equiv w\bmod p^L\}|\le C_*(\log L)^{-d/(d-1)}$.

4. **Qualitative normality & several-order freezing (§7.8, pp. 28–30, [L1703–L1834](../paper.tex#L1703-L1834)).**
   - **Theorem 7.19** (p. 28, [L1705–L1718](../paper.tex#L1705-L1718)): Combines Theorem 7.18 and Lemma 7.11 for one order.
   - **Theorem 7.20** (pp. 28–30, [L1723–L1834](../paper.tex#L1723-L1834)): For distinct orders $1\le s_1<\cdots<s_m$, freezes at $J\ge J_1(L)=\max(L,\lceil L/s_1\rceil+\lceil L/d\rceil)$ (`eq:freezeJ`; note $J\ge L$ kills weight-gap-one lower monomials). Picks $\nu^*\in T$ with lexicographically least slot-order list $\mathbf o(\nu^*)$, proves $r_*=1\iff T=\{X_{a_*}\}$ (unique maximizing monomial of ordinary degree 1), imposes the row smallness conditions on $c,\kappa$ before choosing $\lambda$, constructs sequentially chosen bounded coordinates $y_j=a_j/p^{g_j}$ avoiding $c^d-a_j^d=M\ne0$, peels free and then bounded coordinates, uses the minimal-slot reciprocal covolume $p^{H_{\rm min}}$ for fixed higher coordinates, and finishes by $L^1$ Lebesgue-point localization.

5. **Full-range effective rates & weighted averaged isolation (§7.9, pp. 30–34, [L1836–L2057](../paper.tex#L1836-L2057)).**
   - **Theorem 7.21 & Corollary 7.22** (pp. 30–31, [L1838–L1897](../paper.tex#L1838-L1897)): One-order rates for all $d\ge r+1$ using $L=\lfloor c_0\log N\rfloor$, trimmed runs on $[0,N)$ ($B=\lceil 2\log_b N\rceil$), Theorem 7.18 on failed runs, and Erdős–Turán + Corollary 2.8 + Lemma 2.7 on retained runs ($\theta=\min(1,(d-r-1/2)/(rs))$).
   - **Lemma 7.23** (pp. 31–33, [L1929–L1998](../paper.tex#L1929-L1998)): Standalone weighted averaged isolation for $r_*\ge2$ with explicit parameter order:
     $$c=\sigma_r/2,\quad \kappa<\min\Bigl(\frac{1}{2r},\frac{c}{2d},\frac{1}{2(s_*+1)},\frac{1}{s_m+2}\Bigr),\quad \lambda\le\frac{\kappa(24s_m)^{-n_*}}{4},$$
     $$\mu_0<\min\Bigl(\frac{1}{d},\frac{1}{2r},\frac{\sigma_r}{8},\frac{\lambda}{3},\frac{c}{d}-\kappa,\frac{1}{2(s_*+1)}\Bigr),$$
     followed by $A,H_*\ge1,\epsilon_0>0$. Replaces Theorem 7.20's $L^1$ localization by the regular/irregular split on $V_H=H^{n_*-1}p^H$, summing higher-order slots via the convergent product $\prod_i\sum_{e_i\ge0}p^{e_i(1-o_i/s_*)}$.
   - **Theorem 7.24** (p. 33, proof & closing sentence for Theorem D finish on p. 34, [L2003–L2057](../paper.tex#L2003-L2057)): Iterates Lemma 7.23 to prove the weighted small-ball bound `eq:wsmallball` ($|\{M_P\equiv w\bmod p^L\}|\ll(\log L)^{-d/(d-1)}$ for $r_*\ge2$; empty zero set $\{M_P\equiv 0\bmod p^L\}$ for $r_*=1, L>v_p(A_{\nu^*})$), clears denominators ($b^e P = Y/D$) with weighted mass $M_Y$ and shifted model $R_n(Y)/D$, cuts $[0,N)$ into trimmed runs, discards runs with $M_Y(u)\equiv0\pmod{p^L}$, and closes with Corollary 2.8 + Lemma 2.7 ($\theta=\min(1,(d-r-1/2)/S^*)$).

**Literal source excerpt — Theorem 7.24, *Small balls* ([`paper.tex` L2015–L2031](../paper.tex#L2015-L2031)):**

```latex
\emph{Small balls.} Assume first $r_*\ge2$. We show that for every $w\in\Z_p$ and $L\ge3$,
\begin{equation}\label{eq:wsmallball}
\bigl|\{u\in[1,p^d):M_P(u)\equiv w\pmod{p^L}\}\bigr|\ll(\log L)^{-d/(d-1)} .
\end{equation}
Iterate \Cref{lem:wiso} on an outer cover of this set by unions of intervals, starting from $[1,p^d)$, exactly as in
the proof of \Cref{thm:smallball}. At a step with current measure $x>(\log L)^{-d/(d-1)}$ take
$\tau=(x/p^d)^{1/d}$ and $\epsilon=c_Px^{(d-1)/d}$ with $c_P\le\min(\epsilon_0p^{-(d-1)},1/(8p^dA^2))$ small, so that
$\epsilon\le\epsilon_0$ and the first term of the collision bound
costs at most a quarter of the main term. Use levels starting at $H_0\asymp1+\log\log L$ with a sufficiently large
constant and multiplied each time by an integer $\Gamma>4/\mu_0$; the previous deletions have
$O((j+1)H_{\rm prev}^{O(r)}p^{H_{\rm prev}})$ components, so the second error term and the boundary loss are $o(xV_H)$, and
$\epsilon\ge p^{-\mu_0H/8}$. At each isolated centre one flank of length $\delta_H/2$ misses the target residue as long as
$\pi_H\le L$, and the flanks are disjoint up to $O(J_E)$ boundary flanks. The new measure is at most
$x(1-c'_Px^{(d-1)/d})$, so $x^{-(d-1)/d}$ increases by a fixed amount at each of the $\gg\log L$ available levels, which
proves \eqref{eq:wsmallball}. If $r_*=1$, then $M_P(u)\equiv A_{\nu^*}\lfloor u^{1/d}\rfloor\not\equiv0\pmod{p^{v_p(A_{\nu^*})+1}}$
because $\lfloor u^{1/d}\rfloor\in[1,p-1]$, so the zero set $\{u\in[1,p^d):M_P(u)\equiv0\pmod{p^L}\}$ is empty for
$L>v_p(A_{\nu^*})$ (which is the case $w=0$ needed below).
```

## 4. What was and was not checked

* **Kernel-verified / Lean pins:** 31 / 31 Lean pin link occurrences (29 distinct targets) resolve at the exact lines of commits `e4809cf`, `c2c9da6`, `347ec3f` (re-verified 12 December 2026). For the upgraded §7 analysis, Lean covers only the finite algebraic/combinatorial cores named in `VERIFICATION.md` (`PowerSumPeeling.lean`); separately, the linear normality switch (Theorem A / 4.5, `RetirementDenominator`) and the fixed-support short-orbit bound (Lemma 4.3, `SmoothOrbit`) are kernel-verified at commit `e4809cf`.
* **Mechanical & finite checks:** Deterministic double-build on Hail passes with **49 pages** (803,632 bytes, SHA-256 `45d474c5f7f0d985970f4197b4732a9ceccb07394786291ee89de9457971ab91`), 0 undefined refs/cites, 0 BibTeX warnings, 0 overfull boxes; `python -B scripts/phase23_nonlinear_short_orbits.py` exits 0 (`All exact checks passed.`), along with the other four scripts listed in `VERIFICATION.md`.
* **Not checked by any human:** Gate G3 is **Open (unscheduled)**. Cross-provider AI review is not independent human peer review.
* **Remaining primary-text gaps (Gate G4):** paywalled full texts of Colebrook (1970) and Wagner (1995), full-text check of Korobov (1972) / Bourgain–Chang (2006) for Lemma 2.7 (no method novelty claimed), non-contiguous Kano–Shiokawa / Wagner representation test, and direct visual inspection of the paywalled OUP typeset DEKKM PDF page.

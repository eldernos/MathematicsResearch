# E-report · Phase 66, team E (E1 adjacent binary changes, E2 consecutive waits for $e$)

Base: Phase 65 receipt `5a7a92ca` (worktree at that commit; math tree as pinned in `Brief.md` §2). Read: E3a §§1, 4–6, W2 E2–E3 §§2–3 (Thm 3.1, Cor 3.2, Thm 3.3, Cor 3.4), E3b §§0–4. Files written (all outside the repository, nothing committed or pushed):
`E-report.md` (this), `E-lift.md` (paper proof of the lifting sublemma and Theorem S), `E-checks.py` (exact checks, no asserts), `E-run-all.sh` (replay script), outputs `E-checks-*.out`, `E-checks-hashes.txt`, `E-patch1.py` (build helper used once to add checks D4/G4; harmless to delete). No Lean files; Hail was not used (the checks are pure Python; parent replays them).

## 1. One-paragraph answer

No breakthrough for $e$. No strict improvement of the $\mu_*(e;2)$ bound, no superlogarithmic growth of $T_2(N)$, no recurrent ternary digit. What E produced: (i) a corrected, proved restricted 2-adic lifting sublemma with a same-index second-column isometry; (ii) one new *rigorous-on-paper* sparsity theorem for adjacent binary marked pairs of bounded type (Theorem S, tower growth), plus an unconditional closing of every bounded-$h$ residue target lying in the value set $V=\{Q_m\}$ (extending W2's $h\le2$ to the six classes $(\rho,r)=(0,1),(1,1),(1,-7),(2,-1),(2,7),(3,-1)$ at $h=3$), and an exact reduction of all other bounded-$h$ targets to a 2-adic Liouville-type statement; (iii) a bookkeeping observation that the E3b Siegel step as displayed supports any exponent $\theta<1/69$, and with re-optimized parameters $\theta<1/65.6$ (approaching $1/62$), in place of $1/80$ — **candidate only, unverified line by line**; (iv) numerical confirmation of the signed congruences and of $v_2$ isometry; (v) two clean negative statements (same-lift coupling is 2-adically automatic; extra shifted columns cannot raise the rank).

## 2. Verdict table (labels per `AGENTS.md`)

| # | Statement | Quantifier / scope | Label | Where | Unresolved step |
|---|---|---|---|---|---|
| E-1 | $v_2(Q_k-Q_l)=1+v_2(k-l)$ **only for $k\equiv l\ (4)$**; false off class ($Q_0=Q_1$, 40,000/60,000 off-class pairs fail) | all $k,l\in\mathbb Z$ with reflection | `Paper proof` + `Finite certificate` (−300 ≤ k<l < 600) | E-lift §0–1, B1/B2 | Lean not done |
| E-2 | Sublemma L(1)–(5): coefficient table $p_{\rho,j}$, isometry, bijection, same-index second column $\varphi_\rho$ isometry, reduced-index uniqueness | $\rho<4$, $m\ge3$ | `Paper proof` | E-lift §1 | Lean decomposition sketched (restricted integer form avoids $\mathbb Z_2$) |
| E-3 | Signed congruences $\beta'\equiv\epsilon Q_{k'}$, $\alpha'\equiv-\epsilon Q_{k'+1}$ (same sign) mod $2^g$; integrality; cross determinant; $\beta'^2<9\cdot2^{v-w}$ | all 9,656 adjacent pairs with $u\ge8,\ k'\ge2$ in binary $e$ below position 19,500 (fast mode; full mode 59,500) | `Finite certificate` for the identities (E3a Prop 5.2: `Paper proof`) | G1–G4 | marked regime $\lambda>\sqrt2-1$ is **empty** below 19,500; identities are tested, not the hypothesis |
| E-4 | **Theorem S**: adjacent λ-marked pairs ($\lambda>\sqrt2-1$) of type ≤ h are tower-sparse in each residue class; count ≤ $(2^h+4)(\log^*X+C_\lambda)$ | fixed $\lambda,h$; $v\le X$ | `Paper proof` (uses E3a Prop 5.2(3), `GF-469` cap $w\le v+1$) | E-lift §2 | only $h<\log_2\log X-\omega(1)$ beats the trivial $O(\log X)$ count; **L1 not resolved** |
| E-5 | All bounded-$h$ targets in the value set $V$ are excluded for large $v$ (new: $(0,1),(1,1),(1,-7),(2,7),(2,-1),(3,-1)$ at $h=3$) | late adjacent λ-marked pairs | `Paper proof` | E-lift L(3), §2 | non-value classes remain, first at $h=3$: $(3,7)$ and $(0,-7)$ |
| E-6 | Non-value bounded-$h$ target $\Rightarrow$ need $t_{\rho,r}$ approximated by integers $n$ to $2^{-cn}$ (2-adic Liouville strength) | per $(\rho,r)\notin V$ | `Paper proof` (reduction), `Open` (the approximation statement) | E-lift §2 (L$_{\rho,r}$) | no 2-adic Baker for P-recursive $Q_k$ |
| E-7 | Same-lift second-column coupling is 2-adically automatic; carries only an Archimedean size condition ($|\alpha'|\lesssim k'2^h$) | all pairs | `Paper proof` | E-lift L(4), §3 | – |
| E-8 | Finite: all $|r|<64$ non-value targets: minimal admissible $k'$ has bit length 54 at $g=60$; second column at the same lift has centered bit length ≥53/60 | $\rho<4$, $g=60$ (fast) / 90 (full) | `Finite certificate` | E-section | no asymptotic content |
| E-9 | Finite scan, $k\le4\cdot10^5$ (fast) / $2\cdot10^6$ (full): longest small-centered-residue run of $Q_k\bmod 2^{64}$ is 24 at $k=159071$ (random scale $\log_2K=18.6$) | $k>50$ | `Finite certificate` | F | consistent with W2 `[E4]` (run 19 for $k\le500$) |
| E-10 | E3b Siegel bookkeeping: the exponent $1/80$ can be replaced by any $\theta<1/69.3$ using only the slack in the displayed constants; by $\theta<1/65.6$ (→ $1/62$) after re-optimizing the pigeonhole parameters | $\max(d,m)\le c\,n^\theta(\log n)^{1-\theta}$ | **`Candidate / unverified`** (parameter arithmetic exact; derivation not re-proved) | §4 below, I section | independent re-derivation of the error constant $c=\alpha+\beta+1$, transport cost, $|p_j|$ bound |
| E-11 | No near doubling in tested data: base 2, $n\in[200,17700)$: max wait $t(n)-n=15$, $d>n/2$ always; base 3, $n\in[100,5700)$: max wait 8 | fast mode | `Finite certificate` (measurement) | H | E2 hypothesis is never active at accessible scales |

Benchmark diff: **none** (no registered result or named theorem changes any benchmark status). `OB-15`, `OB-16`: unchanged, `Open`.

## 3. E1 in detail

**Recovered.** Setting of E3a §5 in base 2. For every adjacent pair $(j,j+1)$ below position 19,500 with $u\ge8$, $k'\ge2$: coordinates $(\alpha',\beta')$ at the balanced index are integers, $\beta'\equiv(-1)^{k'}\sigma Q_{k'}$ and $\alpha'\equiv-(-1)^{k'}\sigma Q_{k'+1}\pmod{2^g}$ with the same $\sigma=P_{j+1}-2^gP_j=\pm1$, and the cross determinant equals $2(-1)^{k_0}q_jc$ (9,656 pairs, all pass). The Padé determinant is $Q_kE_{k+1}-Q_{k+1}E_k=2(-1)^k$ in the indexing $Q_0=Q_1=1$. Theorem 3.3 holds only on one residue class mod 4 (E-lift §0).

**Inverse lifts at the same index (the requested comparison).** For a target $r\equiv\varepsilon_\rho\ (8)$ the first-column lift is the unique $t_{\rho,r}\in\mathbb Z_2$, the second column at that same lift is $\varphi_\rho(r)$, and $\varphi_\rho$ is a 2-adic isometry (E-lift L(4)). Therefore the two columns carry **one** 2-adic constraint, not two. The real content of the second column is Archimedean: $|\alpha'|\lesssim k'2^h$ asks that $\varphi_\rho(r)\bmod 2^g$ also have a short centered representative. For all 58 non-value targets with $|r|<64$ it does not: at precision $2^{60}$ the second column has centered bit length ≥53. The joint image over all lifts misses the box. The free-index witnesses $k=375937624308$ ($\rho=0$) and $k=320274996778$ ($\rho=2$) are exactly the lifts of $r=9$ and $r=-9$ at $g=40$; they have $\log_2k\approx38.5$ against $g-1=39$, the maximal height allowed by L(5), so they are far from any balanced index (where $k'\approx v/\log v$ and $g\ge v/3$). They test only "single-column image forbids runs", which is false.

**What bounded $h$ now means.** $h$ bounded is $w\ge v-2h+O(1)$, a near doubling after the marked change. (i) $(\rho,r)\in V$: closed unconditionally by $v_2(Q_k-r)=1+v_2(k-m)\le1+\log_2(k+|m|)$ (the isometry), which beats $g\ge v/3$ (E-5). (ii) Any $(\rho,r)\notin V$: infinitely many pairs with that target would force $t_{\rho,r}$ to be approximated by integers $n$ with $v_2(t-n)\ge g-3\ge cn$. Consecutive approximations then satisfy $n'\ge n+2^{cn}$ (the tower spacing of R1 item 4 in the 2-adic setting), which is Theorem S. So bounded-$h$ is either empty or tower-sparse; the exact missing statement is the 2-adic approximation exponent of the finitely many numbers $t_{\rho,r}$ (E-6).

**What this does not do.** It does not touch E3a L1 for unbounded $h$, which is the generic case. A relaxation consistent with every identity used here exists whenever $t_{\rho,r}$ is allowed to be a 2-adic Liouville number; E-lift §3 and the free-index witnesses show that no argument using only the image of $Q_k\bmod 2^g$ over unrestricted indices can exclude runs. No countermodel respecting the real size constraints was constructed (and none attempted beyond this relaxation statement).

**First failed attempts (kept).** (a) "Avoid the interval $[0,k'/4]$ by the preimages of all small targets": fails, $r=1$ has $t=0$ in every class $\rho\in\{0,1\}$. Value-set targets are exactly the ones with small integer preimage. (b) Using the second column to constrain the first: automatic by L(4). (c) Using $Q_{k'-1}=Q_{k'+1}-(4k'+2)Q_{k'}$ to propagate the run: gives a window of $m\le (g-h)/\log_2(4k')$ columns all with short centered residues, but no contradiction because each is again a one-index condition.

## 4. E2 in detail

**Rebuilt budget (E3b §§3–4, W2 §3.1).** At the balanced index the integer row has $\|L\|_\infty\le64(z+2)^2b^{\max(d,m)}$ (W2 Cor 3.2(2)) and, for every $k\ge1$ balanced or not, $\|L\|_\infty>\frac{35(b-1)}{22(b+1)}b^{\max(d,m)}$ (Cor 3.2(1)). So the height cost $b^{\max(d,m)}$ is forced; no re-indexing removes it. The separation lemma (7) supplies $|L\cdot F|>z^{-5l}$ for $\|L\|_\infty\le z^{l/32}$, $l\le z^{\theta}$ ($\theta=1/80$). Hence $\max(d,m)\lesssim(l/32)\log_bz\asymp H_\theta(n)=n^\theta(\log n)^{1-\theta}$.

**Where the exponent comes from.** Three coupled constants: $D=\alpha l$ (degree of $P$), $B=(128l)^{\beta l}$ (height), $M=D+l$.
* Pigeonhole for $3l$ vanishing coefficients: $\alpha\beta>3(\alpha+1+\beta)$, i.e. $(\alpha-3)(\beta-3)>12$. The displayed $(\alpha,\beta)=(7/2,28)$ gives $98>97.5$ (check I1) — tight.
* Error of the polynomial part: $\|U-PF\|\le(128l)^{(\beta+\alpha+1)l}z^{-l-1}$, exponent $c=\alpha+\beta+1=32.5$ (the note rounds it to 33).
* Determinant degree $(\alpha-3)l+9$, so $\approx(\alpha-3)l+11$ integer shifts, magnitude $\le((\alpha-3)l/2+5)$, each transport costing $O(z^2)$, total $z^{x l}$ with $x=\alpha-3$ (the note has $x=1/2$).
* Net exponent per unit $l$: $-1+x+c\theta$ (the note: $-1+1/2+33/80\le-1/16$). The separation lemma only needs this to be $<-\sigma$ where $z^{\sigma l}$ is the row height ($\sigma=1/32$).

So $\theta<(1-x-\sigma)/c$ and the proof as written supports $\theta<(1/2-1/32)/32.5=1/69.3$; with $\sigma\to0$ and $(\alpha-3)(\beta-3)>12$ optimized over $x$: $\theta^*=1/61.98$ at $x\approx0.436$, $\beta\approx30.5$, $c\approx34.96$; with the paper's $\sigma=1/32$, $\theta^*=1/65.58$ at $x=17/40$. All of these exact-rational calculations are in `E-checks.py` section I (check I1 and the printed table). At $n=10^{20}$ this moves the scale $n^{1/80}(\ln n)^{79/80}\approx78$ to $\approx84$ ($\theta=1/70$) or $\approx91$ ($\theta=0.0161$).

**Status: `Candidate / unverified`.** I verified the arithmetic of the parameters, not the proof. A reviewer must check, line by line in E3b §3: (i) $3l$ equations vs $(D+1)$ unknowns, entry size $(128l)^M$; (ii) the circle coefficient bound $2(64l)^j$ and the $z\ge l^{80}$ proviso (only $z\gg l$ seems to be used, but this must be confirmed for $\theta$ up to $1/62$); (iii) the tail exponent $c=\alpha+\beta+1$; (iv) the transport cost $z^{2r}$ with the shift range; (v) $|p_j|\le B(D+1)(z+4r)^D=z^{(\alpha+\beta\theta+o(1))l}$ (3.9 or 3.93 $<4$ for the new parameters, and a larger value would only change $5l$ in (7) to a larger constant); (vi) $4z^{\sigma l}\,z^{-\varepsilon l}<1/2$ with $\varepsilon=1-x-c\theta$. If (i)–(vi) hold the conclusion (1) of E3b holds for $\max(d,m)\le c_bH_\theta(n)$ for every fixed $\theta<1/65.6$, a strict improvement of the restricted exponent for $e$ in the E2 setting, but **not** a breakthrough on the decision-criteria sense unless reviewed and the transfer to actual hits is also supplied.

**(a) extra shifted columns.** The vector $F$ has 4 coordinates, so rank is 4; additional columns cannot raise it. The shifts only supply a nonvanishing translate of the 4×4 determinant, whose degree $(\alpha-3)l+9$ forces the $z^{xl}$ transport cost above. An *explicit* nonvanishing at a few fixed shifts would let $x\to0$ but then pigeonhole forces $\beta\approx12/x\to\infty$ and $c\to\infty$; the optimum is interior ($x\approx0.44$). To go beyond $\theta\approx1/62$ requires replacing the Siegel pigeonhole by explicit Hermite–Padé-type approximants of height $l^{c l}$ with small $c$; then $\theta\approx(1-x)/c$ (a **heuristic target**, e.g. $c\approx6$ would give $\theta\approx0.1$; nothing proved).

**(b) arithmetic improvement in the actual coefficient vector.** None found. Cor 3.2(1) shows the balanced row is at least $b^{\max(d,m)}$ in sup norm for every Padé basis, so no cancellation before estimation is available at an index $k\ge1$; the unbalanced index loses the upper bound (W2's $k=2$, $n=20$ example).

**Where a positive proportion could enter, and the synthetic example.** A row of height $b^{\delta n}$ needs $\sigma l\log z\gtrsim\delta n$, i.e. $l\asymp z$ (so $\theta\to1$). The error $(128l)^{cl}z^{-l}$ with $l=\eta z$ requires $c<1-x$, impossible for any construction whose height is $\ge l!$. So $d\ge\delta n$ is unreachable by any order-$l$ Padé/Siegel route of this shape. The synthetic $d\asymp\sqrt n$ example needs $\theta=1/2$ (budget $\sqrt n\approx10^{10}$ at $n=10^{20}$ against 78–91): outside the budget by a factor of $10^8$.

**Actual data (H).** Binary $e$, $n\in[200,17700)$: max wait $t(n)-n=15$, max $t(n)/n=1.0287$, never $d\le n/2$. Ternary: $n\in[100,5700)$: max wait 8. No near doubling occurs, so the E2 theorem is vacuous in the testable range (and so is any test of the budget). The relevant "d" values are $\ge n-15$.

**Transfer to actual hits.** Not attempted: E2's (1) bounds the wait after a restart at $t(n)+m$ with $\max(d,m)\le c_bH(n)$; converting a larger $H$ into $t_j-g_j\ge\delta t_j$ at all late literal changes (the $\mu_*(e;b)<2$ implication) needs the separate covering argument and Appendix B inference, neither done.

## 5. What to challenge first (for the human/other-provider reviewer)

1. E-lift L(1): Gauss content and the count of multiples of 4 among $2n$ consecutive integers; $c_{\rho,j}\to0$. (Numerics D4 reproduce the table.)
2. Theorem S step (2): the balanced indices of distinct marked pairs differ, and $v_2$ is applied to $Q_{k'_i}-Q_{k'_{i'}}$ with *both* $\equiv r\bmod 2^{\gamma(v_i)}$ (not $2^{g_{i'}}$).
3. E3b Siegel exponents (§4 list (i)–(vi)).
4. The convention $\beta'$ vs centered residue (sign $\epsilon$) in classes.

## 6. Next mathematical moves (prioritized)

1. Independent re-derivation of E3b §3 with general $(\alpha,\beta,\theta)$ (Candidate E-10). If it holds, $H_\theta$ replaces $H$ everywhere and the effective-range table needs recomputation.
2. Lean the restricted valuation statement $v_2(Q_{4t+\rho}-Q_{4s+\rho})=3+v_2(t-s)$ for $t\ne s\in\mathbb N$ and the same-index version; then Theorem S as a Lean theorem over an abstract sequence of marked pairs.
3. Attack (L$_{\rho,r}$) for the two $h=3$ classes $(3,7),(0,-7)$ by a *rigorous* 2-adic argument: e.g. prove $v_2(Q_k\mp7)\le\epsilon k$ for large $k$ from the recurrence modulo $2^{\epsilon k}$ using the polynomial structure of $f_\rho$ (a polynomial of degree $\approx4g$ mod $2^g$).
4. Unbounded $h$: no route found; the same-lift coupling is exhausted.

## 7. Replay

`sh E-run-all.sh` (runs fast and full, each under `python3 -I -B` and `python3 -I -B -O`, compares bytes, writes `E-checks-O-compare.txt` and SHA-256 hashes). Fast mode: ~80 s on this host. Output of the last fast run: `E-checks-fast.out` (all PASS). Full-mode outputs: `E-checks-full.out`, `E-checks-full-O.out`, `E-checks-O-compare.txt`, `E-checks-hashes.txt` (written when the run finishes; check these files for completion). Evidence: finite measurements only; cross-model review is not independent human peer review.

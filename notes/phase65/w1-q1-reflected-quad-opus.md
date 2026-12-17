# Phase 65 Q1 (Opus) · Reflected zeros of √2 and φ: both routes reduce to the empty-column count

**Open for 2 − √2 and Open for 2 − φ.** Neither route contradicts the contrary envelope (1). For each root separately, this note proves three things.

- The Route 1 target \(\mathcal A\le N^{3/4}/41\) and the Route 2 target \(M\le(293/276480-\delta)NL^3\) are each sandwiched between explicit upper bounds on the deep weight \(G\). Neither can pay independently of \(G\).
- \(G\) is comparable, up to a factor 2 and \(O(N^{3/5})\), with the number \(Z_0(N)\) of integers in \([1,N]\) outside \(E+E\).
- The repaired formal surrogate \(r^{(x-1)}_{x+j}=2-2a_j\) (with \(O(S(N))\) parity/odd-\(H\) column corrections) passes every exact local constraint known here. It is excluded only by a global energy identity, and carry spikes outside the bands can satisfy that identity.

The first unproved line is the same for both roots: under (1), \(G_{\rm long}(N)\le(1/27-\delta)N^{3/4}\) on unboundedly many even \(N\).

Base `250deacac3e2a771e6ea40e00ef4a8fb92737f57` on `research/phase-65-classical-repetitions`. Inputs:

- [Lean](../../NormalityChecker/Phase63QuadraticOvershoot.lean) and [Phase 57 envelope](../../NormalityChecker/Phase57QuadraticFamily.lean#L521);
- [Phase 64 Q1](../phase64/w1-q1-reflected-quad-astra.md) with its [review](../phase64/r1-q1-reflected-quad-review-opus.md);
- [Phase 62 W1 §2](../phase62/w1-d2-quad-gate-astra.md#energy-supplies-its-own-cuts) and [Phase 62 W2](../phase62/w2-ex-quad-pie-sol.md).

Every assertion carries its own evidence label. No benchmark status changes, and no priority is claimed. Cross-model review is not independent human peer review.

## 0. Status by root

| Root (H, C) | Digits counted by S(n) | Status | Strongest new statement | First unproved line |
|---|---|---|---|---|
| 2 − √2 (4, 2) | zeros of √2 | Open | Theorems A–C (Paper proof from Kernel-verified inputs); Theorem D (Paper proof using GF-539 cofinal energy) | G_long(N) ≤ (1/27 − δ)N^{3/4} on unboundedly many even N under (1) |
| 2 − φ (3, 1) | zeros of φ | Open | Theorems A–C and Theorem D (using GF-539), with the odd-H corrections of §3.3 | the same line |

## 1. Notation and inputs

Notation follows Phase 64 §1. Write \(a_0=0\), \(E\) for the support, \(S\), \(r_s\), \(P(n)\), \(T_0=-C\) and \(T_i=2T_{i-1}-r_i+Ha_i\). The walls are \(-H<T_i<S(i)\). The strict upper wall is the Phase 63 A1 §1 paper proof; Lean proves \(T_i\le S(i)+2\). Put \(c=\sqrt{8/\pi}\). The contrary envelope, for fixed \(K,D\ge0\) and all large \(n\), is
\[
S(n)\le c\sqrt n+Kn^{1/10}+D. \tag{1}
\]
New notation:
\[
\mathrm{trb}(i)=a_i+a_{i+1}+a_{i+2}+[2\mid i]\,a_{i/2},\qquad
G(N)=\#\{t\le N:T_t=0=a_{t+1}=a_{t+2}\},
\]
\[
Z_0(N)=\#\{1\le s\le N:r_s=0\},\quad
X_2(N)=\#\{1\le s\le N:r_s\ne2\},\quad
\theta(M)=\#\{0\le i<M:\mathrm{trb}(i)>0\},\quad
\tau_i=T_i-2 .
\]
\(G\) is Lean's `gapWeight`. By `deep_iff_pass` it equals the sum of clipped pass weights. \(Z_0(N)\) counts the integers in \([1,N]\) outside \(E+E\).

| Kernel-verified input | Content used | Anchor |
|---|---|---|
| `reflected_walls` (private) | \(-H<T_n\) and \(T_n\le S(n)+2\) for both literal roots | [L1716](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1716) |
| `regular` (private) | if trb(i) = 0, then \(T_i=0\) with \(i\) deep, or \(T_i\ge2\) | [L1464](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1464) |
| `trouble_sum` (private) | \(\sum_{i\le N}\mathrm{trb}(i)\le4S(N)+3\) | [L1419](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1419) |
| `deep_iff_pass` | deep cuts are exactly the clipped pass intervals | [L1584](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1584) |
| `reflected_carry_bound` | \(\sum_{s\le N}(r_s-2)_+\le2(P(N)-2N)+4G(N)+98S(N)+84\) | [L1530](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1530) |
| `reflected_long_eventually` | under (1), \(G_{\rm long}(2X)>(2X)^{3/4}/27\) eventually | [L1773](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1773) |
| `pairMass_le_abel_envelope` | if \(S(j)\le c\sqrt j+D\) for \(j\le N\), then \(P(N)\le2N+2c\sqrt N D+D^2\) | [Phase 57 L521](../../NormalityChecker/Phase57QuadraticFamily.lean#L521) |

The private lemmas are kernel-checked inside their module but are not exported.

**Paper proof.** Apply the last row with the uniform allowance \(D_N=KN^{1/10}+D+\max_{n<n_0}S(n)\). Under (1) this gives
\[
\varepsilon(N):=P(N)-2N\le 2cKN^{3/5}+O(\sqrt N). \tag{1.1}
\]
**Paper proof.** Let \(f=\sum a_nx^n\) and \(T(x)=\sum T_sx^s\). The recurrence is equivalent to \(f^2-Hf+C=(2x-1)T(x)\), and so to
\[
r_s-2=2\tau_{s-1}-\tau_s+Ha_s\qquad(s\ge1). \tag{1.2}
\]
For a truncated \(f\), evaluating at \(x=1/2\) returns the old-square identity \(2^mT_m=J_m-D_m\), where \(D_m\) is the prefix norm.

## 2. Theorem A: deep weight, empty columns and non-two columns

**Theorem A (Paper proof from the Kernel-verified walls, `regular` and `trouble_sum`, and the strict wall).** For either literal root and every \(N\ge1\), put \(M=N+1\). Then \(\theta(M)\le4S(N)+3\), and

- (A1) \(\sum_{i<M}T_i=P(M)-HS(M)+C+T_M\);
- (A2) \(\sum_{i\le N}(2-T_i)_+\le2G(N)+(H+1)\theta(M)\);
- (A3) \(\sum_{i\le N}(T_i-2)_+\le(P(M)-2M)+C+2G(N)+(H+1)\theta(M)-(H-1)S(M)\);
- (A4) \(G(N)-S(N)\le Z_0(N)\) and \(2Z_0(N)\le2G(N)+4\theta(M)+\sum_{i\le N}(T_i-2)_+\);
- (A5) \(X_2(N)\le G(N)+2\theta(M)+2\sum_{i\le N}(T_i-2)_+\).

*Proof.*

- (A1) is the recurrence summed over \(1\le i\le M\). It holds for every 0/1 word.
- (A2): by `regular`, a non-trouble cut is either deep with \(T_i=0\) or has \(T_i\ge2\). A trouble cut has \(T_i\ge1-H\).
- (A3) follows from (A1), \(\sum(T-2)_+=\sum(T-2)+\sum(2-T)_+\), \(T_M\le S(M)-1\) and (A2).
- (A4), lower bound. Inside a maximal run \([x,y]\) of deep cuts, every column \(s\in(x,y]\) has \(T_{s-1}=T_s=a_s=0\), hence \(r_s=0\). Before the first one, \(T<0\), and a negative carry stays negative until a one occurs. When a run ends at \(y\), \(T_{y+1}=-r_{y+1}\). If that is 0, then since \(y+1\) is not deep, there is a one at \(y+3\), before any later deep cut. So each run has its own preceding one, and there are at most \(S(N)\) runs.
- (A4), upper bound. Classify the empty columns \(s\le N\). A trouble \(s\) is counted by \(\theta(M)\). A non-trouble \(s\) with \(T_s=0\) is deep. Otherwise \(a_s=0\) and \(T_s=2T_{s-1}\ge2\). If \(T_{s-1}=1\), then \(s-1\) is trouble. If instead \(T_{s-1}\ge2\), then \(T_s-2\ge2\).
- (A5). Let \(a_s=0\), \(T_s\ge2\) and \(r_s=2T_{s-1}-T_s\ne2\). Then \(T_{s-1}\ne0\). So either \(s-1\) is trouble, or \(T_{s-1}\ge3\), or \(T_{s-1}=2<3\le T_s\). ∎

With Lean's weaker wall \(T_M\le S(M)+2\), replace \(C\) by \(C+2\) in (A3) and in the bounds below.

**Paper proof (consequences).** Under (1), (1.1) and \(\theta=O(\sqrt N)\) give
\[
G(N)-O(\sqrt N)\le Z_0(N)\le2G(N)+\tfrac12\varepsilon(N+1)+O(\sqrt N),\qquad
X_2(N)\le5G(N)+2\varepsilon(N+1)+O(\sqrt N),
\]
\[
\sum_{i\le N}|T_i-2|\le4G(N)+\varepsilon(N+1)+O(\sqrt N). \tag{2.1}
\]
**Corollary A6 (Paper proof; Kernel-verified input `reflected_long_eventually`).** Under (1), for every sufficiently large even \(N\), \(Z_0(N)>N^{3/4}/27-S(N)\). That is, \(E+E\) misses more than \(N^{3/4}/27-O(\sqrt N)\) integers of \([1,N]\). Conversely, if \(Z_0(N)\le(1/27-\delta)N^{3/4}\) on unboundedly many even \(N\), then (1) fails for that pair \((K,D)\).

**Relation to earlier work.** (A1)–(A3) are the telescoped recurrence behind Phase 62 W1 (3) and Lean's `reflected_step` and `reflected_carry_bound`. The Lean term \(4G\) reappears as \(2Z_0\le4G+\cdots\). The new content is the empty-column formulation and the count \(X_2\) with coefficient 5; Phase 62's \(\Lambda\) gives 8 for the \(L^1\) mass.

**Finite certificate (consistency only).** For both literal roots:

- (A1) holds at every cut through 16,512;
- (A2)–(A5), `trouble_sum`, the bound on deep runs and Lean's carry bound hold at every cut through 16,384.

The literal roots are dense, so these checks are not tests of the regime (1). Through 16,384, S = 8155 and 8175, \(P-2n\approx3.3\cdot10^7\), \(G=1\), and \(Z_0=4\) and 8. The zero carries are exactly \(\{1,4,6,9,10\}\) and \(\{5,12,21\}\).

## 3. Route 1: localization

### 3.1 Exact decomposition by the smaller summand and the distance to the boundary

**Paper proof; Finite certificate.** Take a piece of the union-first construction (Phase 64 §4). It starts after an occupied \(x\) with predecessor \(x-d_x\), and its old prefix is \(x-1\). As the prefix advances, every representation is retained. An ordered old pair in column \(x+j\), \(1\le j\le h_x\), has the form \((j+\delta,\,x-\delta)\) with \(\delta\ge d_x\). Hence
\[
r^{(x-1)}_{x+j}=\sum_{\delta=d_x}^{x-1-j}a_{j+\delta}\,a_{x-\delta},\qquad
\min(j+\delta,\,x-\delta)\ \ge\ d_x+j. \tag{3.1}
\]
The smaller summand exceeds the offset \(j\) by exactly the distance \(\delta\) of the larger summand below \(x\). So \(\mathcal A\) counts the triples \((x,u,v)\in E^3\) with \(u,v<x<u+v\le x+h_x\).

For every band column through 16,384 (224 for 2 − √2 and 383 for 2 − φ), (3.1), the brute-force list of pairs and the bound on the smaller summand agree exactly.

**Open (heuristic only).** Under the critical Abel profile \(\rho(t)=\sqrt{2/(\pi t)}\), column \(s\) has an expected \((8/\pi)\arcsin\sqrt{y/s}\) of its two ordered pairs with smaller summand below \(y\). The boundary exclusion in (3.1) therefore removes an expected \((8/\pi)\arcsin\sqrt{(d_x+j)/(x+j)}=O(x^{-1/4})\) per column at typical gaps \(d_x\asymp\sqrt x\). Localizing at the active boundary creates no leading-order deficit.

### 3.2 Theorem B: the localized demand is two-sided comparable with G

**Theorem B (Paper proof: Phase 64 (8) and pass packing; Kernel-verified `reflected_carry_bound` and `reflected_walls`; (1.1)).** Under (1), on all sufficiently large even \(N\), the union-first demand over all clipped long passes satisfies
\[
\big(\tfrac23-o(1)\big)G_{\rm long}(N)\ \le\ \mathcal A(N)\ \le\ 2G(N)+4G(3N+3)+O(N^{3/5}).
\]
*Proof of the upper bound.* Old pairs are among all pairs, and the pieces are disjoint. Their total length satisfies \(J\le V\le W\le G(N)\), and every column is at most \(2N+3\le M_0=3N+3\) (since \(R\le 2p+2\) and \(q\ge p\) give \(R+k\le 2N+3\), and Phase 64 §4's ceiling \(M_0=3N+3\) still covers them). Hence \(\mathcal A\le2J+\sum_{s\le M_0}(r_s-2)_+\). Apply Lean's carry bound at \(M_0\); its hypothesis \(T_{M_0}\le S(M_0)+2\) holds by `reflected_walls`. Then use (1.1) at \(M_0\). ∎

**Paper proof (consequences).**

- (i) If \(\mathcal A\le\lambda N^{3/4}\) on unboundedly many even \(N\), then \(G_{\rm long}\le(3\lambda/2+o(1))N^{3/4}\) there. At \(\lambda=1/41\) this is \(3/82<3/81=1/27\). The Route 1 target therefore already contains a direct bound on \(G_{\rm long}\), stronger by the factor 81/82 than the contradiction needs.
- (ii) If \(G(n)\le gn^{3/4}\) for all large \(n\), then \(\mathcal A(N)\le(2+4\cdot3^{3/4}+o(1))gN^{3/4}<12gN^{3/4}\).

So no localization estimate is an independent payment. The Route 1 target is equivalent to the conclusion up to the constants 2/3 and 12 and a threefold dilation of the cut. This makes the Phase 64 referee's note n4 quantitative. A global surplus bound containing \(4G\), as in Lean's carry bound, enters only the upper side.

### 3.3 The repaired surrogate passes every exact local test

The formal surrogate \(r^{(x-1)}_{x+j}=2-2a_j\) makes every band column equal to 2 and keeps the band carries at 2, meeting (7) with zero slack (\(\sum_{j\le h}(2-2a_j)=2h-2S(h)\)); adding the \(O(S(N))\) local parity corrections on occupied diagonals (and, for odd \(H\), one corrected pass column) yields a repaired profile satisfying every exact local constraint in the table below.

**Paper proof.** Take a pass with \(T_{R-3}=0\) and band offsets \(1\le j\le h\) before the successor of \(R\). Then
\[
U_h:=4r_{R-2}+2r_{R-1}+r_R+\sum_{j\le h}2^{-j}r^{(p)}_{R+j}=H-2z_h-2^{-h}T_{R+h},
\qquad z_h=\sum_{j\le h}a_j2^{-j}. \tag{3.2}
\]
This is the exact finite form of (6). If \(T_{R+h}=2\), then \(U_h<\sqrt\Delta\le U_h+2^{1-h}\), since \(H-2z=\sqrt\Delta\).

| Exact constraint | Effect on the surrogate | Verdict |
|---|---|---|
| Carry walls −H < T < S | T ≡ 2 is strictly inside once S ≥ 3 | not excluded |
| Column parity (r_s is odd iff s/2 ∈ E) | an occupied diagonal makes the column odd; T moves by ±1 and the next column corrects it | not excluded; O(1) per diagonal and O(S) in total |
| Residues mod 4 | r_s = 2·#(unordered off-diagonal pairs) + [s/2 ∈ E]; the unordered count is free mod 2 | not excluded |
| Prefix norm D_m | bounds only gap lengths (B ≤ 2R + 2, Phase 64 §4); along an empty run D_{x+j} = 4^j D_x | no constraint on band profiles |
| Pass identity (6), as (3.2) | U_h increases to √Δ at rate 2^{1−h} | consistent: exact from j = 1 for √2 (r_R = 2); one corrected column for φ |
| Demands (7)–(8) | met with zero excess | pays the demand |
| 0/1 Parseval energy (GF-539; Theorem D) | requires Σ_{i≤X}(T_i − 2)² ≥ (87/500 − o(1))X on cofinal X | excludes T ≡ 2 globally, not on the band union (of length ≲ G) |
| Ridout (External input) | gaps are o(p) | says nothing about band profiles |

For φ, the value \(H-2=1\) is odd. Without a diagonal, the pass column has \(r_R\in\{0,2\}\), so \(T_R\in\{3,1\}\). Then \(r_{R+1}\in\{4,0\}\) restores \(T=2\), and the band's old total is \(2h-2S(h)\pm2\). Similarly, at a one-bit \(R\) with \(T_{R-1}=2\), the two-world needs \(r_R=H+2=5\), which also requires a diagonal. Otherwise \(r_R\in\{4,6\}\) and one corrected column follows; in total this costs \(O(S(N))\). For √2, both \(H-2=2\) and \(H+2=6\) are even.

**Finite certificate.** Both cases are checked exactly for \(h\le64\) using the literal low bits of each root. At every \(j\le64\), (3.2) holds and \(T=2\). The bracket \(U_h^2<\Delta\le(U_h+2^{1-h})^2\) holds. The tuples \((r_R,\ \text{old total},\ 2h-2S(h))\) are \((2,64,64)\) for √2 and \((0,78,76)\) and \((2,74,76)\) for φ.

**Answer to the brief.** The surrogate pays the demand, and no exact local arithmetic constraint excludes it on the band union. The only exact obstruction found is the global energy of Theorem D, which carry spikes outside the bands can pay.

### 3.4 Second moment, differencing and incidence

**Paper proof.** Write \(c_j=r^{(x-1)}_{x+j}\).

- **Localized second moment.** By (3.1),
  \[
  \sum_jc_j^2=\sum_jc_j+\sum_{\delta\ne\delta'}a_{x-\delta}a_{x-\delta'}\,\#\{j\le h:a_{j+\delta}=a_{j+\delta'}=1\}.
  \]
  The surrogate has \(c_j\in\{0,2\}\) and \(\sum c^2=2\sum c\), and it satisfies the Cauchy–Schwarz bound \((\sum c)^2\le h\sum c^2\). Moment inequalities therefore cannot separate it from a true profile without new input on the off-diagonal correlations.
- **Differencing.** The surrogate has \(\sum_j|c_{j+1}-c_j|\le4S(h+1)\). No available constraint forces more variation inside bands.
- **Weighted incidence.** \(\mathcal A\) is the triangle count of §3.1. BA-300 shows the unrestricted incidence chain is tight at \(X^{3/4}\) in the ordinary orientation. Its bypass inputs are a positive close-pair surplus, or the full critical Abel profile used beyond incidence. Neither is supplied here for the reflected orientation, and the surrogate has zero surplus inside the bands.

**Finite certificate (dense regime only).**

| Root | Bands | Total length | Old pairs | Surrogate | Σc² |
|---|---:|---:|---:|---:|---:|
| 2 − √2 | 61 | 224 | 416,172 | 278 | 1,035,065,864 |
| 2 − φ | 243 | 383 | 845,380 | 510 | 2,402,964,934 |

## 4. Route 2: clipped holes and the fourth moment

**Required moment, derived before any data (Paper proof).** Take \(L=\lfloor N^{1/4}/512\rfloor\). Phase 64 (2) gives \(G_{\rm long}\le H_N^*+LS(N)\le H_N+(1/320+o(1))N^{3/4}\), and \(M\ge16L^4H_N\). Moreover \(16L^4N^{3/4}=(1/32)NL^3(1+o(1))\). The contradiction with \(G_{\rm long}>N^{3/4}/27\) therefore follows from
\[
M\le\Big(\tfrac{293}{276480}-\delta\Big)NL^3\quad\text{on unboundedly many even }N,\qquad
\tfrac{293}{276480}=\tfrac1{32}\Big(\tfrac1{27}-\tfrac1{320}\Big). \tag{4.1}
\]
The brief's \(H_N\le N^{3/4}/32\) corresponds to \(M\le NL^3/1024\), and \(1/1024<293/276480\).

**Theorem C (Paper proof: Phase 64 (2), (5); Kernel-verified `reflected_long_eventually`).** Under (1), at this width and on all large even \(N\),
\[
\Big(\tfrac{293}{276480}-o(1)\Big)NL^3\ \le\ 16L^4\big(G_{\rm long}-LS(N)\big)\ \le\ M\ \le\ 16L^4G(N)\,(1+o(1)).
\]
The right inequality is (5) with \(G\ge G_{\rm long}>N^{3/4}/27\), which makes its error terms \(o(LG^{1/4})\).

Decompose (5) as \((2L-Z_t)_+\le2D_t+E_t+O(\log N)\). Here \(D_t\) counts deep cuts in \([t,t+L)\), and \(E_t\le3L\) counts trouble and diagonal incidences, with \(\sum E_t=O(LS(N))\). The three contributions are:

- **diagonal mass:** \(\sum E_t^4\le27L^3\sum E_t=O(L^4\sqrt N)=o(NL^3)\);
- **edge losses:** \(O(N\log^4N)=o(NL^3)\);
- **zero-carry dependence:** \(L^4B_L\le\sum D_t^4\le L^4G(N)\), with \(B_L=\sum(k-L)_+\ge G_{\rm long}-LS(N)\).

The zero-carry term is the whole moment. (4.1) implies \(G_{\rm long}\le(1/27-32\delta+o(1))N^{3/4}\), which already contradicts the kernel theorem directly. Conversely, (4.1) follows from \(G\le(293/8640-\delta')N^{3/4}\), and \(293/8640<1/27\). Route 2 can succeed only through a direct bound on the deep weight at least as strong as the contradiction needs. It is not an independent payment.

**Finite certificate.** At every cut \(1\le N\le64\) and at \(N=16384\), for widths \(\min(L,N)\) with \(L\in\{0,1,2,4,16\}\), the following hold:

- the bracket \(L^4B_L\le\sum D_t^4\le L^4G\);
- the floor \(M\ge16L^4H_N\);
- inequality (2) and, where applicable, the converse (3);
- the summed potential inequality (4).

The holes at widths 1, 2, 4 and 16 are 4, 1, 0, 0 for √2 and 8, 4, 0, 0 for φ, as in Phase 64. The prescribed width is 0 at these finite cuts.

## 5. Theorem D: carry energy and spikes

**Cited (Paper proof, Phase 62 W1 §2, GF-539).** Every 0/1 support with \(S(n)=O(\sqrt n)\) has \(\limsup\mathcal E(X)/X\ge7/4\), where \(\mathcal E(X)=\sum_{s=1}^X(r_s-2)^2\). The cuts with \(\mathcal E(X)\ge87X/50\) are cofinal. The method compares \(F(\rho e(\theta))^2\) with \(2x/(1-x)\) using Parseval, and \(\|F\|_2^2=F(\rho^2)\) for 0/1 coefficients.

**Theorem D (Paper proof; new corollary).** Under (1), on those cofinal \(X\),
\[
\sum_{i\le X}(T_i-2)^2\ \ge\ \Big(\tfrac{87}{500}-o(1)\Big)X,\qquad
\Big(\max_{i\le X}T_i+H\Big)\big(4G(X)+O(X^{3/5})\big)\ \ge\ \Big(\tfrac{87}{500}-o(1)\Big)X .
\]
*Proof.* By (1.2), \((u+v)^2\le(1+\eta)u^2+(1+\eta^{-1})v^2\) and \((2a-b)^2\le5(a^2+b^2)\),
\[
\mathcal E(X)\le10(1+\eta)\sum_{i\le X}\tau_i^2+(1+\eta^{-1})H^2S(X).
\]
Take \(\eta=X^{-1/4}\). For the second inequality, use \(\sum\tau_i^2\le\max|\tau_i|\cdot\sum|\tau_i|\) and (2.1). ∎

**Paper proof (consequences).**

- (a) An eventual exact surrogate, with \(T_s=2\) for all large \(s\), is impossible whenever \(S(n)=O(\sqrt n)\).
- (b) If \(\max_{i\le X}T_i\le BX^{1/4}\) on those cuts, then \(G(X)\ge(87/(2000B)-o(1))X^{3/4}\).

Both are lower bounds on irregularity. Neither bounds \(G\) from above, so Theorem D does not advance the contradiction. It does locate the obstruction. Each deep cut is a deficit of two pairs, which is paid by carry spikes of height \(\gtrsim X/G\), and the walls allow spikes up to \(S(i)\asymp\sqrt i\).

The tempting third consequence, \(G\gtrsim\sqrt X\) from \(T_i<S(i)\), is false as derived: \(\sqrt X\cdot O(X^{3/5})\) already exceeds \(X\).

**Finite certificate.** The column form \(\sum_{s\ge1}(r_s-2)^2\rho^{2s}\ge(F(\rho^2)-1-\log(2/(1-\rho)))^2\) is checked exactly at \(\rho=1-2^{-k}\), using \(\log2<7/10\) from the series, in two cases:

- \(k=5,6,7\) on the 192-bit literal prefixes, with ratios at least 27;
- \(k=6,7,8\) on the thin basis \((A\cup2A)\setminus\{0\}\) through 4096, where \(A\) is the set of sums of distinct powers of 4, with ratios at least 5.

## 6. Falsification

- **Full recurrence with overlapping old squares (Finite certificate).** The unconditional finite inequalities (A1)–(A5), identity (3.1), the window brackets of §4, and successor clipping hold at every cut of both literal roots through 16,384 (Theorems B and C are asymptotic statements under the contrary envelope (1), which is not met at \(N=16{,}384\) where \(S\) is 8,155 and 8,175 against \(\sqrt{8/\pi}\cdot 128<205\)). The checks use:
  - the recurrence and the independent old-square update \(J_i-D_i=2^iT_i\);
  - the parity rule and the coefficients of \(f^2-Hf+C=(2x-1)T(x)\);
  - the actual successor beyond each horizon, with the long cutoff applied after clipping.

  They are consistency checks in the dense regime only.
- **BA-285 and BA-289 (Finite certificate; Paper proof of absorption).** The four Phase 62 control prefixes leave the walls at these cuts:

  | Control | 2 − √2 | 2 − φ |
  |---|---|---|
  | BA-285 | cut 3, T = 2 | cut 1, T = 1 |
  | BA-289 | cut 10, T = −4 | cut 8, T = 5 |

  All \(2^8\) continuations stay outside. An exit is absorbing: \(T\le-H\) persists, and \(T\ge\max(1,S)\) persists because \(r\le S\). Theorems A–D assume the walls at every cut through \(N+2\), so these adversaries lie outside their scope. BA-289 has \(G\ge(1/256-o(1))N^{3/4}\) while passing local carry checks, in line with §3.3: local checks do not exclude the surrogate.
- **BA-296 (Finite certificate).** Through \(32^4\) the clustered support has:
  - \(Z_0=1{,}006{,}970\), \(P-2N=-162{,}198\) and 994,327 holes of width 32;
  - wall exits at cut 4 for 2 − √2 and at cut 1 for 2 − φ;
  - on the first 4096 cuts, \(G\le1\) but 2900 holes of width 32.

  So the converse \(H_N\le G\) of Phase 64 (3) fails without the walls, which are essential to Theorems A and C.
- **BA-300.** It concerns the ordinary orientation (§3.4). No conflict arises.
- **Thin basis (Finite certificate).** Through 4096 it has \(Z_0=1\) but \(P-2N=6661\). Thin supports avoid empty columns only above the critical pair mass. Under (1), \(P\le2N+O(N^{3/5})\), and A6 forces \(\gg N^{3/4}\) empty columns for the literal roots.

## 7. Scope

- **External input.** Ridout's theorem enters only Phase 64 §5, which upgrades the demand to \((2-o(1))W\). Under it, the left constant of Theorem B becomes 2 and Route 1's threshold becomes \(\lambda<2/27\). Nothing here uses it.
- A contradiction for fixed \((K,D)\) refutes (1) only for that pair. Refuting every pair yields unbounded positive overshoots of \(S(n)-\sqrt{8n/\pi}\) in units of \(n^{1/10}\), not \(n^{1/4}\).
- GF-548's conjugate companion bounds the binary zeros of 2 − √2 and 2 − φ, which are the ones of √2 and φ. It says nothing about the ones of 2 − √2 and 2 − φ counted here by \(S(n)\), which are the zeros of √2 and φ.
- The finite digit statistics above are finite measurements only. BC-01 and BC-04 remain Open.

## 8. First unproved line

**Open, 2 − √2.** Under (1) with \((H,C)=(4,2)\), prove \(G_{\rm long}(N)\le(1/27-\delta)N^{3/4}\) for a fixed \(\delta>0\) on unboundedly many even \(N\). By Theorem A, \(G(N)-S(N)\le Z_0(N)\le 2G(N)+O(N^{3/5})\) under (1); in particular, \(Z_0(N)\le(1/27-\delta)N^{3/4}-S(N)\) is a sufficient form of the open line (since \(G_{\rm long}\le G\le Z_0+S\)). (Minor findings M1–M2 and Nits N1–N3 from `r1-q1-reflected-quad-review-grok.md` have been incorporated into this note without altering the verified script.)

In Diophantine form (Phase 64 §4), the total clipped weight of the exact balances \(W_p(q)=D_p\) must be at most \((1/27-\delta)N^{3/4}\); these balances are the passes with \(T_{R-3}=0\). Route 1's line \(\mathcal A\le N^{3/4}/41\) and Route 2's line (4.1) each imply this line (Theorems B, C). Each is implied only by a bound on \(G\).

**Open, 2 − φ.** The same line with \((H,C)=(3,1)\).

## 9. Finite certificate

The [exact script](../../scripts/phase65_w1_q1_reflected_quad_opus.py) uses only stdlib int and Fraction arithmetic. Its embedded AST audit rejects:

- float and complex literals and constructors;
- `ast.Div`, `assert` and negative literal powers;
- imports outside a fixed list.

The audit rejects all 13 specimens. Run from the repository root:

~~~sh
python -I -B scripts/phase65_w1_q1_reflected_quad_opus.py
python -I -B -O scripts/phase65_w1_q1_reflected_quad_opus.py
~~~

Windows Python 3.13.13 and Hail Python 3.14.4 over SSH, with identical source bytes run by path, each ran both modes. Every run exited 0 with empty stderr and byte-identical stdout, in about 8 s.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Script | 20873 | dce1b1ed1232d63247de13c8745a2a6181b3b182b29356e14df1089e63152d18 |
| Each stdout | 1857 | 80fe3ecc8179eb2c215f5b1e2e016aa93583589cca7df0b33875502afc66d71a |

| Object | Measured lines |
|---|---|
| 2 − √2 through 16,384 | S = 8155, G = 1, Z₀ = 4, X₂ = 16380, max T = 4142, zero carries {1, 4, 6, 9, 10}, pass (1, 4, 1) |
| 2 − φ through 16,384 | S = 8175, G = 1, Z₀ = 8, X₂ = 16370, max T = 4135, zero carries {5, 12, 21}, pass (3, 8, 5) |
| Surrogate, h = 64 | √2: (2, 64, 64); φ: (0, 78, 76) and (2, 74, 76) |
| Clustered support, 32⁴ | 1,634 bits, Z₀ = 1,006,970, 994,327 holes of width 32, wall exits at cuts 4 and 1 |
| Phase 62 controls | BA-289 exits (10, −4) and (8, 5); BA-285 exits (3, 2) and (1, 1); 256 continuations each |

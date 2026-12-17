# Phase 65 R1-Q1 referee report

**Verdict — Accept with minor fixes.** Critical 0 · Major 0 · Minor 2 · Nit 3.

Theorems A–D survive hostile checking, for \(2-\sqrt2\) and for \(2-\varphi\) separately. Both route targets remain payments of the deep weight \(G\). The inherited ceiling \(3N+3\) is a correct place to apply the carry bound; every clipped column is already at most \(2N+3\).

**Cross-provider AI review is internal review and is not independent human peer review.** It changes no benchmark status.

Referee R1-Q1-ReflectedQuad-Grok. Under review: [Wave I note](w1-q1-reflected-quad-opus.md) and [verifier](../../scripts/phase65_w1_q1_reflected_quad_opus.py), working tree of `research/phase-65-classical-repetitions` at base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Both audited files are untracked. The cited Lean statements were compared with `NormalityChecker/Phase63QuadraticOvershoot.lean` and `NormalityChecker/Phase57QuadraticFamily.lean`. This review did not rebuild the kernel.

## Findings and fixes

| ID | Severity | Finding and exact fix |
|---|---|---|
| M1 | Minor | §8 calls \(G_{\rm long}(N)\le(1/27-\delta)N^{3/4}\) equivalent to \(Z_0(N)\le(1/27-\delta)N^{3/4}-S(N)\). The second bound implies the first, because \(G\le Z_0+S\). The converse is false on the strength of Theorem A: under (1), \(Z_0\le 2G_{\rm long}+O(N^{3/5})\). Replace the sentence with that two-sided comparison, and say the displayed \(Z_0\) bound is a sufficient form of the open line. [§8](w1-q1-reflected-quad-opus.md#8-first-unproved-line) |
| M2 | Minor | §6 says every inequality of Theorems A–C holds at every cut through 16,384. (A1)–(A5), (3.1), the window brackets and successor clipping do. Theorems B and C are asymptotic statements under (1). At \(N=16384\), \(S\) is 8155 and 8175, while \(\sqrt{8/\pi}\cdot 128<205\). Name the unconditional checks, and keep B and C under (1) for large even \(N\). [§6](w1-q1-reflected-quad-opus.md#6-falsification) |
| N1 | Nit | The clipped horizon \(3N+3\) is sufficient and one step past the product \(R\le 2p+2\), \(k\le N\). Those extremes are not simultaneous: \(q\ge p\) forces every charged column to be at most \(2N+3\). On both roots through 16,384, with bits continued to \(2N+2\), every successor satisfies \(R\le 2p+2\), and the column cap obtained by taking \(q=p\) is 16,391 and 16,386. Record \(2N+3\). The published bound may keep \(G(3N+3)\) and \(3^{3/4}\); replacing them by \(G(2N+3)\) and \(2^{3/4}\) is optional. [Theorem B](w1-q1-reflected-quad-opus.md#32-theorem-b-the-localized-demand-is-two-sided-comparable-with-g) |
| N2 | Nit | The opening of §3.3 says the unmodified profile passes every exact local constraint. Walls, the mod-4 count, the prefix-norm gap bound and the pass identity do, the last exactly for \(\sqrt2\). Parity fails on an occupied diagonal until a correction of \(\pm 1\), and odd \(H\) needs one corrected pass column. Both repairs cost \(O(S(N))\). Say that the repaired profile meets the local constraints. [§3.3](w1-q1-reflected-quad-opus.md#33-the-surrogate-passes-every-exact-local-test) |
| N3 | Nit | The status table attributes Theorems A–D uniformly to kernel-verified inputs. A–C are paper proofs from those inputs. Theorem D also uses the paper-proof cofinality \(\mathcal E(X)\ge 87X/50\) from GF-539. Name that input in the table. The section label in §5 is already right. [§0](w1-q1-reflected-quad-opus.md#0-status-by-root) |

## Theorem A

Fix either literal root, \(T_0=-C\) and \(T_i=2T_{i-1}-r_i+Ha_i\). For \(M=N+1\),

\[
\sum_{i<M} T_i = P(M)-HS(M)+C+T_M.
\]

Summing the recurrence from 1 to \(M\) and using \(a_0=r_0=0\) gives this for every 0/1 word. The same summation is the coefficient form \(r_s-2=2\tau_{s-1}-\tau_s+Ha_s\).

`regular` puts a non-trouble cut at \(T_i=0\) and deep, or at \(T_i\ge 2\). A trouble cut has \(T_i\ge 1-H\), so \((2-T_i)_+\le H+1\). A non-trouble deep cut contributes 2. Hence

\[
\sum_{i\le N}(2-T_i)_+\le 2G(N)+(H+1)\theta(M).
\]

`trouble_sum` gives \(\theta(M)\le 4S(N)+3\). With \(\sum(T-2)_+=\sum(T-2)+\sum(2-T)_+\) and the strict wall \(T_M\le S(M)-1\),

\[
\sum_{i\le N}(T_i-2)_+\le\bigl(P(M)-2M\bigr)+C+2G(N)+(H+1)\theta(M)-(H-1)S(M).
\]

The dropped \(-1\) is legal. Lean's wall \(T_M\le S(M)+2\) replaces \(C\) by \(C+2\), as the note says. Under (1) both versions give \(\sum|T_i-2|\le 4G(N)+\varepsilon(N+1)+O(\sqrt N)\).

Empty columns. Inside a maximal deep run \([x,y]\), each \(s\in(x,y]\) has \(T_{s-1}=T_s=a_s=0\), so \(r_s=0\). A run of length \(L\) therefore contributes at least \(L-1\) zeros. `deep_iff_pass` makes the deep cuts of one occupied predecessor a single interval, so the number of runs is at most \(S(N)\). Thus \(G(N)-S(N)\le Z_0(N)\).

For the matching upper bound, charge 2 for each empty column \(s\le N\):

- non-trouble and \(T_s=0\): the cut is deep, and \(2G\) pays;
- \(s\) trouble, or \(T_{s-1}=1\): each trouble index has at most these two roles, and \(4\theta\) pays;
- otherwise \(a_s=0\) and \(T_{s-1}\ge 2\), so \(T_s=2T_{s-1}\) and \(T_s-2\ge 2\), which the positive part pays.

This is \(2Z_0\le 2G+4\theta+\sum(T-2)_+\). Substituting the positive-part bound yields \(Z_0\le 2G+\tfrac12\varepsilon(N+1)+O(\sqrt N)\). Under (1), \(\varepsilon(N)=O(N^{3/5})\), so

\[
G(N)-S(N)\le Z_0(N)\le 2G(N)+O(N^{3/5}).
\]

Non-two columns. If \(s\) or \(s-1\) is trouble, \(2\theta\) pays. A remaining non-two column is deep, and \(G\) pays, or it has \(T_s\ge 2\) and \(T_{s-1}\ge 2\). Then either \(T_{s-1}\ge 3\), or \(T_{s-1}=2<3\le T_s\). At most two such columns charge a single index \(i\), and \(2(T_i-2)_+\) pays for both. Hence \(X_2(N)\le G+2\theta+2\sum(T-2)_+\). Inserting the positive-part bound produces the coefficient 5:

\[
X_2(N)\le 5G(N)+2\varepsilon(N+1)+O(\sqrt N)=5G(N)+O(N^{3/5}).
\]

The sketch in the note names the right trichotomy. The factor 5 is the deep term plus twice the \(2G\) inside the positive part.

Corollary A6 follows from `reflected_long_eventually` at even arguments: \(G_{\rm long}(N)>N^{3/4}/27\) and \(Z_0\ge G_{\rm long}-S\). The converse in A6 is one-directional and is correctly stated. Short passes contribute at most \((S(N)+1)N^{1/10}/100=O(N^{3/5})\) under (1), by the comparison behind `gap_short`. Therefore

\[
G_{\rm long}(N)-S(N)\le Z_0(N)\le 2G_{\rm long}(N)+O(N^{3/5}).
\]

That is the comparison M1 asks to print. An upper bound on \(Z_0\) at height \((1/27-\delta)N^{3/4}-S(N)\) implies the open line. The open line implies an upper bound of twice that height, up to \(O(N^{3/5})\).

The Abel step (1.1) matches `pairMass_le_abel_envelope`: the uniform allowance \(D_N=KN^{1/10}+D+\max_{n<n_0}S(n)\) produces \(\varepsilon(N)\le 2cKN^{3/5}+O(\sqrt N)\).

## Theorem B and the horizon

The lower bound is Phase 64's pass packing. In a component of length \(L\), the first clipped weight is at most \(L\) and the later weights, each at most half their preceding gap, total at most \(L/2\). So the component length is at least two thirds of its weight, and \(\mathcal A\ge(2/3-o(1))G_{\rm long}\) under (1) once \(G_{\rm long}>N^{3/4}/27\). The error \(\sqrt{S(M_0)G_{\rm long}}+S(M_0)\log N\) is \(O(N^{5/8})\), which is \(o(N^{3/4})\). The sharpness identity \(2(2^m+w_m)=3\cdot 2^m-2\) is the length constraint in the script and is sharp for lengths alone.

The upper bound is where the horizon matters. Old pairs are among all pairs, the pieces are disjoint, and \(J\le V\le W\le G(N)\), so

\[
\mathcal A\le 2J+\sum_{s\le M_0}(r_s-2)_+.
\]

`reflected_carry_bound` at an index that covers every charged column, together with `reflected_walls` at that index and (1.1), contributes \(4G(M_0)+O(N^{3/5})\).

The charged columns lie in intervals \((R,R+k]\) for clipped passes with predecessor \(p\le N\). The prefix norm gives \(R\le 2p+2\): \(D_R\ge 1\) and \(F(A_R/2^R)<H\cdot 2^{1-B}\) give \(B<2R+1+\log_2 H\), hence \(B\le 2R+2\) for \(H\le 4\). Also \(q\ge p\), so

\[
k\le N-p+1,\qquad R+k\le N+p+3\le 2N+3.
\]

Equality in this estimate is available when \(p=N\), \(R=2N+2\) and \(q=p\): then \(k=1\) and the column is \(2N+3\). `columnExcess` at \(2N+3\) includes that column. Applying the carry bound at \(3N+3\) also includes it, and \(G(2N+3)\le G(3N+3)\), so

\[
\mathcal A\le 2G(N)+4G(3N+3)+O(N^{3/5})
\]

is true. Clipping and a successor past \(N\) force a horizon past \(N\). They do not force the constant 3. On both literal roots, bits through \(2N+2\) give \(\max(R-2p)=2\), and the column cap with the underestimate \(q=p\) is 16,391 for \(2-\sqrt2\) and 16,386 for \(2-\varphi\).

Consequence (i) is the arithmetic \(3/(2\cdot 41)=3/82<1/27\). The Route 1 target \(\mathcal A\le N^{3/4}/41\) already implies \(G_{\rm long}\le(3/82+o(1))N^{3/4}\), which is \((81/82)\) of the kernel threshold. Consequence (ii) is \(2+4\cdot 3^{3/4}<12\), since \((5/2)^4=625/16>27\). With the sharp horizon the same argument gives \(2+4\cdot 2^{3/4}\), which is smaller and still under 12.

Ridout is not used. Phase 64 §5 would replace \(2/3\) by \(2-o(1)\) and the Route 1 threshold \(1/41\) by any \(\lambda<2/27\). The note's §7 says this and labels Ridout as external input.

## Surrogate

Write \(c_j=2-2a_j\). Then \(\sum_{j\le h}c_j=2h-2S(h)\), so the profile meets the main term of Phase 64 (7) with zero excess over that term.

- Walls. \(T=2\) lies in \((-H,S)\) once \(S\ge 3\).
- Mod 4. An ordered column is twice the number of unordered off-diagonal pairs, plus the diagonal indicator. The unordered count is free mod 2, so mod 4 adds nothing beyond parity.
- Prefix norm. Along a zero run, \(D_{x+j}=4^j D_x\). This is the source of \(B\le 2R+2\) and of the pass identity. It does not add a separate restriction on a band profile.
- Pass identity. With \(T_{R-3}=T_{R-2}=T_{R-1}=0\), \(r_{R-2}=r_{R-1}=0\), \(r_R=2\) and \(T_{R+h}=2\),

\[
U_h=2+\sum_{j=1}^h(2-2a_j)2^{-j}=H-2z_h-2^{1-h}.
\]

For \(H-2z=\sqrt\Delta\) and \(0<\{2^h z\}<1\), this is exactly \(U_h<\sqrt\Delta\le U_h+2^{1-h}\). For \(\sqrt2\), \(H-2=2\) is even, so the identity holds with the unmodified profile from \(j=1\). The independent check at \(h=64\) returns \((r_R,\text{old total},2h-2S(h))=(2,64,64)\) and a positive bracket.
- Parity, and \(\varphi\). The unmodified full column equals 2, hence is even. An occupied diagonal requires an odd column. One step of \(\pm 1\), repaired at the next column, restores parity. For \(\varphi\), \(H-2=1\) is odd, so a diagonal-free pass column has \(r_R\in\{0,2\}\) and \(T_R\in\{3,1\}\). The next full column in \(\{4,0\}\) returns \(T\) to 2 and moves the old total by \(\pm 2\). The same one-column repair applies to a one-bit with \(T_{R-1}=2\), where the two-world asks for \(r_R=H+2=5\). The check at \(h=64\) returns \((0,78,76)\) and \((2,74,76)\). Each diagonal and each odd-\(H\) endpoint costs \(O(1)\), and the total is \(O(S(N))\).

Under (1) that cost is \(O(\sqrt N)=o(G_{\rm long})\). No local constraint in the note's list excludes the repaired profile on the band union. Theorem D excludes the global constant carry \(T\equiv 2\). Carry spikes off the bands, whose total length is at most \(G\), can hold the energy. That separation is correct.

## Theorem C

Let \(L=\lfloor N^{1/4}/512\rfloor\). Then \(16L/N^{1/4}=(1/32)\cdot(512L/N^{1/4})\) and the second factor tends to 1 from below. Phase 64 (2) and \(c<8/5\), which is \(\pi>25/8\), give \(LS(N)\le(1/320+o(1))N^{3/4}\). Combined with \(G_{\rm long}>N^{3/4}/27\),

\[
16L^4\bigl(G_{\rm long}-LS(N)\bigr)\ge\Bigl(\frac{293}{276480}-o(1)\Bigr)NL^3.
\]

The constant identity is \((1/27-1/320)/32=293/276480\), since \(1/27-1/320=293/8640\) and \(32\cdot 8640=276480\). Also \(293/8640<1/27\) and \(1/1024=270/276480<293/276480\).

The middle comparison uses \(G_{\rm long}-LS\le H_N^*\) and \(M\ge 16L^4 H_N\). For the right comparison, Phase 64 (5) and \(G>N^{3/4}/27\) make the fourth-moment errors \(o(LG^{1/4})\): \(\sum E_t^4\le 27L^3\sum E_t=O(L^4\sqrt N)\) when \(0\le E_t\le 3L\), and the pure edge contribution is \(O(N\log^4 N)\). Both are \(o(NL^3)\). Minkowski's inequality absorbs the cross terms. The zero-carry comparison \(L^4 B_L\le\sum D_t^4\le L^4 G\) is the standard window count: each deep cut meets at most \(L\) windows, \(D_t\le L\), and each pass of clipped length \(k\) contains at least \((k-L)_+\) windows with \(D_t=L\). Also \((k-L)_+\ge k-L\), so \(B_L\ge G_{\rm long}-LS(N)\).

Thus (4.1) implies \(G_{\rm long}\le(1/27-32\delta+o(1))N^{3/4}\), which already meets the kernel threshold. Conversely, \(G\le(293/8640-\delta')N^{3/4}\) implies (4.1) for large \(N\). Route 2 pays for a bound on \(G\) at least as strong as the contradiction it is meant to reach.

At the certified cuts the prescribed \(L\) is 0, so the sandwich is the identity \(0=0\). The positive widths in the script are diagnostics. They match Phase 64: holes 4, 1, 0, 0 and 8, 4, 0, 0.

## Theorem D

GF-539, from Phase 62 W1 §2, gives \(\limsup\mathcal E(X)/X\ge 7/4\) for every 0/1 support with \(S(n)=O(\sqrt n)\), by centering the \(0/1\) Parseval bound at 2. Since \(87/50<7/4\), the cuts \(\mathcal E(X)\ge 87X/50\) are unbounded. Envelope (1) supplies \(S(n)=O(\sqrt n)\).

From (1.2), \((2a-b)^2=5(a^2+b^2)-(a+2b)^2\) and \((u+v)^2\le(1+\eta)u^2+(1+\eta^{-1})v^2\). Summing \(s=1\) to \(X\) counts each interior \(\tau_i^2\) twice, so

\[
\mathcal E(X)\le 10(1+\eta)\sum_{i\le X}\tau_i^2+(1+\eta^{-1})H^2 S(X).
\]

The choice \(\eta=X^{-1/4}\) makes the digit term \(O(X^{3/4})=o(X)\). Dividing by \(10(1+o(1))\) gives

\[
\sum_{i\le X}(T_i-2)^2\ge\Bigl(\frac{87}{500}-o(1)\Bigr)X.
\]

The factor \(87/500=(87/50)/10\) is exact. For the spike form, \(T_i> -H\) gives \(|T_i-2|\le\max(\max T_i-2,\ H+1)\). Under (1), (A1) gives \(\sum_{i<M}T_i=2M+O(M^{3/5})\), so \(\max T_i\ge 2\) for large \(X\), and \(\max|T_i-2|\le\max T_i+H\). With (2.1),

\[
\bigl(\max_{i\le X}T_i+H\bigr)\bigl(4G(X)+O(X^{3/5})\bigr)\ge\Bigl(\frac{87}{500}-o(1)\Bigr)X.
\]

If the maximum carry is at most \(BX^{1/4}\), the error \(X^{1/4}\cdot O(X^{3/5})=O(X^{17/20})\) is \(o(X)\), and \(G(X)\ge(87/(2000B)-o(1))X^{3/4}\). Both consequences are lower bounds on irregularity. The wall \(T_i<S(i)\) does not yield \(G\gg\sqrt X\): \(\sqrt X\cdot O(X^{3/5})=O(X^{11/10})\) already exceeds \(X\).

## Evidence, exponents and GF-548

The kernel quotations match the source. `reflected_walls` gives \(-H<T_n\) and \(T_n\le S(n)+2\). The strict upper wall is a separate paper proof, and (A3) says so. `regular`, `trouble_sum`, `deep_iff_pass`, `reflected_carry_bound`, `reflected_long_eventually` and `pairMass_le_abel_envelope` are used for the statements actually proved in those declarations. The three private lemmas are marked private. `reflected_long_eventually` is an eventual statement at even arguments \(2X\), for each fixed \(K,D\ge 0\).

Ridout stays in §7 as external input and is not an ingredient of A–D. Refuting (1) for every fixed pair \((K,D)\) produces arbitrarily large positive values of

\[
\frac{S(n)-c\sqrt n}{n^{1/10}}.
\]

It does not produce a positive multiple of \(n^{1/4}\).

GF-548's conjugate companion is the binary-zero overshoot of the smaller root of \(X^2-HX+C\). Those roots are \(2-\sqrt2\) and \(2-\varphi\). Their zeros are the ones of \(\sqrt2\) and of \(\varphi\), because \(z+\{ \sqrt2\}=1\) and \((2-\varphi)+\{\varphi\}=1\). The count \(S(n)\) in this note is the ones of \(z\), hence the zeros of \(\sqrt2\) and of \(\varphi\). GF-548 does not bound that count. The note's §7 says this.

Finite digit counts are labeled as finite measurements. BC-01 and BC-04 stay Open. The heuristic Abel-profile sentence in §3.1 is marked open. No benchmark row is changed.

## Replay receipt

The independent bit rule was \(\lfloor 2^i z\rfloor=H\cdot 2^{i-1}-\lfloor 2^{i-1}\sqrt\Delta\rfloor-1\), and ordered pairs were counted by enumerating the support. Through 16,384 that computation reproduces the verifier on both roots: the carry sum, the generating-function coefficients, the strict walls and column parity have no failures. The common values are \(S=8155\) and \(8175\), \(G=1\), \(Z_0=4\) and \(8\), \(X_2=16380\) and \(16370\), \(\max T=4142\) and \(4135\), zero carries \(\{1,4,6,9,10\}\) and \(\{5,12,21\}\), and \(P-2n=33404128\) and \(33903460\). The surrogate triples at \(h=64\) are \((2,64,64)\), \((0,78,76)\) and \((2,74,76)\), with the irrationality bracket true.

An independent `ast` walk of the verifier found zero `ast.Div`, zero `ast.Assert`, and zero float or complex literals, names, attributes or constructor calls. The script's own audit rejects all 13 specimens. Checks go through `ArithmeticError`, so `-O` does not remove them.

Windows CPython 3.13.13 and Hail CPython 3.14.4 each ran `python -I -B` and `python -I -B -O` on the same script bytes. All four runs exited 0 with empty stderr. Stdout was byte-identical across modes and hosts: **1857 bytes, 33 LF, 0 CR**, SHA-256 `80fe3ecc8179eb2c215f5b1e2e016aa93583589cca7df0b33875502afc66d71a`. The script and the note were hashed before and after; both were unchanged. The printed rows match §9, including the cluster values \(Z_0=1006970\), \(P-2N=-162198\), 994327 holes of width 32, wall exits at cuts 4 and 1, and 2900 holes of width 32 on the first 4096 cuts.

| Input, checked byte-for-byte before and after | Bytes | CR | SHA-256 |
|---|---:|---:|---|
| `w1-q1-reflected-quad-opus.md` | 24,451 | 0 | `d9acf38f313c7a3327b2f20706c1b2872ebaddbabf134af058fb9a38162eeb51` |
| `phase65_w1_q1_reflected_quad_opus.py` | 20,873 | 0 | `dce1b1ed1232d63247de13c8745a2a6181b3b182b29356e14df1089e63152d18` |

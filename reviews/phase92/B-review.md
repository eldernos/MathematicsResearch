# Phase 92 Package B referee report

**REVISE** · **1 Blocker · 3 Major · 3 Minor**

Reviewed the clean base `c57d250c14b3ebee286ba559a411208ea13cb91f` against the Phase 92 dispatch §B. Locations below are relative to `notes/phase92/Partners/`. I read the repository instructions, the brief for B, all six package files and the relevant Phase 91 arguments. This is an independent automated adversarial review. Cross-model review is not independent human peer review. No external contact was made. Current upstream versions and priority, including the outstanding reflected-words comparison in Controls §4.1, remain unverified.

The main claim is uniform exponential concentration at every fixed width and tolerance for the two remaining rows, jointly and against the observed sampled row, for every prescribed state and every two-sided conditional bit law bounded below by a fixed positive α. The claimed scope includes all three sampling directions for 3 and 5, all distinct odd integer multipliers of absolute value at least three, and a restricted slope cylinder for equal multipliers. **The proof is incomplete.** A finite estimate used to prove it is false even for the default pair and a mixed character. This does not refute the limiting product law. The classification and editing claims also need the corrections below.

## Blocker

### B1. A conditional character estimate cannot be multiplied here

**Failed** at README Lemma 2.4, lines 250–259, specifically line 253. Write $Z_s$ for the character of the current exponent pair and $D_s$ for its next three-step character increment. The estimate gives $|g_s|\le\rho$ for $g_s=\mathbb E(D_s\mid\mathcal F_s)$. The tower property gives

```math
|\mathbb E Z_{s+1}|=|\mathbb E[Z_s g_s]|\le \rho .
```

There is no factor $|\mathbb E Z_s|$ on the right. The phase of $g_s$ can depend on the past, including $Z_s$. Conditioning once more leaves that factor inside the expectation. Neither causal invertibility nor the two-sided bit bound makes it constant.

**Counterexample within the stated hypotheses.** Use the default pair, $r=4$, $M=4$, frequency $(1,1)$, cut zero, $m=256$, $N=769>3m$. Start with the fair law $P$ on the sampled word, for example $R=B$. Define

```math
Z=i^{J_{768,1}+J_{768,2}} .
```

This is the endpoint character on line 253, outside $\{0,2\}^2$. Choose $G$ from the real and imaginary parts of $Z$ with the larger second moment under $P$, reversing its sign if necessary so that $\mathbb E_P G\ge0$. Then $|G|\le1$ and $\mathbb E_P G^2\ge1/2$. On the same words give each fair mass the weight $2+G$ and normalize to a law $Q$. Every pair of words differing at one bit has weights in $[1,3]$, so **both** bit values conditional on **all** other bits have probability at least $1/4$. The incoming state is fixed. Yet

```math
|\mathbb E_Q Z|\ge\mathbb E_Q G
=\frac{2\mathbb E_P G+\mathbb E_P G^2}{2+\mathbb E_P G}
\ge\frac16,\qquad
\rho_{4,1/4}^{256}
=\left(1-\frac{1-1/\sqrt2}{32}\right)^{256}
<(127/128)^{256}<\frac16 .
```

The last inequality also checks by integer comparison $6\cdot127^{256}<128^{256}$. The same construction works on either sampled parity row by computing $Z$ through the causal inverse. It attacks the endpoint estimate. It does not imply a surviving bias at a uniform random cut.

**Impact.** The claimed cut-average estimate, Fourier vanishing, atom cap and joint entropy lower bound lose their proof. This affects Theorems 2.1 and 3.2, Corollary 2.7, the positive entries of Tiers I and II, LP termination, and both editors' uniform asymptotic guarantees, including the sublinear decoding overhead. The proof also gives no separate replacement for fair or independent inputs. A sufficient missing step is $H(U_{r,1},U_{r,2})\ge2r-o(r)$ in every admitted stationary cut limit. Exact Fourier vanishing would be stronger than needed. Until that step or a different proof is supplied, label the dependent conclusions **Conditional** and the missing estimate **Open**.

## Major

### M1. Tier IV conflates a slope cylinder with reachable states

**Failed** in Controls §2 Tier IV and §4.2(1). For $m_1=1,m_2=11$ both slope cosets are $H=\overline{\langle3\rangle}$. README line 374 defines the larger invariant cylinder with arbitrary intercepts and slopes in $H$. Its intersection with the diagonal is exactly $\{(C,M,C,M):M\in H\}$, strictly smaller than the full diagonal since $5\notin H$. A diagonal state there disproves uniformity on the cylinder. Membership in this cylinder gives no proof of approximation by actual joint trajectories from $(0,1,0,11)$.

The visits modulo 16 and 32 are genuine. The latter forces five equal output bits for every continuation, ruling out the width-one off-diagonal test at tolerance $1/5$ on that length. But Editing §2.2 defines $\mathrm{Cert}_{\mathrm{joint}}(M,5)$ only for $M\ge25$. Five equal sites do not control a longer average. No argument gives visits at arbitrarily high precision, failure of uniformity on the actual reachable set, or failure of every long tile there. Keep those questions open along with the fixed-start almost-sure law. The four examples do not exhaust same-coset pairs.

### M2. The complementation criterion has the wrong offset sign

**Failed** in Controls Proposition 1.2, line 39. Its last proof equation at line 49 gives $c_{0,2}=c_2+\lambda c_{0,1}=\lambda(c_{0,1}-c_1)$, since $c_2=-\lambda c_1$. The displayed plus sign even excludes the verifier's true example $(1,-1,0,1),(1,1,1,1)$. Following the stated sign instead gives offset $-1$ in the second map. On zero input its parity starts 10 instead of 11. The deduction $a_1=a_2=1$ survives and suffices for Lemma 3.1.

### M3. Sufficient decoder data are established, necessity is not

**Failed** for the necessity language in Editing lines 20–22 and 66–71. The six bad-parameter trials in verify.py lines 746–757 perturb one offset by one and accept either rejection or a mismatch. A rejected guess can eliminate a candidate. A wrong decoded string need not encode back to that observation. Neither establishes ambiguity among valid encodings. To claim impossibility for a stated observation horizon, exhibit two valid encodings with identical available information and different required outputs at that horizon, with quantifiers matching the proposed deadline.

Moreover, odd-unit scaled quadruples have identical parity maps, so a distinct quadruple need not change any prefix. The forced scheme also uses the same startup for $P=0,1$. Retain the two sufficient parameter lists and describe the negative tests as tests of a particular decoder with incorrect inputs. Distinguish unconstrained inversion of a parity row from inference on the image of the encoder.

## Minor

1. **Tier III count.** Controls line 70 gives 3,108/8,192 by step 13. Both direct iteration and an independent branching carry calculation give **3,012/8,192** equal full states. Equality persists, so equality at step 13 also counts equality by then. Intercept equality alone gives 3,017. The 351/1,024 fixture at step 10 and the cylinder $X=8z+4$ are correct. Both third iterates there equal $3z+2$, giving failure with probability at least $\alpha^3$.
2. **Sampled-row scope.** Explicitly take $R=B$ for the named parity-pair lag and additive conclusions in README line 331. In general only the remaining rows are asserted fair. With sampled $E^{(3)}$ i.i.d. Bernoulli $1/3$, the test consisting of that bit alone is biased. Likewise base-8 normality in the Controls Tier I table requires a normal sampled row. For independent-bit specializations involving a random state, impose the bit law conditional on the state or assume independence from it.
3. **Verifier comment.** Line 278 says 64 anti-diagonal states modulo 16. There are $16\cdot8=128$, as correctly enforced by lines 291–292 and reported in the fixture.

## Proof obligations that survive

- **Passed for cuts, flips and masks.** Substituting the common low bit and twice the tail gives the two separate carry recurrences and preserves odd slopes. The two odd counts may differ. Both intercepts are fixed given the triple and slopes, leaving at most $2r-2$ bits. A first-bit flip changes the ordinary word by an odd residue in every direction, by the parity of the inverse sum. Dividing both inverse differences by that same unit recovers both slopes. This recovers existing uncertainty without creating any. The mixed counts are $(2^\ell-1)^2$ and $2^\ell(2^\ell-1)^2$ with the sampled mask. Marginal entropy estimates cannot be added without controlling conditional mutual information.
- **Passed through the one-block estimate.** For $r\ge4$ the orders of 3 and 5 are each $M=2^{r-2}$. Their generated residues modulo 8 are respectively $\{1,3\}$ and $\{1,5\}$, both excluding $-1$. The convergent initial slopes fix the two cosets at each precision. Each exponent parametrizes its own coset injectively. No additional sign variable is summed. If $kD=0\bmod M$, multiplication by the adjugate gives $(\det D)k=0$, hence $2k=0$ for the certified determinants. If only these four frequencies survived, inversion would indeed give $4/M^2=2^{-(2r-6)}$. Each witness triple can be selected from the past state. The next three sampled bits biject onto the next three ordinary bits given that past, and sequential conditioning gives each word mass at least $\alpha^3$. Pairing two such masses gives exactly the stated cosine bound. The failure occurs after that step.
- **Passed for descent and the algebraic controls, subject to M2.** Sibling differences are nonzero and parallel to $(1,\pm1)$. Midpoints translate a containing line to the previous level, forcing one direction at every depth. Thus infinite collinearity forces identical or complementary rows on every input. The inverse sums at the streams $0^\infty,10^\infty,110^\infty$ force equal multipliers and common unit scaling for identity. Complementation forces both multipliers to be 1. The affine conjugacy coefficient comparison is valid. The parity conjugacy preserves first disagreement, so an affine restriction on a cylinder must have unit slope. Cutting off the fixed prefix would give identical suffix maps, impossible for 3 and 5.
- **Passed for the finite determinant reduction in §3.** Nested clopen sets and compactness give one finite depth for each fixed distinct pair, including opposite signs. Equality of squares at any precision, even exactly for $3,-3$, does not imply equality of multipliers. For $h_j=v_2(a_j^2-1)$, squaring gives order $M_j=2^{r-h_j+1}$ in the stated large-$r$ range. Embedding the frequencies as $k_j M/M_j$ at $M=\max M_j$ gives at most $2^{2v_*}$ exceptions by the adjugate test. Large valuations change constants. For Tier II, scaling by $-1$ gives the reflected input, and the two slopes in $\{1,3\}\bmod8$ exclude the negative diagonal. These facts supply finite witnesses, subject to B1 for concentration.
- **Conditional from entropy to tails.** Stationarity, invertible slope updates given the past, and the fixed-precision Cesàro argument justify $I(U_r;P^r)=o(r)$ for the pair. Given the missing joint entropy, the flip domination factor $\alpha/(1-\alpha)$ survives averaging and passage to the limit. The entropy mixture and subadditivity then give exactly $2r$ conditional output bits at each width. Uniform expectation follows by compactness. Conditioning a subblock on its past preserves the two-sided bit bound by the tower property. The omitted fraction is at most $L/N+(\ell-1)/L$. Conditional Hoeffding for range length one and $k\ge N/(2L)$ gives the stated exponent $N\varepsilon^2/(4L)$ before the union over $4^\ell+8^\ell$ indicators. Walsh inversion controls every mixed character after rescaling tolerance. The rational LP checks the correct inequalities.
- **Passed for the finite editor and decoding mechanics.** Missing-entry guards implement the full count inequalities. For lengths $1,1,2,2,3$ the two nine-bit sources collide at ordinary and both parity words 000000001 with final carry pairs $(2,3),(3,5)$. The header inverse uses only the first state. The emit routine advances both states on the resulting ordinary bits, retaining the slope cylinder. At the next completed header the decoder appends the previous displaced originals before the unmasked data, taking the recovered length from $s-r$ to $s+M$. The designated row suffices with $P,Q_1$. The other suffices with $P,Q_1,Q_2$ by inversion then forward simulation. The conservative polynomial search and logarithmic lookahead are consistent with $2^{L(t)}\le t+2$. **Conditional** on uniform feasibility at each fixed level, the winning levels diverge, $h/M\to0$, the rank overhead is $o(M)$, and the debt and two-batch delay estimates follow. One level-2 certificate alone gives no such asymptotics.

## Finite certificate and independent replay

On Windows AMD64, CPython 3.13.13, I copied only verify.py into each of two separate empty temporary directories and captured raw streams. Source SHA-256 was `8aad91e61c77190421af6b5dcad5904b0b3f165bcc2504030377e668dae207d4` before and after. Both `python -I -B verify.py` and `python -I -B -O verify.py` exited 0 with empty stderr. Each stdout matched expected.txt byte for byte, 1,251 bytes, 12 LF, zero CR, SHA-256 `c47119567eea5a274df2a42edd728018bb3b2277e61265449e1474ffc70547d3`. AST inspection found zero assertions, float literals or true divisions. The arithmetic paths use integers and exact fractions. The runs included 378 cuts, 1,134 flips, 4,292 oracle comparisons, every prefix cut in three five-batch examples, and the deliberate rejection tests. This is a local package replay only.

I independently evaluated the maps on whole integers, without importing the verifier. The following is the core of the scratch check. It considers every triangle of distinct count points, independently of the verifier's fixed anchor.

```python
from collections import Counter
from itertools import combinations, product

def orbit(y, a, n, c=1):
    j = 0
    for _ in range(n):
        if y % 2:
            j += 1
            y = a*y + c
        y //= 2
    return y, j

def table(a, n):
    q = 1 << n
    return [[orbit(t+s*x, a, n)[1] for x in range(q)]
            for t in range(q) for s in range(1, q, 2)]

def minimum(u, v):
    return min({abs(i*(l-o)+k*(o-j)+m*(j-l))
                for (i,j),(k,l),(m,o) in combinations(set(zip(u,v)), 3)}
               - {0}, default=0)

for a in (5, -3):
    print(Counter(minimum(u,v) for u,v in product(table(3,3), table(a,3))))

def state(x, n, m=1, t=0):
    y, j = orbit(m*x+t, 3, n)
    return y, m*3**j

for n in (3, 10, 13):
    print(sum(state(x,n) == state(x,n,1,1) for x in range(1 << n)))
for n,q in ((13,16), (15,32)):
    print(sum(all((b-a) % q == 0 for a,b in zip(state(x,n), state(x,n,11)))
              for x in range(1 << n)))
print(state(929,15), state(929,15,11))
```

Both 1,024-state histograms gave 896 minima of 1 and 128 of 2. Additional depth-four checks gave minimum 1 on all 16,384 states for 7 and 9 and all 4,096 restricted reflected states. Tier III gave 1, 351 and 3,012. Tier IV gave 89 and 48 hits, with states $(188,6561),(6140,216513)$ at 929, both $(28,1)\bmod32$. I checked all 32 continuations for equality. An independent full count test at widths one and two found nearest passing Hamming distances 0, 1 and 2 for respectively 218,112, 44,014 and 18 state/source pairs. These exhaust $16,384\cdot16$ cases, confirming the universal tile at the minimum allowed length 4.

**Finite checks certify only the stated finite inputs.** They do not establish the stationary slope law, asymptotic normality, effective onset at all levels, or impossibility of alternative decoders.

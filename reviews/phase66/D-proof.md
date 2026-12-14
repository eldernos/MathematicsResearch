# Phase 66 D. Exact base-four one-step Markov parity ceiling

**Proposed theorem, self-review.** Let μ be a probability on [0,1) whose greedy base-four digits form a stationary one-step Markov chain. Write *p* for the probability of an even digit minus that of an odd digit, and set

$$
D=\sup_{0\le s<t\le1}|\mu([s,t))-(t-s)|.
$$

Among these laws with *p* > 0 and *D* = *p*/4, the **maximum** of *p* is the unique positive zero ρ of

$$
Q(p)=23265p^4+59734p^3+41985p^2-2496p-5096.
$$

It lies strictly between 0.306303494012352 and 0.306303494012353. A whole segment of distinct irreducible, aperiodic, atomless Markov laws attains ρ. The maximizing chains all forbid 13. Here a segment refers to transition matrices with a common stationary vector.

**Delta.** Phase 65, [W2-Ex-WLP §4](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/w2-ex-wlp-astra.md#L153-L193), proved the necessary bound \(63p^2+85p\le32\), leaving even existence at or above 3/10 unresolved. Its upper endpoint exceeds 0.3067 and is impossible. The new contact is at the finite base-four word 0303. A finite graph enclosure proves attainment for every interval. The unrestricted invariant-measure equality ceiling remains 1/3. This result concerns no named constant and changes no benchmark.

**Evidence.** The upper bound is a **Lean-supported paper proof**, with the exact abstract reductions below checked by Lean. Attainment is a **Paper proof** with a **Finite certificate**. No historical priority or independent human peer review is claimed. Cross-model review is internal AI review. This report itself is a self-review by the Phase 66 D research agent (GPT-6.3 Astra).

## 1. From the law to outer branches

Put \(a=1+p,\ c=1-p\). The total errors of the even and odd cells are respectively \(p/2,-p/2\), while every cell error has magnitude at most \(p/4\). Hence the stationary probabilities are \(w_i/4\) for \(w=(a,c,a,c)\). Inside either even cell its rightmost segment of length \(s/4\) has mass at least \(s/4\), by subtracting the complementary prefix. By stationarity, \(M(s)=\mu([1-s,1))\) satisfies \(M(s)\ge s/2+M(s/4)\). Iteration and nonnegativity give \(M(s)\ge 2s/3\). At \(s=1/4\) this gives \(p\le 1/3\). Every state has mass at least 1/6, so there is no unspecified zero row.

All these steps allow atoms. In fact the chains in the theorem have none. A path of positive probability must eventually use only probability-one transitions, since a finite matrix has only finitely many entries strictly between zero and one. A state on that deterministic tail, taken as the initial state, then gives a single sequence of mass at least 1/6. Every atom has mass at most \(D\le1/12\) by shrinking half-open intervals from the right. This is impossible.

For a purely symbolic stationary law projected modulo 1 with *symbolic* contrast \(p\), the same conclusion holds under the stated discrepancy equality. By stationarity, paths eventually constant 3 have total probability equal to that of the constant 3 path itself, say \(q\). Indeed the increasing events of having all 3s from position \(n\) onward have that same probability for every \(n\). Thus the only positive-mass recoding possible is the constant 3 path becoming constant 0. Greedy contrast is \(p+2q\), and the four cell errors imply \(D\ge(p+2q)/4\), forcing \(q=0\). This handles the seam without postulating a particular generic orbit.

Let \(T_{ij}\) be the transition matrix, \(B_{ij}=w_iT_{ij}\), so both margins of \(B\) equal \(w\). Let \(F_i(t)\) be the conditional mass in \([0,t)\) of the tail following digit \(i\), and \(U_i(t)=1-F_i(1-t)\). The forward error \(\mu([0,x))-x\) has oscillation \(D\). At successive quarter points it equals \(0,p/4,0,p/4,0\). It stays between these values. Equivalently, on the entire unit interval,

$$
0\le aF_i(t)-t\le p\quad(i=0,2),\qquad
-p\le cF_i(t)-t\le0\quad(i=1,3). \tag{1}
$$

For every \(j=0,1,2,3\), half-open cylinders give the exact recursion

$$
F_i((j+t)/4)=\sum_{k<j}T_{ik}+T_{ij}F_j(t). \tag{2}
$$

The endpoints agree since \(F_j(0)=0,\ F_j(1)=1\). In particular set

$$
F=F_0,\quad U=U_3,\quad x=T_{03},\quad
u=ax,\quad v=B_{23},\quad z=\min(u,v),\quad b=B_{10},\quad d=B_{30}.
$$

From (1) and the two outer branches of (2),

$$
\begin{aligned}
&t\le a F(t),\quad bF(t),\,dF(t)\le t/4,\qquad
 t\le4zU(t),\quad cU(t)\le t,\\
&F(t/4)=T_{00}F(t),\qquad U(t/4)=T_{33}U(t),\\
&F(1-t/4)=1-xU(t),\qquad c(1-U(1-t/4))=dF(t).
\end{aligned} \tag{3}
$$

For instance \(aU_i(t/4)=B_{i3}U(t)\ge t/4\) for both even rows. Also \(B_{00}, B_{20}\le1/4+p\), so \(b+d=a-B_{00}-B_{20}\ge1/2-p>0\). Both functions in (3) are bounded above and below by positive multiples of \(t\). Evaluating at \(4^{-n}\) shows \(T_{00}=T_{33}=1/4\), since the powers of each of \(4T_{00},4T_{33}\) stay bounded above and away from zero. Column balance now gives

$$
b+d\ge L=(2-p)/4,\qquad 1/4\le z\le u,\qquad u+z\le u+v\le 3c/4. \tag{4}
$$

Here \(z\ge1/4\) follows at \(t=1\) in (3).

## 2. Two short words and a sharp elimination

Write .word for the left endpoint of the corresponding base-four cylinder. At \(.03=3/16\), row 1 gives \(b(1-x)\le3/16\). On row 3,

$$
cF_3(.03)=d(1-x),\qquad
cF_3(.0303)=dF_0(.303)=d(1-x)(1+xd/c).
$$

The second identity inserts the first into \(F_0(.303)=1-x+xF_3(.03)\). Now \(.0303=51/256\), whose complement is \(205/256\). Applying \(t\le4zU(t)\) there gives, with \(q(X,D)=D(1-X)(c+XD)\),

$$
 b(1-x)\le 3/16,\qquad
 q(x,d)+205c^2/(1024z)\le c^2. \tag{5}
$$

These tests use different prefix lengths on the two odd rows.

It suffices to bound \(1/4\le p\le1/3\). Set

$$
 s=3c/8,\quad e=s-z,\quad y=s/a,\quad X=(s+e)/a,\quad
 D_0=L-\frac{3}{16(1-y)}.
$$

By (4), \(e\ge0,\ x,y\le X\le1/4\), using \(z\ge1/4,\ c\le3/4,\ a\ge5/4\). Also \(X-y=e/a\le e\) and \(1/6\le D_0\le L\le1/2\). We give details because replacing both top entries by their average without accounting for the loss would be unjustified.

* At fixed \(0\le d\le c\), \(q(x,d)-q(X,d)=d(X-x)(c-d+(x+X)d)\ge0\).
* By (4)–(5), \(d(1-X)\ge L(1-X)-3/16=D_0(1-y)-L(X-y)\). In particular \(d(1-X)\ge D_0(1-y)-e/2\). Moreover
  \[
  (Xd-yD_0)(1-X)\ge (X-y)(D_0-LX)\ge0.
  \]
  This follows by multiplying the first inequality by \(X\) and using \((L-D_0)(1-y)=3/16\).
* Thus \(q(X,d)\ge q(y,D_0)-e/2\), since \(c+yD_0\le1\) and \(d(1-X)\ge0\).
* The extra penalty in (5) above \(205c/384\) is \(205ce/(384z)\ge e/2\), strictly greater when \(e>0\) because \(z\le3c/8\).

Consequently \(q(y,D_0)+205c/384\le c^2\), strictly if \(e>0\). The exact identity

$$
q(y,D_0)+205c/384-c^2
=\frac{c Q(p)}{3072(1+p)^2(11p+5)}
$$

implies \(Q(p)\le0\). The function \(Q(p)/p\) is strictly increasing on \(p>0\), as one sees by dividing termwise. Opposite signs at the stated rational endpoints isolate the unique root. This also covers \(p<1/4\).

**Forced transitions at the maximum.** Equality requires \(e=0\), hence \(u=v=s,\ B_{13}=0,\ x=y\). With \(x=y\) the first bound of (5) gives \(b\le L-D_0\), so \(d\ge D_0\). The strict increase of \(q(y,d)\) in \(d\ge0\) forces \(d=D_0\), and \(b=L-D_0\). This forces \(B_{20}=1/4+p\). Thus the entire first and last columns are determined on all four states. The middle columns need not be unique.

## 3. A segment of matching matrices

In the rest of the proof use \(p=\rho,\ b=3a/(16(a-s)),\ d=L-b\). For **every** \(h\in[22/100,23/100]\) define columns 0, 1 and 3 of \(B\) by

$$
B_{\cdot 0}=(a/4,b,1/4+p,d)^t,\qquad
B_{\cdot 1}=(h,19/100,38/100-h,c-57/100)^t,\qquad
B_{\cdot 3}=(s,0,s,c/4)^t.
$$

Fill column 2 by the row sums \(w\). All column sums are then \(w_j\). Set \(T_{ij}=B_{ij}/w_i\). The certificate checks both endpoints, where every entry of \(T\) is below 1/2 and all except \(T_{13}=0\) are positive. By affinity the same holds throughout. The stationary path law with initial vector \(w/4\) exists by the ordinary finite-state Markov construction. Equivalently one can successively subdivide a unit interval into four pieces of these relative lengths at each stage, first by \(w/4\) and then by the current row of \(T\), and use a uniform point to select the path. The product formula and margins give stationarity on cylinders. Each length-\(n\) cylinder has mass at most \(2^{1-n}\). Every individual path and hence every coding ambiguity has zero mass. The projected law is atomless and its conditional functions are continuous. All states communicate via 0 and \(T_{00}>0\).

### An enclosure valid at every depth

Define \(\mathcal A_{ij}(t,f)=((j+t)/4,\sum_{k<j}T_{ik}+T_{ij}f)\). A word \(jv\) in row \(i\) denotes the point \(\mathcal A_{ij}\) applied to the point for \(v\) in row \(j\), starting from \((0,0)\) for the empty word. By (2) these are actual graph points. Add \((0,0),(1,1)\) as the two endpoints of **every** list. Join successive vertices by straight lines.

| Row | Upper interior words | Lower interior words |
|---|---|---|
| 0 | 3, 303, 30303 | 2 |
| 1 | 03, 121, 21, 3 | none |
| 2 | 03, 0303, 030303, 1 | none |
| 3 | 03, 0303 | 2 |

For each endpoint matrix the finite certificate verifies the following statements.

1. The vertices in each list have increasing first coordinates. Each upper edge line lies above all upper vertices in that row. Each lower edge line lies below all lower vertices. Thus the upper wall is a minimum of affine functions and the lower wall a maximum. They enclose the diagonal since their endpoints are fixed.
2. All vertices lie in (1). Its affine inequalities therefore hold between the walls.
3. For each target row \(i\), every upper edge line bounds from above the image under \(\mathcal A_{ij}\) of **every upper vertex** in each source row \(j\). The lower counterpart bounds from below. An edge with endpoints \((x_1,y_1),(x_2,y_2)\) has upper slack at \((x,y)\) equal to
   \[
   (y_2-y_1)(x-x_1)-(y-y_1)(x_2-x_1).
   \]
   Reverse the sign on a lower edge. There are \(17\cdot21=357\) upper tests and \(6\cdot10=60\) lower tests per matrix. Each includes every digit, including the zero transition.

Here is why **both endpoint computations suffice**. All upper vertices are independent of \(h\). In rows 0 and 2 the listed upper words use only outer branches, except that the boundary 1 in row 2 also just uses \(T_{20}\). Rows 1 and 3 of the transition matrix are fixed, and inspection of the displayed suffixes uses only fixed upper vertices or endpoints in the other rows. Every lower vertex is fixed except the one at .2 in row 0, whose ordinate \(T_{00}+T_{01}\) is affine. An image of that varying vertex uses only column 0, which is fixed. Thus all image ordinates are affine in \(h\). Every abscissa is fixed, so all listed slack and strip tests are affine as well. They hold throughout the segment.

For **every** point between the source walls, its image is between the target walls. Indeed each upper source segment maps to a segment whose endpoints satisfy all target upper inequalities. Points below it map below or level with this image at the same abscissa because \(T_{ij}\ge0\). The lower argument is identical with order reversed. This proves invariance of the entire enclosures. Starting from \((0,0)\) and using (2) now proves (1) at all finite base-four fractions, by induction on word length. Continuity gives (1) everywhere. Thus the forward error belongs to \([0,p/4]\) everywhere and takes both endpoint values at quarter points. Subtraction at arbitrary real endpoints proves \(D=p/4\) for **all** half-open interval tests. Distinct values of \(h\) give distinct masses \(h/4\) to 01. This proves the theorem.


## 4. Evidence and durable checkpoints

Reference checkout at **5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd** in local-scratch Phase 65 [W1-W §§0, 5.8](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/w1-w-sharp-parity-opus.md) treats the unrestricted problem. [W2-Ex-WLP §§2, 4](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/w2-ex-wlp-astra.md) supplies the seam observation, initial row bounds and quadratic comparison. The [Phase 63 W §3](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase63/w1-w-wildcard-neon.md) enclosure method motivated the finite polygons. No arithmetic research database was available in the local catalogue. None is needed here.

| Checkpoint | Outcome and scope |
|---|---|
| Reconstruct the old bound | Passed. At the old upper endpoint row 3 at .0303 contradicts (5), by the strict polynomial comparison. |
| Seek the sharp prefix | Testing the infinite periodic tail .030303… alone gave a weaker exploratory candidate near 0.306352. The finite truncation .0303 gives the sharper necessary condition. Numerical optimization only suggested words and matrices. |
| Short words to quartic | **Kernel-verified** in the standalone Lean source under the displayed algebraic hypotheses. No optimization or root finder is used in Lean. |
| Outer branch recursions to quartic | **Kernel-verified** with the scalar and function hypotheses of the Lean statement. Section 1 supplies the interpretation on paper. |
| Quartic to strict comparison | **Kernel-verified** for positive contrast assuming the quartic bound when \(p\ge1/4\). |
| Matching endpoint matrices | **Finite certificate**. Implementation and finite assertion checked for the two matrices, with no sampling. |
| Interpolation, all cylinders and intervals | **Paper proof** in §3. No unchecked infinite step remains in the proposed mathematical argument. |

### Lean replay

[D-Markov.lean](D-Markov.lean) and [D-axioms.log](README.md) give the statements, proof terms via source, SHA-256, version and axiom report. Hail ran Lean 4.36.0 and returned exit 0. The only reported axioms are propext, Classical.choice and Quot.sound. The gate was used solely as a prebuilt Lean environment.

~~~sh
scp D-Markov.lean hail:scratch/
ssh hail 'export PATH=$HOME/.elan/bin:$PATH; cd ~/phase38-full-gate && lake env lean scratch/D-Markov.lean'
~~~

The declarations are in namespace Phase66D.

* **scale** proves the single-branch rigidity for an arbitrary real function on the unit interval satisfying scaling and two-sided linear bounds.
* **quartic_of_short_words** uses \(p\ge1/4\), (4) in the form \(1/4\le z\le(1+p)x,\ (1+p)x+z\le3(1-p)/4,\ L\le b+d\), nonnegativity of \(x,b,d\), \(d\le1-p\) and (5) with denominators cleared. It deduces \(Q(p)\le0\), including the balancing estimate.
* **quartic_of_outer_branches** uses \(1/4\le p\le1/3\), the column-0 identity, column-3 inequality, quarter-prefix bounds on rows 0 and 2, \(0\le b,\ 0\le d\le c\), and (3) with \(F(1)=U(1)=1\). It proves both self-transitions equal 1/4 and the quartic bound.
* **strict_ceiling** proves \(p<306303494012353/10^{15}\) and \(63p^2+85p<32\) for \(p>0\) with \(p\ge1/4\Rightarrow Q(p)\le0\).

The translation from a probability law to the function hypotheses, the real-root existence argument, equality rigidity in §2, and the construction in §3 have no end-to-end Lean proof here. This standalone run does not claim the repository gate or an independent leanchecker replay.

### Exact arithmetic replay

[D-certificate.py](D-certificate.py) uses only Python standard-library rational arithmetic. [D-certificate.log](README.md) records both modes, [D-check.txt](D-check.txt) is the raw output and [D-manifest.json](D-manifest.json) records a timed replay with unchanged source and validated input/output hashes. In Hail's an isolated scratch directory the commands are

~~~sh
python3 -I -B D-certificate.py >check.txt 2>err.txt
python3 -I -B -O D-certificate.py >opt.txt 2>opterr.txt
cmp check.txt opt.txt
wc -c err.txt opterr.txt
sha256sum D-certificate.py check.txt opt.txt
~~~

The script reduces polynomials modulo \(Q\) and verifies every computed polynomial inverse by multiplication. It needs no irreducibility assumption. A zero remainder gives exact equality at ρ. For any other remainder of degree at most three, positive coefficients use the lower endpoint for a lower bound and negative coefficients use the upper endpoint, reversing for an upper bound. Both endpoints are positive. An unresolved sign raises an error. All tests use explicit checks that survive optimization. At each endpoint the vertex cache is rebuilt. An independent count from the word table gives upper row sizes 5, 6, 6, 4 and lower sizes 3, 2, 2, 3. The 834 combined image tests include 126 exact equalities. The separate 216 support tests and 124 strip tests include both graph endpoints and every internal knot. The contact identities cross-check the orientation of the two outer recursions. Both modes on Hail Python 3.14.4 gave **1,330 checks**, empty stderr and byte-identical output. No numerical tolerance enters.

### Remaining scope

A classification of every feasible pair of middle columns is open here. It is unnecessary for the maximum. The proof also gives no discrepancy conclusion for a particular arithmetic orbit. Even for a stationary limit of empirical digit laws, (2) requires an actual one-step Markov property. A limiting increment histogram or signed average does not supply it. For example, the equal mixture of constant 0 and constant 1 paths and the uniform two-cycle 01 in base four have the same first-digit histogram. The former assigns 01 mass zero and the latter assigns mass 1/2. Their respective projected point pairs are \(\{0,1/3\}\) and \(\{1/15,4/15\}\), with discrepancies \(2/3\) and \(4/5\) from the longer complementary gap. This is the Phase 65 W2-Ex-WLP §4 distinction. Even the equality of those histograms cannot replace a transition argument in an application to log 2 or π.

No repository, benchmark, archive, branch or gate file was edited. The next independent check would reconstruct the two affine graph enclosures from the matrix and word table before reading the script.

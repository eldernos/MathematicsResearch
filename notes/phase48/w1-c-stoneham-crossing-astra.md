# A digit pair can be absent on a Stoneham gap under the full GF-444 repeat bound

**Limitation theorem (Paper proof; elementary and effective, no external input).** Let $x=\alpha_{3,5}=\sum_{i\ge1}(5^i3^{5^i})^{-1}$, let $q=5^k$, $D=q3^q$, $s=s_k=\min\{j:6^j\ge D\}$, $g=q-s$, and put $\lambda=5\log_6 3$. A digit at shift $n$ is the digit in position $n+1$.

- **(a) Positive freeze depth ($1\le r=r_k\le g$, $r=o(q)$).** For **each** prescribed omitted pair $\{0,1\}$, $\{2,3\}$ or $\{4,5\}$ there exists a deterministic sequence of translates
  $$
  x'_k=x+\frac{z_k}{3^{q-r}},\qquad 0\le z_k<3^{g-r},
  $$
  whose base-6 digits omit that pair at every shift in $[s,q-r)$. Each translate preserves the matched arithmetic data $A'\equiv A_k\pmod{q3^r}$ and the entire true orbit from $q-r$ onward (while altering prefix digits before shift $s$; see below). **For every fixed $\eta>0$, for all $k$ satisfying $h=\lceil\log_2(q^4)\rceil\le\eta q/2$ and $3^r(q+\tfrac25)<6^{\eta q/2}$,** no word of length $\ell\ge\eta q$ occurs in $x'_k$ at shifts $s\le n<q$ and $n+d\le(\lambda-\eta)q$, $d\ge1$. There is no restriction on the end of either occurrence. One sequence per pair works for all $\eta$, and the three sequences can use the same binary choices at each level. Moreover, because the repeat proof inspects only digits at shifts $\ge s$, the **single-level digit splice** (taking the selected word on $[s,q-r)$ and the true digits of $x$ on $[0,s)\cup[q-r,\infty)$) preserves the entire prefix before $s$ while satisfying the identical exclusion.
- **(b) Zero freeze depth ($r=0$, full gap omission, weaker matched data).** Dropping the $3$-adic congruence while retaining $A'\equiv A_k\pmod q$, $3\nmid A'$, and exact orbit agreement from shift $q$ onward, one obtains translates $x'_k=x+z_k/3^q$ omitting the prescribed pair across the **entire** gap $[s,q)$ (by reserving the last gap digit to avoid the unique periodic predecessor $v$) and satisfying the same full cross-clearance repeat exclusion for every $\eta>0$ once $h\le\eta q/2$ and $3(q+\tfrac25)<6^{\eta q/2}$.

*Remark (GF-444 route).* Using GF-444 (which carries Schlickewei's $p$-adic Subspace Theorem as an external input) at the advanced start $n'\in[q-r,q)$ gives an alternative non-effective proof of part (a) that requires only $1\le r\le g$ (no $r=o(q)$ condition for the repeat exclusion itself, though $r=o(q)$ is what gives $(g-r)/q\to\log_6 2$).

Thus the shallow matched inputs and the full cross-clearance repetition conclusion of **GF-444** (extending the within-gap obstruction **GF-446**) cannot force a positive frequency for any specified digit on the free interval. For an omitted digit, it occurs $0$ times on $[s,q-r)$ against an expected $(g-r)/6$, so the full-prefix count error changes by $(g-r)/6$ across that interval (with $(g-r)/q\to\log_6 2$ when $r=o(q)$), and its count on the whole gap is at most $r$. Each individual translate has the same limiting full-prefix frequency statistics as $x$, since it changes only finitely many digits. The digit law of the actual Stoneham gaps remains **Open**. [GF-444, GF-445, and GF-446](../phase47/w2-a-stoneham-escalation-opus.md)

## What the numerator fixes (and what changes before shift $s$)

Write $P_k=A_k/D$ for the section through layer $k$, $A_1=1$, $A_{k+1}=1+5\cdot3^{4q}A_k$. Set $F=q-r$, $A'=A_k+q3^r z$, and $P'=A'/D$. Only layer $k$ changes, its numerator becoming $1+q3^r z$; all lower layers have unchanged **numerators** (not unchanged base-6 prefix digits). The higher tail is exactly $x'_k-P'=x-P_k$. Both the residue of $A_k$ modulo $q3^r$ and the cleared residue $\rho=2^q A_k\bmod q$ are preserved. The freeze follows from the integer identity

$$
6^F(P'-P_k)=6^F(x'_k-x)=2^F z .
$$

Both fractional orbits therefore agree with their respective originals at **every** shift $n\ge F$, including the last $r$ gap shifts and the entire following cleared window. This rules out any rightward carry into $[F,\infty)$ from choosing free digits. Taking canonical digits by floors fixes the expansion convention. The rational digit guard transfers: at $q$ the rational scaled section has denominator dividing $q$, while $0<6^q(x-P_k)<2\cdot6^q/(5q3^{5q})<1/q$. Hence the floors at $q$ coincide for $P'$ and $x'_k$, giving the same whole gap. For $y'_n=\{6^nP'\}$, summing $\lfloor6y'_n\rfloor=6y'_n-y'_{n+1}$ gives the same digit-mass identity on every interval. [Matched inputs, W1-A2 Theorem 4.1](../phase47/w1-a2-stoneham-analytic-sonnet.md)

**Leftward prefix alteration ($z\ne0$).** Because $\lfloor 6^q P'\rfloor=\lfloor 6^q P_k\rfloor + 2^q 3^r z$, every nontrivial translate alters digits **before** shift $s$:
$$
\lfloor 6^s x'_k\rfloor - \lfloor 6^s x\rfloor = \left\lfloor\frac{\xi + 2^q 3^r z}{6^g}\right\rfloor \in [1, 2^s],
$$
since $6^s\ge q3^q$ implies $2^q 3^r > 6^g$. For typical $z$ (including our selected models), this changes roughly $s\log_6 2$ digits ending at shift $s-1$, wiping out roughly $57\%$ of the preceding cleared window $[q/5, s)$ (measured first differing shifts are $47/49/47$ at $k=3$, $237$ at $k=4$, and $1177/1177/1178$ at $k=5$). Thus "unchanged lower layers" refers to numerators only; an argument that also inspects the true digits on $[0,s)$ is not obstructed by the arithmetic translates, though it **is** obstructed at the digit level by the single-level digit splice (which keeps $[0,s)$ and $[F,\infty)$ identical to $x$ while satisfying the same cross-clearance exclusion).

The gap integer $\xi=\lfloor2^qA_k/q\rfloor\bmod6^g$ changes by $2^q3^r z$ modulo $6^g$. Thus $\xi'$ ranges bijectively over the residues with $\xi'\equiv\xi\bmod 2^g$ and $\xi'\equiv\xi\bmod 3^r$. Indeed $2^q$ is invertible modulo $3^{g-r}$, giving

$$
z\equiv \frac{\xi'-\xi}{3^r}\,(2^q)^{-1}\pmod{3^{g-r}}.
$$

For $r=g$ the unique choice is zero. Otherwise the rightmost $r$ digits are fixed modulo $6^r$. Count places $j=1,\ldots,g$ from the right and denote their digits by $b_j$. Having fixed the lower places, the parity of $b_j$ is the parity of $(\xi-\sum_{i<j}b_i6^{i-1})/2^{j-1}$, because $3^{j-1}$ is odd. At each free place each $c_j\in\{0,1,2\}$ gives exactly one digit $b_j=p_j+2c_j$. Induction gives precisely the dyadic congruence at depth $g$. **The parity rule is common to the models. Its realized bits depend on the chosen lower digits.** Projection of a digit to its skeleton, $\lfloor b_j/2\rfloor$, always recovers the independent choice.

For $z\ne0$ the actual number of unchanged low places is $t=r+v_3(z)<g$. The difference in gap integers is divisible by $6^t$ and fails divisibility by $6^{t+1}$. Since $A_k\equiv1\bmod 3^{4q/5}$ and $g<4q/5$, also $v_3(A'-1)=t$. In particular $r\ge1$ preserves the unit $A'\equiv1\bmod3$. The full-depth congruence of the genuine section that enters the proof of GF-444 would fix the entire gap if imposed to depth $g$.

## A single choice before the repeat parameter is specified

Put $h=\lceil\log_2(q^4)\rceil$. In reading order choose the projected digits $C_i$ independently and fairly from the two symbols of the chosen alphabet on $s\le i<F$. At $i\ge F$ define $C_i$ by projecting the true digit of $x$. The restriction of the alphabet to $\{0,1\}$, $\{1,2\}$ or $\{0,2\}$ omits the digit pair $\{4,5\}$, $\{0,1\}$ or $\{2,3\}$ respectively.

Fix $s\le n\le F-h$ and $n<m\le5q$, with $d=m-n$. A length-$h$ digit match requires $C_i=C_{i+d}$ for every $i=n,\ldots,n+h-1$. Condition first on all free symbols outside these $h$ places. Expose the remaining places in decreasing order. At step $i$ the target $i+d$ is already known, whether it was conditioned on, was just exposed to the right, or belongs to the fixed tail. The source $C_i$ is a fresh fair choice even given all preceding successful comparisons. The conditional probability of success is $1/2$ if the target is in the alphabet and zero otherwise. The product is at most $2^{-h}$, including for $d<h$. No independence of overlapping words is required.

There are $M=\max(0,F-h-s+1)$ first starts. The exact number of ordered pairs is

$$
N=M(5q-s)-M(M-1)/2.
$$

In particular $N2^{-h}\le5/q^2<1/3$ for $k\ge2$. Use the same fair bits with the three alphabet maps. By a second union bound their combined failure probability is at most $3N2^{-h}<1$, irrespective of dependence between the three models. Select the lexicographically first good bit word. This finite selection uses only $k,r$ and true tail digits through shift $5q+h-1$. It supplies a deterministic sequence without a parameter $\eta$.

## Elementary boundary separation and the zero-depth variant

At any surviving first start $u<q$ with $e=q-u$ and $3\nmid A'$, the distance of $(6^d-1)q6^u P'$ to the nearest integer is at least $3^{-e}$, since its reduced denominator is exactly $3^e$. A repeat of length $L$ in $x'_k$ starting at $u$ and $u+d$ gives $\|(6^d-1)6^u x'_k\|< 6^{-L}$ by subtracting the two fractional parts in the same length-$L$ cylinder. Since $0<(6^d-1)q6^u(x-P_k)<\tfrac25\,6^{u+d-\lambda q}$, the triangle inequality gives

$$
3^{-e} < q6^{-L}+\tfrac25\,6^{u+d-\lambda q}.
$$

**Completing part (a) elementarily.** Fix $\eta>0$ and take $k$ large enough that $h\le\eta q/2$ and $3^r(q+\tfrac25)<6^{\eta q/2}$ (which holds for all large $k$ since $r=o(q)$). If $n\le F-h$, any alleged match of length $\ell\ge\eta q\ge h$ with $n+d\le(\lambda-\eta)q<5q$ contains an excluded length-$h$ skeleton match. Otherwise advance both starts by $\Delta=\max(0,F-n)<h$ to $u=\max(n,F)\in[F,q)$. Then $1\le e=q-u\le r$, $3\nmid A'$ (since $r\ge1$), the surviving match length satisfies $L=\ell-\Delta\ge\eta q/2$, and $u+d\le(\lambda-\eta/2)q$. Hence the right-hand side is at most $(q+\tfrac25)6^{-\eta q/2}<3^{-r}\le 3^{-e}$, contradiction. (Alternatively, if $1\le r\le g$ without assuming $r=o(q)$, both advanced words lie in the common true tail of $x$, contradicting **GF-444** for $x$ once $k\ge k_0^{\rm GF\text{-}444}(\eta/2)$ and $h\le\eta q/2$.)

**Zero-depth edge ($r=0$) and part (b).** At $r=0$ the guaranteed freeze moves to $q$. The last gap digit can be any of the three digits of parity $\rho\bmod2$, since $q\xi+\rho\equiv0\bmod2$. Let $u_0$ be the unique integer $0\le u_0<q$ with $6u_0\equiv\rho\bmod q$. The periodic predecessor digit $v=(6u_0-\rho)/q\in[0,5]$ has this parity. Among the three last digits, precisely $v$ gives $3\mid A'$: the orbit at $q-1$ has state $(b_1+\rho/q)/6$, which lies on the denominator-$q$ grid precisely for $b_1=v$, and its expression as $\{2^{q-1}A'/(3q)\}$ gives the divisibility criterion. Thus for $r\ge1$ the fixed true last digit always breaks the periodic extension. At $r=0$ choosing $b_1=v$ admits that extension, where the cleared section has period $q/5$ and the true digits follow it through shift $2q-1$ for all $k\ge1$ (since $2\cdot 36^q<5\cdot 243^q$; indeed the cleared digits persist to roughly $\lambda q-\log_6 q$). [R3a counterexample](../phase47/r3a-review-w2a-astra.md)

To obtain part (b), for each alphabet reserve the last symbol and choose it to give a digit different from $v$ (at least one choice exists in every two-symbol skeleton alphabet). Apply the fair construction on $[s,q-1)$ with the last digit and all subsequent digits deterministic for that alphabet. For starts with fewer than $h$ free positions, advance to $u=q-1$, where $e=1$ and $3\nmid A'$ by construction. The elementary inequality above immediately rules out every repeat once $h\le\eta q/2$ and $3(q+\tfrac25)<6^{\eta q/2}$.

## Consecutive levels and a single real number

1. **The exact sections are rigid.** If consecutive perturbed sections satisfy the genuine numerator recurrence, then $A'_{k+1}-A_{k+1}=5\cdot3^{4q}(A'_k-A_k)$. Dividing by the denominators gives the same real offset at both levels. A nonzero canonical offset at level $k$ is at least $3^{-(q-r)}$. At level $k+1$ every canonical offset is strictly less than $3^{-s_{k+1}}$, and $s_{k+1}>q$. Hence even two consecutive canonical translate families intersect only in $x$. Exact orbit agreement from a single freeze also fixes every later gap digit. A single real with that agreement could omit the prescribed pair on later gaps only if the actual digits already did so.

2. **The quintic tests a macroscopic interval (GF-445).** In a level-$k$ translate the next gap is already the true gap. In particular its terminal $g$ shifts $[5q-g,5q)$ are actual, of length $g\sim q\log_6 2$. **GF-445** (Phase 47 Proposition 5.1) prescribes their integer value modulo $6^g$ as $\Phi_k(\xi_k)$, where $\Phi_k(w)=((qw+\rho_k)^5-\rho_{k+1})(5q)^{-1}$. Requiring this relation modulo $3^g$ also with input $\xi'_k$ gives $\Phi_k(\xi'_k)\equiv\Phi_k(\xi_k)\pmod{3^g}$. For $r\ge1$, both $qw+\rho_k$ are units modulo $3$ since they equal $2^qA'$ or $2^q A_k$ modulo $3^g$. Fifth powers are injective on $(\mathbb Z/3^g)^\times$ because $5$ is coprime to $2\cdot3^{g-1}$. Thus $\xi'_k\equiv\xi_k\pmod{3^g}$; the common dyadic congruence gives equality of the words, and the dictionary gives $z_k=0$. A single pair of adjacent gaps therefore detects every nonzero positive-depth translate if the true next suffix and the cross-level relation are both required. If the next suffix may also change, Proposition 5.1 imposes no constraint on $z_k$ by itself; Barrier 5.2 shows the input histogram does not determine the output histogram. [GF-445 Proposition 5.1 and Barrier 5.2](../phase47/w2-a-stoneham-escalation-opus.md#5-cross-level-dictionary)

3. **Digit blocks alone can be combined.** For one prescribed pair, splice the selected digits on $[s_k,q-r_k)$ at every level into the expansion of $x$, retaining the true digits elsewhere (including $[0,s_k)$). These intervals are disjoint. The resulting word agrees with the level-$k$ model throughout $[s_k,s_{k+1})$. Any alleged GF-444 repeat has a witness of length exactly $\lceil\eta q\rceil$. Its second copy ends at the exclusive boundary $n+d+\lceil\eta q\rceil\le\lambda q+1\le s_{k+1}$ for large $k$, since $s_{k+1}=\lceil\lambda q+\log_6(5q)\rceil$. The level-$k$ exclusion applies to this witness. Hence a single real *can* satisfy the omissions, local gap words and full repeat conclusion at every sufficiently large level (eventually for each $\eta$). The selected word defines a canonical expansion since the repeat exclusion rules out an eventually constant tail. This splicing only gives finite-window digit agreement; a later changed gap destroys exact orbit agreement at every earlier freeze. The full arithmetic compatibility and the gap law along the actual sequence remain separate questions.

## Finite certificate

The [exact Python verifier](../../scripts/phase48_c_stoneham_crossing_astra.py) reproduces the unrotated $k=3$, $r=0$ DB02 word. Its final digit is $5$, its within-gap maximum is $4$, and its copies at shifts **124 and 149 agree for exactly 237 digits** (last agreeing shift $385$, terminating mismatch at shift $386$, with $s_4=387$; the Phase 47 R3a note recorded $62$ as a lower-bound witness). The script also checks all three last-digit choices, exhausts the small $k=2$ dictionaries at depths $0, 1, g$, verifies overlapping projected match counts on a small binary sample space, and certifies the zero-depth variant part (b) at $k=3, 4$ (verifying reserved last digit $\ne v$, $3\nmid A'$, full-gap omission, and all-start scan maxima).

For the positive-depth witnesses, the script instantiates $r=k$ and uses a deterministic SHAKE-256 bit stream (whereas the theorem selects the lexicographically first good bit word for general $r=o(q)$). For every $s\le n<q$ and $n<m\le5q$, the **exact maximum digit-match lengths**, in alphabet order $(0,1),(1,2),(0,2)$, are:

- $k=3$: **5, 5, 4**, with $h=28$ and $N=8{,}070$ (first prefix digit differing before $s=80$: shifts $47, 49, 47$).
- $k=4$: **8, 8, 8**, with $h=38$ and $N=520{,}080$ (first prefix digit differing before $s=387$: shifts $237, 237, 237$).
- $k=5$: **9, 9, 9**, with $h=47$ and $N=15{,}136{,}584$ (first prefix digit differing before $s=1921$: shifts $1177, 1177, 1178$).

The scan allows overlaps and reads $h$ digits even for a second start at $5q$. It certifies the true digits and translated digits from shift $s$ through endpoint $5q+h$ (and separately checks the leftward prefix alteration on $[0,s)$) using the section through $k+1$ and an integer bound on the omitted tail. It checks the freeze identity, agreement through that endpoint, prefix alteration, projections, omission, the union bound, maximum witnesses, the zero-depth variant, and the quintic on the actual and perturbed inputs. These are finite measurements only. Running the script in ordinary and optimized Python produces identical stdout and exit status zero. Cross-model review is not independent human peer review.

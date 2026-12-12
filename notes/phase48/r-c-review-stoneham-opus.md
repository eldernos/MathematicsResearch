# Phase 48 · Review R-C · Red-team of W1-C (Stoneham cross-clearance limitation, Astra)

**Reviewed.** `notes/phase48/w1-c-stoneham-crossing-astra.md` (81 lines) and `scripts/phase48_c_stoneham_crossing_astra.py` (231 lines, SHA-256 `fad00f204aa0e0e56a83a775d2f5313ff73cbddb482272fafa0fbe5a0f75ac7b`, LF line endings). **Baseline.** `notes/phase47/w2-a-stoneham-escalation-opus.md` (Theorem 1.2, Theorem 4.1, Proposition 5.1, Barrier 5.2). **Reviewer.** `claude-opus-5-5`. Cross-model review is not independent human peer review.

## Verdict: **Accept with minor fixes**

The main limitation theorem is correct, and its proof contains no gap. The freeze is exact, and no carry crosses into the suffix. The descending-exposure bound $2^{-h}$ holds for every overlap pattern. The union count is exact. Choosing the sequence before $\eta$ is legitimate. The $r=0$ analysis, the rigidity of consecutive levels, the quintic detection and the splice are all correct. The note's "elementary check at the boundary" is in fact a complete proof that does not need GF-444, so the theorem holds with an explicit threshold and no external input (m1).

There are two **Major** findings. Neither affects the validity of the theorem, but both must be repaired before anything is registered:

- **M1:** the note cites the wrong registry identifier throughout.
- **M2:** it does not disclose that every nonzero translate changes base-6 digits before the gap. For the selected translates this is a macroscopic block covering about 57% of the preceding cleared window.

Both repairs are textual. There are no Critical findings.

## Independent verification performed

1. **Script under both modes, two hosts.** I ran the script locally (Windows, Python 3.13.13) and on Hail (`ssh hail python3 -` and `python3 -O -`, Python 3.14.4). All four runs exit 0 and print byte-identical stdout, ending `PASS`. The local run takes about 0.4 s.
2. **AST scan.** The script has no float or complex literals, no true division (`/`), no `assert`, no `try` and no `zip`. Its only imports are `hashlib.shake_256` and `itertools.product`. Errors go through `check` → `RuntimeError`, so `-O` cannot weaken any check.
3. **Independent replay** (scratch script, not committed). I computed the digits of $x'_k=x+z_k/3^{q-r}$ directly. The real is represented by the section through level $k+2$, and a two-sided floor guard covers the omitted tail. This bypasses the script's `exact_prefix` and `digits` routines; only `z` is taken from `realize`. For $k=3,4,5$ and all three alphabets I confirmed the following:
   - The digits agree with $x$ at every shift $\ge q-r$, through $5q+200$.
   - The gap word equals the script's `word`.
   - The projections on $[s,q-r)$ equal the SHAKE-256 bits mapped into the alphabet.
   - Brute force over **every** first start $s\le n<q$ and **every** second start $n<m\le 5q$ (all $d$ from 1 to $5q-s$, overlaps included) gives the following maximum match lengths:

   | $k$ | $(0,1)$ | $(1,2)$ | $(0,2)$ | Witnesses $(n,m)$ |
   |---|---|---|---|---|
   | 3 | 5 | 5 | 4 | (113,625), (102,133), (106,109) |
   | 4 | 8 | 8 | 8 | (476,544), (552,585), (463,490) |
   | 5 | 9 | 9 | 9 | (2700,2829), (2406,2899), (2213,2704) |

   These are exactly the note's values. The scan really runs over all second starts through $5q$, not only within the gap. For $k=3$, $(0,2)$ the script reports a different length-4 witness, $(95,100)$, because `repeat` returns the first $j$. This is not a discrepancy.
4. **Pair counts.** By hand: $M=15,197,1153$ and $N=8{,}070$, $520{,}080$, $15{,}136{,}584$, matching line 77–79 and script line 174. The values $h=28,38,47$ equal $\lceil\log_2 q^4\rceil$.
5. **Historical DB02 example** ($k=3$, $r=0$). The copies at shifts 124 and 149 agree for exactly **237** digits, with the last agreeing digit at shift 385, while $s_4=387$. The note's 62 is a correct but very weak witnessed length (m3).
6. **Prefix change** (M2). For every selected translate, the first digit that differs from $x$ is at shift 47/49/47 ($k=3$, $s=80$), 237 ($k=4$, $s=387$) and 1177/1177/1178 ($k=5$, $s=1921$). Each is within one digit of $\lfloor(\log_63)s\rfloor$.

## Attack-by-attack findings

### 1. Arithmetic, freeze and carries: correct for the suffix, but a leftward carry goes undisclosed (M2)

- **Lines 15–21.** $P'=P_k+z/3^{q-r}$ and $6^F(P'-P_k)=2^Fz\in\mathbb Z$. For every $n\ge F$, $6^nx'_k-6^nx$ is the integer $2^n3^{n-F}z$, so the fractional parts coincide exactly. No floor or rounding boundary can occur when the tail $x-P_k$ is added, because the tail is common to both reals and the difference of the scaled reals is an integer. The guard at $q$ is correct: $\{2^qA'/q\}\le(q-1)/q$ and $6^q(x-P_k)<2\cdot6^q/(5q3^{5q})<1/q$. Hence $\lfloor6^nx'_k\rfloor=\lfloor6^nP'\rfloor$ for all $n\le q$, and the gap word of $x'_k$ is the gap word of $P'$.
- **Lines 23–29.** $\xi'\equiv\xi+2^q3^rz\pmod{6^g}$. The image is exactly the residues $\equiv\xi$ modulo $2^g$ and modulo $3^r$. The triangular parity rule is correct: the invariant $(\xi-\sum_{i<j}b_i6^{i-1})/2^{j-1}$ is congruent to $b_j3^{j-1}$ mod 2. Script lines 44–60 implement exactly this.
- **Line 31.** $t=r+v_3(z)<g\le 4q/5\le v_3(A_k-1)$, so $v_3(A'-1)=t$. This is correct.
- **The carry goes left, not right.** Since $\lfloor6^qP'\rfloor=\lfloor6^qP_k\rfloor+2^q3^rz$,
  $$\lfloor6^sx'_k\rfloor-\lfloor6^sx\rfloor=c:=\Big\lfloor\frac{\xi+2^q3^rz}{6^g}\Big\rfloor .$$
  From $6^s\ge q3^q$ we get $2^s\ge q3^g>3^{g-r}$, hence $2^q3^r>6^g$ and $1\le c\le 2^s$ for **every** $z\ne0$. So every nontrivial translate changes at least one digit before shift $s$. For typical $z$ (the selected $z$ have $\log_2 z$ within 2 of $\log_2 3^{g-r}$), $c\approx2^s$ and the last $\approx s\log_62$ prefix digits change. That means shifts from about $(\log_63)s\approx0.376q$ up to $s$. This destroys about 57% of the level-$(k-1)$ cleared periodic window $[q/5,s)$; at $k=5$ it is 744 of 1296 digits. See **M2**.

### 2. Descending exposure and overlapping copies: correct

- **Line 37.** The exposed set $I=\{n,\dots,n+h-1\}\subseteq[s,F)$ because $n\le F-h$. Every target $i+d>i$ falls into one of three cases:
  - it lies in $I$ and was already exposed, since the exposure order is decreasing;
  - it lies in the free region outside $I$, where it was conditioned on;
  - it lies at a shift $\ge F$, where it is the projection of a true digit (the freeze makes it independent of all choices).

  Earlier comparisons $C_{i'}=C_{i'+d}$ with $i'>i$ involve only indices greater than $i$. So $C_i$ is independent of the σ-field generated so far, and each factor is $1/2$ or $0$. This covers $d<h$, $d=1$, targets in the frozen last $r$ digits, targets in the next gap, and targets in the free region on either side of $I$. Script lines 126–135 brute-force a toy instance of the same bound.
- **Lines 39–45.** $N=\sum_{n=s}^{s+M-1}(5q-n)=M(5q-s)-M(M-1)/2$, and script line 174 checks it. $N2^{-h}\le 5q^2\cdot q^{-4}$, so $3N2^{-h}<1$ for $k\ge2$, which script line 175 checks. The three alphabets fail on events in the same bit space, and the union bound needs no independence between them.
- **Containment (line 47).** Every digit match of length $\ge h$ with $n\le F-h$ and $m=n+d\le(\lambda-\eta)q<5q$ projects to an excluded skeleton match. This is correct.

### 3. Quantifier order and the $r=0$ edge: correct

- **Lines 45–47.** The selection depends only on $k$, $r$, the alphabet map and the true digits through $5q+h-1$. It does not depend on $\eta$. For fixed $\eta$, take $k\ge k_0^{\rm GF\text{-}444}(\eta/2)$ with $h\le\eta q/2$; this gives a valid threshold. The advance $\Delta<h$ produces a repeat of $x$ with $s\le n'<q$, length $\ge\eta q/2$ and $n'+d\le(\lambda-\eta/2)q$, using $r\ge1$ to keep $n'<q$. This contradicts GF-444.
- **Line 51.** Since $A'\equiv A_k\pmod q$, $\{6^qP'\}=\rho/q$. The state at shift $q-1$ is $(qb_1+\rho)/(6q)$. It lies on the $1/q$-grid iff $3\mid qb_1+\rho$ (parity always holds). Exactly one of the three admissible $b_1$ satisfies this, namely $v=(6u-\rho)/q\in[0,5]$; here $6u-\rho\ge0$ because $6u-\rho\equiv0$ mod $q$ and exceeds $-q$. The criterion $3\mid A'$ follows because the reduced denominator of $2^{q-1}A'/(3q)$ keeps the factor 3 iff $3\nmid A'$, using $\gcd(q,6)=1$. For $r\ge1$, $A'\equiv1\pmod3$, so the last digit is never $v$. Script lines 148–157 confirm all three last-digit choices at $k=3$. No hidden assumption remains. One overstatement: "for large $k$" is unnecessary (m3).
- **Lines 53–61 (zero-depth variant and elementary estimate).** The reduced denominator of $(6^d-1)2^uA'/3^e$ is exactly $3^e$ when $3\nmid A'$. A repeat of length $L$ gives $\|(6^d-1)6^ux'\|<6^{-L}$, hence $\|(6^d-1)q6^ux'\|<q6^{-L}$. The tail term is $(6^d-1)q6^u(x-P_k)<\frac25 6^{u+d-\lambda q}$. The displayed inequality is correct, and it holds strictly.

### 4. Consecutive levels, quintic and splice: correct

- **Item 1 (line 65).** The two offsets are equal, $(A'_{k+1}-A_{k+1})/D_{k+1}=(A'_k-A_k)/D_k$. A nonzero level-$k$ offset is at least $3^{-(q-r)}>3^{-q}$. Every level-$(k+1)$ offset is $z'/3^{5q-r'}<3^{g'-5q}=3^{-s_{k+1}}<3^{-q}$. So the two families intersect only in $x$. This is correct.
- **Item 2 (line 67).** $q\xi'+\rho\equiv2^qA'\pmod{q6^g}$. For $r\ge1$ this is a unit mod 3. $y\mapsto y^5$ is injective on $(\mathbb Z/3^g)^\times$, which is cyclic of order $2\cdot3^{g-1}$, and $5q$ is invertible mod $6^g$. Hence $\xi'\equiv\xi\pmod{3^g}$. Together with the common dyadic class this gives $\xi'=\xi$, so $z=0$. The argument only uses the relation modulo $3^g$ (m5). Script lines 204–213 check the actual and perturbed inputs.
- **Item 3 (line 69).** The real is defined by its digit string, so no carry can occur at a splice point. The intervals $[s_k,q_k-r_k)$ are disjoint because $s_{k+1}>q_k$. Canonicity holds: an eventually constant tail would be a $d=1$ repeat of unbounded length starting in a late gap, which the exclusion forbids. Truncating to length $\lceil\eta q\rceil$ keeps the second copy at shifts $\le n+d+\lceil\eta q\rceil-1\le\lambda q<s_{k+1}$. On $[s_k,s_{k+1})$ the splice equals $x'_k$, so the level-$k$ exclusion applies. This is correct. By construction the splice keeps the true digits on $[0,s_k)$, unlike $x'_k$ (see M2).

### 5. Script audit: clean

- `repeat` (lines 84–94) is complete for all pairs with $i<\texttt{first\_count}$ and $i<j\le\texttt{last\_second}$. When a window repeats, it is returned before it is stored, and the stored index is the first occurrence. Line 86 guards against slice truncation. In `finite_models`: `first_count=g` covers shifts $s,\dots,q-1$; `last_second=5q-s` covers shift $5q$; and `len(model)=5q+h-s` makes the width-$h$ scan exact (lines 170, 188–190).
- The binary search (lines 191–197) has the correct invariant ($h$ has no repeat; $low$ has one). Because of line 86, `low=0` could never be returned silently.
- `exact_prefix` (lines 97–107) uses the correct guard. The scaled level-$(k+1)$ section at $\mathrm{end}\ge5q$ has denominator dividing $5q$. The omitted tail satisfies $<2\cdot6^{\rm end}/(25q3^{25q})<1/(5q)$, and this is exactly the inequality on line 101.
- The silent-slice risks at `bits[:g]` (line 140) and `model[5*q-g-s:5*q-s]` (line 209) are caught downstream by `realize`'s length check and by the in-range indices. This is acceptable.

## Findings

### Critical

None.

### Major

**M1. Wrong registry identifier: GF-445 is cited where GF-444 is meant** (note lines 1, 11, 47; also `notes/phase48/CHECKPOINT.md` line 21). In `docs/registry/GF.toml`, **GF-444** is "No macroscopic repeated factor in cross-radix Stoneham pre-clearing gaps", which is Phase 47 Theorem 1.2. **GF-445** is the gap dictionary and cross-level quintic, which is Proposition 5.1 and is used correctly by item 2. The matched-model obstruction being extended is **GF-446**. Registry identifiers are permanent, so the error would propagate into the registry entry.

**Repair:**
- Replace "GF-445" by "GF-444" on lines 1 and 11, and $K_{\rm GF445}$ by $k_0^{\rm GF\text{-}444}$ on line 47.
- Cite GF-445 explicitly for Proposition 5.1 in item 2, and GF-446 as the obstruction being extended.
- The orchestrator should correct the CHECKPOINT brief, which this review does not edit.

**M2. Undisclosed prefix alteration by every nontrivial translate** (lines 3–11 and 15; inherited from Phase 47 Theorem 4.1 / GF-446, which is my own baseline). Line 15 says "All lower layers, including their periodic term, are unchanged". That holds for the **numerators**, but readers will take it as a statement about **digits**, and there it is false. Section 1 above shows $\lfloor6^sx'_k\rfloor=\lfloor6^sx\rfloor+c$ with $1\le c\le2^s$ for every $z\ne0$. For the selected translates the changed block is $[\approx(\log_63)s,\,s)$, about $0.237q$ digits. Measured first differences are at shifts 47–49/80, 237/387 and 1177–1178/1921. The translates therefore do **not** preserve the level-$(k-1)$ cleared window $[q/5,s)$. The limitation's list of "shallow matched inputs" must say so: an argument that also used the true digits immediately before the gap is not covered by the arithmetic translates.

**Repair** (insert after line 21):
- State: "For $z\ne0$ the translate also changes the digits before $s$: $\lfloor6^sx'_k\rfloor-\lfloor6^sx\rfloor=\lfloor(\xi+2^q3^rz)/6^g\rfloor\in[1,2^s]$, because $2^q3^r>6^g$. For typical $z$ this alters about $s\log_62$ digits ending at shift $s-1$, including most of the preceding cleared window. 'Unchanged lower layers' refers to numerators only."
- Add to the theorem that the proof of the repeat exclusion reads only digits at shifts $\ge s$. Hence the **single-level digit splice** (the selected word on $[s,q-r)$, true digits of $x$ elsewhere) satisfies the same exclusion and agrees with $x$ on $[0,s)\cup[q-r,\infty)$. It is not of the form $A'/D$ plus the true tail, and no nontrivial translate can preserve the prefix.
- Add one script check that $\lfloor6^sx'_k\rfloor\ne\lfloor6^sx\rfloor$, plus the measured first differing shift.

### Minor

**m1. The theorem is elementary and effective; relabel it** (lines 3, 11, 47, 61). The argument on lines 55–61 needs only two ingredients: the union bound for $n\le F-h$, and the rational separation $3^{-e}\ge3^{-r}$ at the advanced start $n'\in[F,q)$, using $3\nmid A'$ from $r\ge1$. Together these already prove the full theorem. GF-444 and the Subspace Theorem are not needed. The threshold is explicit: it suffices that $h\le\eta q/2$ and $3^r(q+\tfrac25)<6^{\eta q/2}$.

**Repair:**
- Present the elementary route as the primary proof, with the label *Paper proof* and no external input.
- Give the explicit threshold.
- Keep the GF-444 route as a remark. It needs only $r\ge1$, whereas the elementary route needs $r=o(q)$.
- Any registry entry should then omit the Subspace input.

**m2. Hypotheses on $r$** (line 3). "$r=O(\log q)$" is stronger than either proof needs. The GF-444 route needs $1\le r\le g$, and the elementary route needs $r=o(q)$. $r=o(q)$ is also what gives $(g-r)/q\to\log_62$ on line 11. **Repair:** state $r=o(q)$, and record which route needs what.

**m3. The $r=0$ witness is far from sharp, and "for large $k$" is unnecessary** (lines 51, 73; script lines 145–147). The guard at $2q$ holds for all $k\ge1$, because $2\cdot36^q<5\cdot243^q$. In fact the cleared digits persist to about $\lambda q-\log_6q$. The DB02 copies at shifts 124 and 149 agree for exactly **237** digits, the last agreeing digit being at shift 385 ($s_4=387$), not just 62. **Repair:**
- Drop "for large $k$".
- Report the exact length 237, or keep 62 but call it a lower bound.
- Optionally add `check(...)` for the exact 237 with its terminating mismatch at shift 386.

**m4. The title claim depends on an uncertified variant** (lines 1, 53). "Absent throughout a Stoneham gap" is true only for the zero-depth variant on line 53. The theorem itself (line 3) gives omission on $[s,q-r)$ only. The variant also matches less: only $A'\equiv A_k$ mod $q$, with no 3-adic agreement. No script check exercises it. **Repair:**
- Either state the zero-depth variant as part (b) of the theorem, with its weaker matched data, or retitle to "…on the free part of a Stoneham gap".
- Add a finite check of the variant at $k=3,4$: reserved last digit $\ne v$, $3\nmid A'$, and the all-start scan.

**m5. Clarify the scope of item 2** (line 67). The injectivity only uses the next-suffix relation modulo $3^g$. The phrase "The quintic alone with an adjustable output has a different scope" does not tell the reader anything. **Repair:** say "If the next suffix may also change, Proposition 5.1 imposes no constraint on $z_k$ by itself; Barrier 5.2 shows the input histogram does not determine the output histogram."

**m6. The certificate's scope differs from the theorem's construction** (lines 45, 75). The theorem selects the lexicographically first good bit word for general $r$. The script verifies one SHAKE-256 word with $r=k$. The script also does not exercise the elementary inequality or the prefix digits $[0,s)$, and it computes digits only from shift $s$ onward (line 81: "true prefix" means from $s$). **Repair:** state these differences in the Finite certificate section.

**m7. Wording** (line 11). "the final prefix of that interval alone gives a count error $(g-r)/6$" should read: "the omitted digit occurs $0$ times on $[s,q-r)$ against an expected $(g-r)/6$, so the full-prefix count error changes by $(g-r)/6$ across that interval".

**m8. Provenance hash** (`CHECKPOINT.md` line 21). The checkpoint gives SHA-256 `240af07e8f…`. The reviewed file, which has LF line endings only, hashes to `fad00f20…7ac7b`. **Repair:** record the hash of the file that was actually run on Hail. My Hail runs used the file reviewed here.

## Required repairs before registration (summary)

1. **M1:** replace GF-445 by GF-444 at lines 1, 11 and 47; cite GF-445 for Proposition 5.1 and GF-446 for the extended obstruction.
2. **M2:** disclose the prefix change $\lfloor6^sx'_k\rfloor-\lfloor6^sx\rfloor\in[1,2^s]$. State that the single-level digit splice preserves $[0,s)$ while satisfying the same exclusion. Add a script check.
3. **m1, m2:** make the elementary, effective proof primary with the label *Paper proof*, no external input and hypothesis $r=o(q)$.
4. **m3–m8:** make the textual and certificate alignments listed above.

None of these changes the main mathematical conclusion: matched free-skeleton translates omitting a prescribed digit pair on $[s,q-r)$ can satisfy the full GF-444 cross-clearance repeat exclusion. This resolves the open item recorded in Phase 47 §4 and §7.4 for $r\ge1$, at the digit level. The digit law of the actual gaps remains **Open**. No benchmark status changes follow. These are a paper proof and finite measurements only. Cross-model review is not independent human peer review.

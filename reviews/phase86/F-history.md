# Phase 86 F · replacement, history and literal-orbit review

**Verdict: Accept.** I found no mathematical error in the pinned
replacement threshold, denominator asymptotics, coprime sieve, strict
integer test, common-history construction, reset obstruction, or the
separate literal-orbit argument. No source repair is required. The
results remain **Paper proof**, with the explicitly marked **External
input** dependencies and separate **Finite certificate**. They do not
prove the LS-46 positive-fraction count, positive binary digit
frequencies, or infinitely many ternary ones. This cross-model review
is not independent human peer review.

## Exact pins and scope

- Reviewed commit: `87efe44589c80641b1c4c78ce5b740bf2dc124bf`
  (`Clarify literal count scope and history budget`), commit tree
  `2b642e2b5aa7765f16c771f9f0e4cf96d6c49a06`.
- Comparison commit: `f382eead6fd8dce7096cdd0c651ede368664f487`.
- `notes/phase86/Logarithm` has tree
  `0539cb6486800ed474bd54c6005b5761b247096b` at both commits; the
  requested directory diff is empty.
- Reviewed blobs: `Interface.md`
  `de3b7e3edbf36249d364935db37dabd6bbe04f42`, `Literal.md`
  `128aeb901fc1672dc6d8719ba0400351dc40b867`, `README.md`
  `99756759628e6ce8cae6f97143dff3791218e8af`, `checker.py`
  `b8fe78ff59030aee8c486028a14cec54b2dd6858`, and
  `expected_output.txt` `6c916f9e3d1711c61efdd393b79d307f9d08e5be`.
- I read `AGENTS.md`, the dispatch's execution/review rules, F1–F3,
  and J1's two-mode clean-directory replay requirement. I independently
  challenged the argument rather than treating the finite examples as
  asymptotic evidence.

## F1 · replacement threshold and exact denominator growth

### Strict interval and integer test — Pass

Restoring the literal block gives the head \(H_q(t)+h/D\), where
\(D=Q_q/q^u\). The two strict tail inequalities are equivalent to

~~~math
h/D\in(d-H_q(t)-c_qF,\ d-H_q(t)-F),
~~~

so the displayed \((L,H)\) and \(\Delta=(c_q-1)FD\) are exact, including
position. The integer range \(\lfloor L\rfloor+1,\ldots,\lceil H\rceil-1\)
is correct at integral endpoints. When \(\Delta\le1\), an integer in
the interval is a nearest integer to the midpoint and its distance is
strictly below \(\Delta/2\); ties and endpoints are handled correctly.
The final gcd test is necessary and sufficient for the replacement to
retain denominator \(Q_q\).

### Reduced denominators — Pass

The first-maximizer rule makes the binary peak unique through \(J\), and
the terminal ternary peak is unique at \(M=3^j\). Thus the native
valuations are \(s+v_q(s)\), without requiring \(J=T\). For a prime
\(p>\sqrt s\), reduction of \(pH_q(s)\) leaves precisely the indices
\(lp\), and Fermat's theorem converts \(q^{lp}\) to \(q^l\); on the
ternary grid \(l\) is odd. The exceptional primes therefore divide
numerators of short positive sums. Discarding primes up to \(s^{2/3}\)
and summing the \(O(v)\) numerator bounds for \(v<s^{1/3}\) costs
\(O(s^{2/3})\), as claimed. The clearing denominator supplies the
matching upper bound. Consequently

~~~math
log Q_q=(1+log q)s+o(s)
~~~

at both starts. The same prime-survival argument also justifies the
later lower bound \(log Q_i\ge i-o(i)\) at arbitrary large cuts; it does
not rely on a native valuation maximum there.

For \(D_q=Q_q/q^{u_q}\), the large common surviving primes give
\(log G\ge M+o(M)\). Conversely, non-native primes in the gcd divide
\(L_M\); \(Q_3\) is odd and the 3-part of \(Q_2\) is only logarithmic.
Hence \(log G=M+o(M)\), uniformly in the allowed native protections.

### Coprime count and transition — Pass

Every prime dividing \(Q_q\) but not \(q^u\) excludes exactly one
residue class for \(h\); every other prime excludes none. Splitting at
\(\sqrt s\) gives \(r=o(s)\). Inclusion-exclusion has at most one open-
interval rounding error for each of the \(2^r\) intersections, proving
the stated exact-count approximation and the lower bound involving
\(\Delta 2^{-r}-2^r\).

Substitution of the denominator and first-term tail formulas gives the
printed \(log\Delta\). On the wide side \(w log q\le(1-\epsilon)s\),
one also has \(t=O(s)\), so all logarithmic terms are uniform and the
surviving count is \(exp(s-w log q+o(s))\). On the short side the width
is exponentially small and there is at most one candidate; the text
correctly does not infer nonexistence. The width transition is
therefore not mislabeled as an exact existence threshold.

With External input K, a pass implies
\(|d-a-h/D|<(c_q-1)F\). The lower-bound negative logarithm is
\(2s+(s-u)log q+\delta log D+o(s)\), while the tail supplies at least
\(t log q-O(1)\). Taking \(\delta\) small after fixing \(\epsilon\)
excludes every candidate when \(w log q\ge(2+\epsilon)s\). The fixed-
and subexponentially-varying-\(d\) denominator clearings are valid.

For LS-46, \(U-J=J/12+O(log J)\) and \(R-M=M/12+O(1)\). Full binary
native protection remains on the wide side. Ternary protection with
\(u_3/M\) uniformly below \(1/log3-1/12\) also remains wide. This is a
genuine extension of the particular \(\lfloor s/12\rfloor\) choices in
LS-46/BA-337, for both targets, not an improvement of the initialized
count.

## F2 · simultaneous history, word prescription and resets

### Common displacement and all-cut sieve — Pass

For \(D_i=Q_i/b_i\), integrality of every \(\lambda D_i\) is equivalent
to integrality of \(\lambda G_*\), where \(G_*=gcd_iD_i\). Thus
\(\lambda=m/G_*\) is the correct intersection of grids, and the displayed
numerators and gcd tests are exact. Literal initialization forces
\(\lambda=0\); exact recurrence without initialization forces only a
rational shift. Overlapping shrinking intervals make fixed shifts on
the two grids agree, including after the last of boundedly many resets.

In the all-cut construction, \(B\) divides every fully protected
\(D_i\). For \(p\mid B\), the forbidden class is exactly
\(m\equiv-(B/p)pH_q(i)\pmod p\). At primes outside \(B\), the literal
numerator remains a unit. Each prime contributes \(O_C(K_0)\) classes
across all retained cuts because the short residue changes only when a
new multiple enters. The sieve error and prime-sum estimates suffice:
with \(K_0=\lfloor\sqrt{log M}\rfloor\), the excluded fraction tends to
zero in intervals of exponentially large length.

The middle-half cylinder has
\(B2^{-L}/2+O(1)\) consecutive numerators. Since
\(log B=M+o(M)\), every word is obtained when
\(L\le(1-\epsilon)M/log2\). Both final tails are \(o(2^{-L})\), so the
word survives simultaneously on the translated endpoint and both LS-46
heads. Conversely there are at most \(G=exp(M+o(M))\) shifts modulo one,
so universal prescription fails for
\(L\ge(1+\epsilon)M/log2\). The review agrees with the stated scope:
this says nothing about a particular word above the boundary or at
equality.

### Reset obstruction and worst-case controls — Pass

Under the contrary small-error hypothesis, restrict to
\(L=\lfloor(2+\beta)M/log2\rfloor\) with
\(0<\beta<min(\gamma,3log2-2)\). Both normalized numerator errors and
literal tails remain uniformly negligible after multiplication by
\(k2^n\), \(n<L\). A zero-hit outcome therefore puts the old translated
orbit below \(1/4\) at every such start, even if the failing head varies
with \(n\). Distances then double, yielding approximation of \(a\) by a
denominator \(kG\) within \(O(2^{-L})\). K with empty prime set and
sufficiently small excess gives the contradiction. The condition
\(L<3M\) is correctly imposed.

The conclusion is the stated normalized-error lower bound
\(exp(-(2+\gamma)M)\), not an unjustified seam-hit lower bound. Bounded
numerator errors, and more generally the stated sum of normalized block
errors, cannot maintain zero hits. At new cuts the denominator lower
bound is strong enough that \(O(M)\) errors of size \(exp(o(M))\) in
numerator units fit the forbidden budget for small \(\gamma\). Exact
recurrence between scales therefore requires a reset at every late
zero-hit step; boundedly many resets cannot suffice. The separate
unconditional doubling argument after the last reset is also valid.

The extreme controls are quantified correctly. Choosing the translated
endpoint within \(2^{-M}/64\) below \(d\) leaves perturbation below
\(3/128\), plus a vanishing tail, for \(k2^n\) with \(k=1,3\) and
\(n<M\). This produces \((0,0)\) for \(d=1\) and \((M,0)\) for \(d=1/3\).
The corrected endpoint is \(a+\lambda\), not the rational \(d\), and
initialization is not preserved.

### LS-46, GF-545 and BA-294 comparison — Pass

The new construction goes beyond LS-46 by preserving exact updates and
reduced denominators through a finite collection of adjacent cuts, while
LS-46 replaces the two heads independently at one scale. GF-545 freezes
projected signed congruences and valuations of a moving packet; BA-294
keeps reduced scaled denominators with fixed sparse series. The present
construction preserves both unscaled grid histories and all intermediate
reduced denominators, but not GF-491's anchored non-native residues.
K is correctly applied to the fixed \(a\) after clearing the moving
rational denominator, rather than to a moving origin requiring a uniform
threshold. I found no overstated barrier or priority claim.

## Separate literal-orbit review

**Verdict: Accept.** The unconditional simultaneous visit theorem and
its conditional strengthening are on the unchanged \(ln2\), not on the
surrogate heads.

- The recurrence gives \((c_1,c_2,c_3)=(2/5,7/17,106/257)\). If
  \(y_n\ge c_r\) with \(c_r>1/3\), then
  \(\|3\cdot2^na\|=3y_n-1\le y_n\), so the simultaneous threshold is
  \(3c_r-1\), including \(61/257\) at depth two. Using depth \(r+1\) for
  the finite heads leaves a fixed strict margin over the depth-\(r\)
  threshold, absorbing their uniformly vanishing errors.
- The two-step return has the correct affine conjugacy. A length-\(m\)
  one-branch sampled run gives approximation with denominator \(D2^v\)
  and error \(O_r(2^{-v-s(m-1)})\). There are finitely many centers at
  fixed depth, hence a common fixed \(D\). The arithmetic estimate yields
  \(v+sm\le\nu v+O_r(1)\). Bounding at most \(2r+2\) runs and the final
  incomplete sample gives the stated fixed-ratio no-hit interval bound.
  Disjoint geometric intervals prove \(\gg_r log N\); with S, choosing
  \(\nu\) after the target ratio proves every fixed proportional-window
  conclusion and divergence after division by \(log N\).
- The unconditional integral estimate is correctly normalized. Its
  upper tail is controlled by \(2e(3-2\sqrt2)<1\), and the lower kernel
  and \(|A|\le6^p\) bounds give \(Q^{-6}\) eventually. External input S
  applies with the fixed primes of \(2D\), giving every fixed \(\nu>1\).
- The LS-46 transfer constants check: the prefix supplies
  \(A_N(ka)\ge(\eta/3)(1/8-o(1))\), hence
  \(liminf E_N\ge\eta/(12k)\) and lower frequency at least
  \(\eta/(48k)\) for each bit. The all-classes constant row is correctly
  excluded from the proper-union event.
- The odd-part multiplicities, residual bound, seam-floor correction,
  adjacent-start drop, and the \(n=34,35\) two-group cancellation are
  consistent with the exact formulas. The remaining positive-liminf
  inequality is sufficient and is not asserted proved.
- The ternary test has strict interior margins and tail error strictly
  below either margin. Under S the eventual converse follows from the
  smooth-denominator bound; unconditionally the \(Q^{-6}\) estimate
  gives the stated \(3^{-5n-6}>2\rho\) clearance. No unbounded-pass
  claim is made.

## Original-source external-input audit

Both original v1 PDFs were accessible and their hashes matched the
project pins.

1. **K:** Shawn Krisman, *Ridout's theorem for logarithms of rational
   numbers: the denominator form*, Hexagon `2612.00577v1`, Theorem 1.1,
   p. 2, (1.1), PDF SHA-256
   `32ca15f27bbeca3a681b3a15ad76a6c177ddc1bd0f7b209878d9dd6a0fa78b1e`.
   The source allows \(x=u log s+v\) with rational \(u\ne0,v\), positive
   rational \(s\ne1\), every finite prime set \(D\), and every
   \(\epsilon>0\). For all sufficiently large integer \(q\) and every
   integer \(p\), without reduction, it gives
   \(|x-p/q|>s_D(q)q^{-2-\epsilon}\). This exactly covers the uses with
   \(x=d-a\) or \(a\), denominators \(D,G,kG\), and empty or singleton
   prime sets. It does not supply a uniform theorem for a moving origin,
   and the notes do not use it that way.
2. **S:** Krisman, *The base-b irrationality exponent of the logarithm
   of a rational number is one*, Hexagon `2612.00426v1`, Theorem 1.2,
   p. 2, PDF SHA-256
   `07cd587c93d3ac4f8d9ab05e5a5956a231908aa44b0b08fcf0b231988ea1d07f`.
   The source gives \(|x-p/q|>q^{-1-\epsilon}\) for all sufficiently
   large \(S\)-smooth \(q\) and all integers \(p\). The uses with fixed
   primes of \(2D\), denominators \(D2^p\), and denominators \(3^{n+1}\)
   respect that smoothness restriction. The separately pinned Lean
   `StatementB` at repository commit
   `7c531763a45e8d40ad13b902afd3579614e035c6` has the same scope.

These are unrefereed external inputs, not new kernel verification by
this phase. The source pages also disclose primarily AI-generated text;
that disclosure is not a substitute for human peer review.

## Exact finite replay

I transferred the pinned LF blobs privately to a newly created Hail
temporary directory, ran both required modes there, compared both output
streams independently with the expected file and with each other, and
removed the directory. Hail used Linux x86_64 CPython `3.14.4`.

~~~sh
python3 -I -B checker.py > normal.out 2> normal.err
python3 -I -B -O checker.py > optimized.out 2> optimized.err
cmp normal.out expected_output.txt
cmp optimized.out expected_output.txt
cmp normal.out optimized.out
~~~

Both Python exit codes and all three comparison exit codes were zero;
both stderr files were empty. Each stdout was 733 bytes with SHA-256
`959d1adc7a099b401e835aacc474704b26eaedb496f2c71656435a6a84e30c37`.
The pinned source SHA-256 values were
`4ddc0c66791274c99cf833c0173b255cfad3d9e33ee3f75dd4f05d6752654773`
for `checker.py` and
`959d1adc7a099b401e835aacc474704b26eaedb496f2c71656435a6a84e30c37`
for `expected_output.txt`. The output includes the 70/5,096 and 10/1,632
strict narrow-window outcomes, literal counts 57/65 and 180/187, and
both 1,683-cut history controls with the printed next-scale hits.
The custom `check` function remains active under `-O`; no assertion-
based validation is used.

## Repairs and remaining open steps

**Required repairs:** none at the reviewed pin.

The next mathematical step remains the initialized positive-liminf
count in `Literal.md` §3, or another genuinely initialized estimate
giving one fixed LS-46 multiplier and one fixed \(\eta>0\) eventually.
The relaxed-head simulations do not supply it and the stated stop rule
is warranted. The separate ternary goal still needs unboundedly many
strict interior passes. Equality in the word-length threshold,
individual words above it, and a positive fraction of seam hits remain
unresolved. No normality, nonnormality, discrepancy, benchmark-status,
or new Lean-verification claim follows from this review.

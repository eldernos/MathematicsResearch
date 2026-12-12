# Phase 54 Lean formalization

The module uses Lean 4.36.0 and Mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Its three results are the A16 convolution bound and transfers, the universal quaternary dichotomy for \(x\) and \(9x\), and the upper-side ternary floor and run cap for Euler’s number. [Lean module](../../NormalityChecker/Phase54ArithmeticCertificates.lean)

## A16 quadratic certificate

Write \(M=\sum_{i\in S}w_i\), with \(S\) finite, \(w_i\ge0\), and \(x_i\in[0,1]\). For a test \(f\), let \(P(f)=\sum_{i,j\in S}w_iw_j f(x_i+x_j)\) and let \(G_N(f)=N^{-1}\sum_{j=0}^{N-1}f((j+1/2)/N)\). Write \(B=1118609/1000000\).

- **`atomic_approx_dominating_1118609`.** If \(\int_0^1 f(t)\,dt\le P(f)+10^{-6}\) for every globally nonnegative continuous test with supremum and Lipschitz constant at most \(10^9\), then \(M^2>B\).
- **`atomic_midpoint_dominating_1118609`.** Let \(N\ge7\) and let \(E(f)=\sum_{j\in T}v_j f(y_j)\) for finite \(T\), \(v_j\ge0\), and \(y_j\in[0,2]\). If \(G_N(f)\le P(f)+E(f)\) for every \(f\) nonnegative on \([0,2]\), then \(M^2+4E(1)>B\).
- **`finite_additive_two_basis_1118609`.** If \(A\subseteq\mathbb N\) is finite and every \(0\le m\le n\) is a sum of two members of \(A\), then \(n+1<(500000/1118609)(|A|^2+4|A|)\). The proof uses the exact midpoint theorem and includes the small grids \(n+1<7\).
- **`finite_additive_two_basis_1118609_coefficient`.** \(500000/1118609<447/1000\).
- **`binaryOnes_eventually_strict_1118609_of_interval`.** Let \(a:\mathbb N\to\mathbb Z\) satisfy \(a(0)=0\) and \(a(i)\ge0\), and let \(\kappa>0\). Put \(S_a(N)=\sum_{1\le i\le N}a(i)\) and \(P_a(v)=\sum_{k=1}^v\sum_{i+j=k}a(i)a(j)\). Suppose that for every \(\epsilon>0\) there are \(D,P\ge0\) such that for all \(u\le v\le N\),
  \[
  \kappa(v-u)\le P_a(v)-P_a(u)+\epsilon N+D S_a(N)+P.
  \]
  Then eventually \(\sqrt{B\kappa}<S_a(N)/\sqrt N\). The proof rescales the weighted binary atoms by \(\sqrt\kappa\) and uses interval-to-test transfer.

The 16 rows come from `python -I -B scripts/phase54_w2_ex_q_astra.py --lean`. A16 exceeds A7’s \(1112129/1000000\) and Phase 53’s \(111/100\). `a16_sector_check` covers all \(4^4\) quadrant tuples on Fourier numerators \(8,16,24,32\). The proof reuses the Phase 53 trigonometric enclosure, convex interpolation, quadrature, Fourier projection, midpoint comparison and weighted-pair lemmas. `a16_mesh_bounds` checks the rounded integer right-hand sides once per row and envelope, and the three mesh proofs check the resulting integer sample inequalities on the \(1/256\) mesh. It checks 258 difference samples, 514 residual samples and 514 negative-residual samples per row, including the extra interpolation endpoints. [Coefficient export and carrier](../../scripts/phase54_w2_ex_q_astra.py) · [Wave II derivation, §5](w2-ex-q-conv-astra.md) · [Phase 53 Lean carrier](../../NormalityChecker/ClassicalDigitObstructions.lean)

**Non-vacuity.** The approximate-domination witness uses unit atoms at \(0\) and each midpoint of the \(10^{15}\)-cell grid. The pairs with first coordinate \(0\) dominate the midpoint average, and the \(10^9\)-Lipschitz bound gives an integral-to-grid error at most \(10^{-6}\). The exact midpoint witness uses the seven-cell grid and an empty error measure. The finite-basis witness is \(A=\{0,\dots,6\}\), \(n=6\), with the pairs \((0,m)\). The binary witness is \(a(0)=0\), \(a(i)=1\) for \(i>0\), \(\kappa=D=1\) and \(P=0\). The partial convolution sums are nondecreasing and \(S_a(N)=N\).

## Quaternary carry theorem

`Base4DigitRecurrent x d` means that the greedy digit \(\lfloor4\{4^nx\}\rfloor=d\) occurs at arbitrarily large shifts \(n\). `HasThreeBase4RecurrentDigits x` asserts this for three pairwise distinct digits in \(\{0,1,2,3\}\).

- **`base4_three_recurrent_or_nine_mul`.** For every irrational \(x\in\mathbb R\), at least one of \(x,9x\) has three distinct recurrent quaternary digits.
- **`base4_three_recurrent_e_or_nine_mul`, `base4_three_recurrent_pi_or_nine_mul`, `base4_three_recurrent_sqrt_two_or_nine_mul`, and `base4_three_recurrent_golden_ratio_or_nine_mul`.** The same disjunction holds for \(x=e,\pi,\sqrt2,(1+\sqrt5)/2\), respectively.

For each of 36 ordered alphabet pairs, `base4_carry_certificate` checks the graph that enumerates the nine possible carries and the allowed input and output digits. The carry update is \(h'=4h+e_i-9d_i\). The checked rank counts states reachable in at most nine steps. Every edge weakly decreases this rank, and an edge preserving rank determines its next carry and input digit uniquely from its source. On an infinite avoiding path the rank stabilizes. Two carries then repeat, forcing identical future digits. The difference of the corresponding fractional shifts would grow by a factor of four per step unless it were zero. Equal fractional shifts make \(x\) a quotient of an integer difference of floors by a nonzero difference of powers of four. [Wave I carry argument, §3](w1-pi-linked-bbp-astra.md)

**Non-vacuity and dependencies.** The module checks an explicit irrational input \(\sqrt2\) and gives three further unconditional constant instances. Euler’s irrationality uses the existing Padé integer-avoidance lemma. The other irrationality proofs use Mathlib’s results for π and square roots of primes. The \(\log 2\) specialization requires a formal irrationality proof for that constant. [Padé irrationality lemma](../../NormalityChecker/ClassicalDigitObstructions.lean)

## Euler’s ternary upper side

- **`euler_ternary_upper_floor_seven_halves`.** For every \(\epsilon>0\), eventually in \(n\), every integer \(p>3^ne\) satisfies \(3^n(p-3^ne)>7/2-\epsilon\).
- **`euler_ternary_round_up_dist_floor_seven_halves`.** For every \(\epsilon>0\), eventually in \(n\), if \(\{3^ne\}\ge1/2\), then \(3^n\|3^ne\|>7/2-\epsilon\), where \(\|\,\cdot\,\|\) is distance to the nearest integer.
- **`euler_ternary_two_run_le_sub_two`.** Eventually in \(n\), if the \(H\) greedy ternary digits starting at position \(n+1\) are all \(2\), then \(H\le n-2\).

The proof combines `euler_smooth23_floor_five_halves` with the signed half-integer Padé approximation. For odd coordinates, `ternary_odd_coordinate_mod_four` uses the existing denominator ratio modulo eight to give \((-1)^jab\equiv1\pmod4\) at \(q=3^n\). Even coordinates give \((-1)^jab\equiv0\pmod4\). A counterexample to the upper-side bound would force \(-7<(-1)^jab<-4\), excluding both cases. A run of at least \(n-1\) twos would put the upper scaled error at most \(3\). [Wave I sign calculation, §4](w1-e-euler-astra.md) · [Phase 53 smooth-denominator and run lemmas](../../NormalityChecker/ComplementaryRadixBounds.lean)

**Non-vacuity.** The integer \(\lfloor3^ne\rfloor+1\) satisfies the upper-side hypothesis at every \(n\). The explicit bounds on \(e\) verify both \(\{e\}\ge1/2\) and the one-digit run \(2\) at zero shift. The run hypothesis also holds with \(H=0\) at every shift.

## Hail verification

**Kernel-verified.** The target build, standalone kernel replay, and axiom audit all passed.

A local replay of `python -I -B scripts/phase54_w2_ex_q_astra.py --lean` matched all 16 stored coefficient rows and quadrant prefixes. The source uses LF line endings.

Hail used the checkout at `~/phase38-full-gate` with base `32ce98834966`.

- `lake build NormalityChecker.Phase54ArithmeticCertificates` exited 0 in 730 seconds, with zero warnings and zero errors.
- `lake env leanchecker NormalityChecker.Phase54ArithmeticCertificates` exited 0 in 646 seconds.
- `lake env lean --stdin` with `#print axioms` exited 0 for 28 declarations, including all 13 public theorems and both public definitions. The audit found only `propext`, `Classical.choice`, and `Quot.sound`. The source scan found zero instances of `sorry`, `admit`, `axiom`, `native_decide`, or `Lean.ofReduceBool`.

The SHA-256 of `NormalityChecker/Phase54ArithmeticCertificates.lean` matched between the local workspace and Hail.

`7707e99747292995e99de6cdcf639498b1ac55276f2d2dfe9e32061641fd369b`


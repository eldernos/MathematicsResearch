# Phase 45 Campaign II · Track C · Collective carry and finite native families

The Phase 44 four-family identity for binary \(\ln 2\) reduces simple normality to one signed carry average. A finite threshold test controls this average directly. At the arithmetic level, the exact reset criterion extends to compatible composite axes. Seed-dependent positive weights can put **all** the weight of a large prime seed in a reset packet, with a positive correction on a companion seed. Bounded denominator catalogues at zero offset face a sharper coverage barrier. For the native logarithm sums, explicit exponential enclosures give discrepancy transfer for moving rational prefixes and identify the uniform estimate needed to pass from normal smooth subseries to the full sum.

New proved statements below are **Paper proof**. **Conditional** marks distributional conclusions for a native sum under an additional hypothesis. **Finite certificate** marks bounded exact computations. Existing Lean results are cited as inputs. Cross-provider AI review is not independent human peer review.

## 1. Native families and component laws (C1)

**Theorem 1 (native identities).** Use \((b,p,a)=(2,3,1)\) on all positive indices and \((3,5,2)\) on positive odd indices. Write \(D\) for the corresponding index set. For a native seed \(m\) with \(p\nmid m\), set

\[
L_b(k)=\frac{a}{k b^k},\qquad U_b(m)=\sum_{j\ge0}L_b(mp^j)
=\frac{a}{m b^m}+\frac{a}{m}\alpha(b^m,p),
\qquad \alpha(B,p)=\sum_{j\ge1}\frac{1}{p^j B^{p^j}}.
\]

In each radix \(\ln 2=\sum_{k\in D}L_b(k)=\sum_{m\in D,\ p\nmid m}U_b(m)\). In binary use the following ordered owners.

1. \(A\) owns \(m=1\).
2. \(R_1\) owns \(m=8\cdot5^j\) for \(j\ge0\).
3. \(R_2\) owns \(m=sg\) with \(g\in G=\{5,20,7,28,10,35,14\}\), \(\gcd(s,210)=1\), and \(3^r\le s<(21/20)3^r\) for some integer \(r\ge0\).
4. \(R_3\) owns all remaining seeds.

In ternary use \(\widetilde A\) for seed 1, \(\widetilde R_1\) for seeds \(m>1\) supported on \(\{7,11\}\), and \(\widetilde R_2,\widetilde R_3\) for the remaining seeds congruent to 1 and 3 modulo 4 respectively. Both identities hold with every common native-index cutoff. The binary and ternary cores are \(1/2+\alpha(2,3)\) and \(2/3+2\alpha(3,5)\).

*Proof.* Integrate \((1-z)^{-1}\) from 0 to \(1/2\) and \(2/(1-t^2)\) from 0 to \(1/3\), using uniform convergence of the geometric expansions on the integration intervals. The antiderivatives give \(-\log(1-1/2)=\log 2\) and \(\log((1+1/3)/(1-1/3))=\log 2\). The unique inverse to \((m,j)\mapsto mp^j\) strips the exact \(p\)-power, preserving oddness when required. For the binary packet owner the part of \(sg\) supported on primes dividing 210 equals \(g\). These seeds have \(v_2(m)\le2\), whereas the \(R_1\) seeds have \(v_2(m)=3\). The ternary residual classes partition the odd complement. Finite fibers partition each cutoff and absolute convergence passes the identity to the sums. [Phase 44 decomposition](../phase44/w1-finite-family-sol.md) · [GF-306](../../docs/registry/GF.toml)

**Corollary 2 (component normality and a discrepancy bound).** Every single native ray is normal in its radix, as are \(A,R_1,\widetilde A\). The ternary smooth remainder satisfies \(D^+(\widetilde R_1)\le 5/6\). In binary, \(R_3\) contains three disjoint normal subseries given by seed \(2\), seed \(4\), and the set of seeds \(2^j\) for \(j\ge4\).

*Proof.* Apply the repository Stoneham power theorem at exponent one to \(\alpha(b^m,p)\), since \(p\) is an odd prime coprime to \(b^m\). Apply rational affine invariance and passage from normality in \(b^m\) to normality in \(b\). The latter is an **External input** from the base-power equivalence. For \(R_1\) apply LS-01 to support \(\{3,5\}\) in radix \(2^8\), then scale by \(1/8\) and pass to base 2. For \(\widetilde R_1\) subtract the \(\{5\}\)-support series from the \(\{5,7,11\}\)-support series, both with coefficient 2. The retained mask contains every positive power of 7. Apply MW-02 at \(p=7\) with pole order one, constant numerator 2 and exponent gap one to obtain \(1-1/(7-1)=5/6\). Among the positive powers of two, \(8\) belongs to \(R_1\), and each \(R_2\) template has an odd factor greater than 1. Thus \(2,4\) and \(2^j\) for \(j\ge4\) belong to \(R_3\). Seeds \(2\) and \(4\) each give a single ray. The \(j\ge4\) subseries is \(1/16\) times the \(\{2,3\}\)-support series in radix \(2^{16}\). Use LS-01 and base-power transfer again. [Stoneham power theorem](../../NormalityChecker/StonehamPolynomial.lean) · [Affine transfer](../../NormalityChecker/ExpansionArchitecture.lean) · [LS-01](../../docs/registry/LS.toml) · [MW-02](../../docs/registry/MW.toml) · [Maxfield's proof of Pillai's theorem](https://msp.org/pjm/1952/2-1/pjm-v2-n1-p04-p.pdf)

## 2. Collective carry and threshold balance (C2)

For radix \(b\ge2\) define \(t_n(Y)=\{b^nY\}\) for \(n\ge0\) and \(d_{n+1}(Y)=\lfloor b t_n(Y)\rfloor\). This is the greedy convention, including at integers. Use all starting shifts \(0\le n<N\). Write \(D_N(Y)\) for the supremum of the absolute difference between empirical mass and length over half-open circle arcs for these phases.

**Theorem 3 (exact multicomponent transfer).** Let \(X=A+\sum_{i=1}^s Y_i\), \(u_n=t_n(A)\), \(v_n=\sum_i t_n(Y_i)\), \(c_n=\lfloor u_n+v_n\rfloor\), and \(e_n=v_n-c_n\). Set \(\rho_n=\{v_n\}\). Then

\[
t_n(X)=u_n+e_n,\qquad e_n=\rho_n-1_{\{u_n+\rho_n\ge1\}}.
\]
\[
\sum_{n=h}^{h+N-1}(d_{n+1}(X)-d_{n+1}(A))
=(b-1)\sum_{n=h}^{h+N-1}e_n+e_h-e_{h+N}.
\]

There is a word-level identity for each length \(\ell\ge1\):

\[
\lfloor b^\ell t_n(X)\rfloor
=\bigl(\lfloor b^\ell u_n\rfloor
+\lfloor b^\ell(\{b^\ell u_n\}/b^\ell+\rho_n)\rfloor\bigr)\bmod b^\ell.
\]

The total carry is the sum of the sequential integer carries in any order of adding the \(Y_i\). The phase defects are additive along the same chain of partial sums.

*Proof.* Fractional part discards the sum of integer parts. Subtract \(\lfloor v_n\rfloor\) before taking the last carry to get the indicator formula. The digit recurrence \(d_{n+1}(Y)=b t_n(Y)-t_{n+1}(Y)\) gives the sum by telescoping. For words expand \(\lfloor b^\ell(u_n+\rho_n)\rfloor\) and reduce modulo \(b^\ell\). For successive additions, the recurrence for each partial phase is the old phase plus the next phase minus its pair carry. Summing the recurrence gives \(u_n+v_n\) minus the sum of pair carries. The final phase lies in \([0,1)\), so this sum is \(c_n\). Phase defects add by telescoping the partial phases.

**Corollary 4 (balance tests).** If \(A\) is simply normal in radix 2, simple normality of \(X\) is equivalent to \(N^{-1}\sum_{n<N}(v_n-c_n)\to0\). More generally, if this average converges, the digit mean differs from the core mean by \((b-1)\lim N^{-1}\sum_{n<N}e_n\). In radix 3 with a simply normal core, simple normality requires and is implied by zero mean defect and zero limiting net change in middle-bin mass:

\[
\frac1N\sum_{n<N}\bigl(1_{[1/3,2/3)}(t_n(X))-1_{[1/3,2/3)}(u_n)\bigr)\longrightarrow0.
\]

*Proof.* Since \(e_n=t_n(X)-u_n\), \(|e_h-e_{h+N}|\le2\). The binary mean equals the one-frequency. In ternary, if \(f_1\to1/3\) and \(f_1+2f_2\to1\), then \(f_2\to1/3\), and the complementary \(f_0\) has the same limit. The converse follows from the three frequencies. For example, \(X=1/2\) in ternary has exactly the required mean with middle-bin mass 1.

**Proposition 5 (finite collective threshold bound).** Take a partition of \([0,1)\) into bins \(J_i=[l_i,r_i)\) of maximum width \(\Delta\). On the shifts with \(\rho_n\in J_i\) let \(w_i\) be their proportion. Define

\[
B_N(i,t)=\frac1N\#\{n<N:\rho_n\in J_i,\ u_n\ge1-t\}-t w_i .
\]

Then the mean of \(e_n\) lies between \(-\Delta-\sum_i B_N(i,r_i)\) and \(\Delta-\sum_i B_N(i,l_i)\). This controls the signed collective error directly.

*Proof.* For those shifts, the threshold indicator for \(\rho_n\) lies between the indicators for \(l_i\) and \(r_i\), and the mean contribution of \(\rho_n\) lies between \(l_i w_i\) and \(r_i w_i\). Subtract the bounds and use \(\sum_i w_i=1\).

**Conditional (native carry).** If the two endpoint error sums in Proposition 5 tend to zero on each partition in a sequence with mesh tending to zero, binary \(\ln 2\) is simply normal. A stronger sufficient condition is a limiting joint law \(\mathrm{Leb}\otimes\nu\) of \((u_n,\rho_n)\) on the square. Choose partitions with interior endpoints outside the atoms of \(\nu\). Every threshold rectangle is then a continuity set in the relative topology of the square, so the carry rate at an endpoint \(t\) equals \(t w_i\) in the limit. If the sum orbit is viewed on the circle, translation of Lebesgue measure by each \(\rho\) also gives full normality from this joint law. For rational aggregate remainder, phases are eventually periodic. The core is uniform on each progression by base-power normality and shifting the initial point, so the same threshold counts hold. The joint law for the native remainder is **Open**.

**Example 6 (strict collective gain).** For a binary normal \(0<A<1\), split its digits into the zero-filled even and odd positions, of values \(H,K\). They have one-frequency \(1/4\) each because \(A\) is simply normal along each progression modulo 2. Put \(Y_1=H-K\) and \(Y_2=K-H\). The two individual outputs \(A+Y_i\) are \(2H,2K\), so each defect has mean \(-1/4\). Adding the two individual absolute mean errors gives \(1/2\). The collective defect vanishes pointwise because \(Y_1+Y_2=0\). Adding 1 to each remainder makes the components positive and preserves these statements. This example uses digit masks of the core. The finite native measurements in §7 test collective and individual mean errors on the same shifts.

## 3. Weighted and composite reset criteria (C3)

Write \(v_r(x)\) for the rational or \(r\)-adic valuation at a prime \(r\), with \(v_r(0)=+\infty\). An \(r\)-integral rational has nonnegative valuation. Take an integer axis \(h\ge2\) coprime to \(b\), all of whose prime factors are odd. Put \(d_r=\operatorname{ord}_r(b)\) for each \(r\mid h\), and assume \(d_r\mid h-1\). For finitely many distinct \(h\)-free seeds \(m\) (meaning \(h\nmid m\)), rational weights \(w_m\) integral at each \(r\mid h\), and offsets \(d_m\ge0\), put \(e_m=mh^{d_m}\), \(L=\min e_m\), and \(U=\max e_m\). Include the native factor \(a\) separately and assume it is a unit at these primes.

**Theorem 7 (exact reset test).** Assume each weight \(w_m\) is \(r\)-integral for every prime \(r\mid h\). Let \(\omega_r\) be the unique \(d_r\)-th root of unity in \(\mathbb Z_r\) congruent to \(b^{-1}\) modulo \(r\). Define \(S_r=\sum_m w_m\omega_r^{e_m}/e_m\). The \(k\)-th completed diagonal \(\sum_m w_m L_b(e_m h^k)\) is \(r\)-integral exactly when \(v_r(S_r)\ge k v_r(h)\). Thus all layers are integral at every \(r\mid h\) exactly when each \(S_r=0\). If \(U<hL\), the aggregate startup terms with exponents \(mh^j\) for \(j<d_m\) are integral at those primes, and \(v_r(S_r)\ge k v_r(h)\) for every \(r\mid h\), then each rational packet prefix through a shift in \([Uh^k,Lh^{k+1})\) is integral at those primes.

For a finite rational test let \(D=\operatorname{lcm}_{r\mid h} d_r\) and \(F(T)=\sum_m (w_m/e_m)T^{e_m\bmod D}\). The all-layer test is equivalently \(\Phi_{d_r}\mid F\) in \(\mathbb Q[T]\) for each \(r\mid h\).

*Proof.* The derivative of \(T^{d_r}-1\) is a unit at \(b^{-1}\bmod r\). Starting from this root, every solution modulo \(r^k\) has a unique lift modulo \(r^{k+1}\), by expanding \(T+r^k j\) and solving the resulting nondegenerate linear congruence for \(j\bmod r\). These compatible lifts define \(\omega_r\), of exact order \(d_r\) by reduction. Put \(z=b^{-1}/\omega_r\in1+r\mathbb Z_r\). The binomial expansion shows \(v_r(z^e-1)\ge1+v_r(e)\) for positive \(e\), by raising to \(r\) repeatedly and then to the remaining integer prime to \(r\). Since \(h^k\equiv1\bmod d_r\), replacing \(b^{-e_m h^k}\) by \(\omega_r^{e_m}\) has error divisible by \(r^{1+v_r(e_m h^k)}\). Thus after dividing by \(e_m h^k\) and multiplying by the weight and \(a\), the error is integral. The sum differs from \(a h^{-k}S_r\) by an integral element, proving the valuation criterion. The window contains the whole startup and precisely the first \(k+1\) diagonals. Finally \(\omega_r\) is primitive of order \(d_r\), so the usual irreducibility of the rational cyclotomic polynomial gives the stated division criterion.

**Corollary 7a (arbitrary rational weights).** For any rational weights on the same finite normalized packet, let \(W_r=\max(0,\max_m(-v_r(w_m)))\), ignoring zero weights, and let \(K_r\) be the least nonnegative integer with \(2+K_r v_r(h)\ge W_r\). All diagonals are \(r\)-integral exactly when \(S_r=0\) and the rational diagonals \(0\le k\le K_r\) are \(r\)-integral. For \(W_r\le1\), the polynomial test alone suffices.

*Proof.* With \(z\) as above, write the diagonal as \(a h^{-k}S_r+B_k\) with

\[
B_k=a\sum_m w_m\omega_r^{e_m}\frac{z^{e_m h^k}-1}{e_m h^k}.
\]

The proof of Theorem 7 gives \(v_r(B_k)\ge1-W_r\) for every \(k\). If \(S_r\ne0\), then for large \(k\) the main term has negative valuation strictly below this bound, so the diagonal fails. For stabilization, put \(E=e_m h^k\), \(u=z^E-1\). In the difference between \((z^{Eh}-1)/(Eh)\) and \((z^E-1)/E\), the \(j\)-th binomial term for \(j\ge2\) has valuation at least \(j(1+v_r(E))-v_r(E)-v_r(j)\), because \(j\binom hj=h\binom{h-1}{j-1}\). For odd \(r\) and \(j\ge2\), \(j-v_r(j)\ge2\). Thus \(v_r(B_{k+1}-B_k)\ge 2+k v_r(h)-W_r\). At and after \(K_r\), integrality of the corrections is constant. Test all initial diagonals through \(K_r\), or use \(v_r(B_k)\ge0\) directly when \(W_r\le1\).

In binary on \(h=3\), \(S_3=\sum w_m(-1)^{e_m}/e_m\). In ternary on \(h=5\) with odd native indices, \(\omega_5^{e}=\omega_5\chi(e)\) with \(\chi(e)=1\) for \(e\equiv1\bmod4\) and \(-1\) for \(e\equiv3\bmod4\). Drop the common nonzero factor \(\omega_5\) from the exact test. The two signs will be denoted \(\sigma(e)\) in their respective domains.

**Barrier 8 (large-prime residue and bounded catalogues).** On these single axes restrict to normalized spread \(U<pL\) and suppose a prime seed \(q\) occurs at offset \(d\). For \(K=p^{d+1}-1\) assume \(q>K\) and all the weights are \(q\)-integral. A necessary condition for the exact reset is

\[
H_q=\sum_{q\ell\in\{e_m\}}\frac{w_{m(q\ell)}\,\sigma(q\ell)}{\ell}
\equiv0\pmod q.
\]

For weights with a fixed common denominator \(B\) and \(|w_m|\le W\), if \(q>\max(B,K,BWK\,K!)\), the condition is equivalent to \(H_q=0\). This exactly classifies the obstruction from the isolated \(q\)-part in this range. Once \(H_q=0\), the packet still needs the exact reset identity on the indices prime to \(q\).

At zero offset for \(q\), a sufficiently large prime can receive at most \(1/2\) of its native weight in binary reset packets and at most \(1/3\) in ternary reset packets, if all leaves have nonnegative weights from the bounded catalogue and each native coefficient is conserved across packets and residual pieces. Here all occurrences of \(q\) in the reset packets are at offset zero.

*Proof.* Each normalized index divisible by \(q\) is \(q\ell\) with \(1\le\ell\le K\), since \(U<pq p^d\). Distinct normalized indices give distinct \(\ell\). Multiply the reset sum by \(q\) and reduce at \(q\). Only these indices contribute. Clearing \(B K!\) in \(H_q\) gives an integer of absolute value at most \(BWK\,K!\). Under the displayed bound reduction can vanish exactly when this integer does. For unweighted binary packets the top \(3\)-part of \(3^dH_q\) is \(-1\) or \(-1+1/2\) modulo 3. In ternary \(5^dH_q\), after factoring out \(\chi(q)\), the two possibilities are \(1\) and \(1-1/3\) modulo 5. Each is a local unit, which recovers GF-308 and its ternary analogue. At offset zero there are at most two relevant indices. In binary these are \(q,2q\), so \(H_q=0\) requires companion weight twice the \(q\) weight. In ternary they are \(q,3q\), since indices are odd, and the companion needs three times the \(q\) weight. Each companion has total native weight 1. Summing these demands over packets yields the respective bounds. The bounds are attained by assigning companion weight 1 and the remaining \(q\) weight to a residual tag. The argument applies after merging any rational sieve weights with the stated common denominator and size bounds.

**Theorem 9 (coverage outside the barrier).** In binary every prime \(q\ge5\) admits a positive conserving packet of spread below 3 with its entire native ray assigned to the packet. In ternary the corresponding statement holds for all sufficiently large primes with spread below 5. These packets can be chosen disjoint within each radix.

*Proof.* In binary use weights \(1,m/q\) on \(q,m\), where \(m=2\) at \(q=5\), \(m=4\) at \(q=7\), and otherwise \(m=q-1\) for \(q\equiv2\bmod3\) or \(m=q-5\) for \(q\equiv1\bmod3\). The even companions below \(q\) are 3-free, in disjoint residue classes for the two rules, and never used as prime seeds in this construction. They satisfy \(q<3m\). The weighted signed fractions are \(-1/q,1/q\). Keep \(1-m/q>0\) of the companion in the residual family. In ternary choose a distinct \(m\in(q/2,q)\) divisible by 3, prime to 5 and congruent to \(q+2\bmod4\). Such candidates occupy four residues modulo 60, so there are at least \(q/30-4\) of them. Fewer than this many can be previously used for all sufficiently large \(q\), since the prime count is \(o(q)\), as proved in Lemma 11. Each candidate at sufficiently large \(q\) is composite, so the choice never uses a prime seed. Again weights \(1,m/q\) cancel the signed reciprocals, and the residual companion weight is \(1-m/q\). All weights are integral at the reset prime. The denominator \(q\) in the companion weight accounts for the extra term upon reduction in Barrier 8. The construction has disjoint ray ownership with positive tags and conserves every native atom at each cutoff. Multiplying each complete packet by a rational sieve factor constant on its rays and layers preserves its exact reset. Factors in \([0,1]\) integral at the reset prime still allow positive conserving residual tags.

**Example 10 (wider and composite packets).** The unweighted binary multiples of an odd prime \(q\ge5\) by \(E=\{1,2,4,8,10,40\}\) satisfy the exact binary signed reciprocal identity, since \(1/2+1/4+1/8+1/10+1/40=1\). On axis 3 the diagonals reset individually and their spread 40 leaves no whole-layer window of the stated form. On the smooth axis \(h=81\) the same unweighted packet has windows \([40q81^k,81q81^k)\). The three further packets obtained by multiplying \(qE\) by \(3,9,27\) give the other layer residues modulo 4. Together they recover the six original 3-rays term for term. Their window assertions apply to each packet separately. For an axis with several prime factors take \(h=1105=5\cdot13\cdot17\) in binary. The three orders of 2 are \(4,12,8\), dividing \(h-1\). For each residue modulo 24 choose the least positive representative \(\ell\) coprime to 1105, with \(\ell\le96\). Such an \(\ell\) exists among four consecutive positive representatives since each prime excludes at most one. Choose a prime \(q>96\) coprime to 1105 and use \(q\ell\) with weights \(\ell\). For each \(r\mid1105\) the resulting sum is \(q^{-1}\sum_{\ell}\omega_r^{q\ell}=0\) by the complete residue sum. The spread is at most 96. Dividing the weights by 97, a unit at all three primes, permits nonnegative conserving residual tags. This gives simultaneous local resets at genuinely distinct primes.

**Component consequence (finite packets).** For any fixed positive finite packet satisfying Theorem 7, with \(U<hL\), its total is nonnormal. In particular, this holds for each *fixed-scale* binary seven-ray packet of \(R_2\), even though each ray by itself is normal.

*Proof.* Choose an integer \(Q\) clearing the off-axis parts of all seed and weight denominators. When \(n\) lies in a reset window, the shifted completed prefix multiplied by \(Q\) is integral. Indeed the \(b^{-k}\) of each completed native atom is cleared by \(b^n\), the off-axis denominators divide \(Q\), and the reset theorem handles primes of \(h\). At least \(J\) shifts before the next atom, the shifted positive tail is at most \(C b^{-J}\), using the fixed bounded coefficients and a geometric sum. For any \(\epsilon>0\), pick \(J\) so this is less than \(\epsilon\). Removing \(J\) shifts per window costs \(O(J\log N/N)\). The maximal limiting proportion of windows through a varying cutoff is \((hL-U)/((h-1)L)>0\), attained just before \(Lh^{k+1}\). Thus \(D^+(Q\cdot\text{packet})\ge(hL-U)/((h-1)L)\) by testing \([0,\epsilon)\) and sending \(\epsilon\) to zero. Rational affine normality transfer gives nonnormality of the packet. For the seven-ray packet with normalized indices \(15,20,21,28,30,35,42\) scaled by an admissible \(s\), the bound for \(Q\) times the packet is \(1/10\). The signed reciprocal numerators over 420 are \(-28,21,-20,15,14,-12,10\). Every offset is at most one and the startup is 3-integral. The Phase 44 scale shells give the common \(R_2\) reset windows \([(441/10)3^k,45\cdot3^k)\): every diagonal lies inside \([15\cdot3^{r+j},(441/10)3^{r+j})\) for shell \(r\) and layer \(j\). The fixed-packet \(Q\) argument does not extend to the full shell aggregate, whose scales have additional prime factors. [Phase 44 shell and off-axis denominator analysis](../phase44/w1-finite-family-sol.md#4-staggered-reset-packing-and-the-prime-obstruction-b6)

## 4. Large primes, sparse arrivals and phase errors (C4)

Write \(P^+(m)\) and \(P^-(m)\) for the largest and least prime factors of \(m>1\). Use cutoffs \(y\ge7\) in binary and \(y\ge11\) in ternary. Define three different seed filters:

- \(F_y\) uses every seed with \(P^+(m)>y\).
- \(G_y\) uses only seeds that are primes greater than \(y\).
- \(J_y\) uses seeds \(m>1\) with \(P^-(m)>y\).

We use the same symbols for the resulting subseries. In binary \(G_y,J_y\) lie in \(R_3\), since every \(R_2\) template has a prime factor at most 7. The filter \(F_y\) can also select \(R_2\) seeds through their scales. For example, \(5\cdot83\) belongs to \(R_2\) via the scale in the shell starting at 81. Let \(\widehat F_y\) be \(F_y\) restricted to \(R_3\) in binary, and to the two residual owners in ternary. In ternary \(\widehat F_y=F_y\). Binary \(R_3\) also contains smooth seeds such as 2. The remaining native sum after removing the full \(F_y\) is the full \(y\)-smooth sum on the original domain, since the axis prime is \(\le y\).

**Lemma 11 (arrival rates).** For fixed \(y\), the native index density of \(F_y\) is 1 in \(D\), that of \(G_y\) is zero, and that of \(J_y\), as a proportion of all integers, is

\[
\frac1{\kappa_b}\prod_{\substack{r\le y,\ r\ {\rm prime}\\r\ne p,\ r\ne 2\ {\rm if}\ b=3}}(1-1/r),
\qquad \kappa_2=1,\quad \kappa_3=2 .
\]

*Proof.* For fixed \(y\), a \(y\)-smooth integer \(\le N\) has each prime exponent at most \(\log_2 N\), giving \(O_y((1+\log N)^{\pi(y)})=o(N)\) such integers. For \(J_y\), none of the indicated primes can divide the native index, since stripping \(p\) does not affect their divisibility. The ternary domain imposes oddness separately and the excluded seed 1 removes \(O(\log N)\) indices. Count the allowed residues modulo the product by the Chinese remainder theorem. For the prime count, sieving by any finite set of initial primes bounds the upper density by the product of \(1-1/r\) over that set. The reciprocal products diverge because each product of \((1-1/r)^{-1}\) over primes \(\le M\) expands to a sum containing \(\sum_{n\le M}1/n\). Thus \(\pi(N)=o(N)\). For \(G_y\), fix \(J\) and count the first \(J\) ray layers using this prime count. The later layers contribute at most \(\sum_{j\ge J}\lfloor N/p^j\rfloor\le N p^{-J}/(1-1/p)\). Send \(J\) to infinity.

**Proposition 11a (binary residual arrival profile).** Let \(C_2(N)\) count native atoms of the binary packet owner \(R_2\) through \(N\). Put \(\lambda=\varphi(210)/210\), \(f(z)=\max(0,\min(21/20,z)-1)\), and write \(N=3^k x\) with \(1\le x<3\). Then

\[
\frac{C_2(N)}{N}
=\frac{3\lambda}{2x}\sum_{g\in G}\sum_{t\in\mathbb Z}3^t f\!\left(\frac{x}{g3^t}\right)
+O\!\left(\frac{(1+\log N)^2}{N}\right).
\]

For every fixed \(y\ge7\), the proportion of binary arrivals of \(\widehat F_y\) is one minus the profile on the right up to \(O_y((1+\log N)^{\pi(y)}/N)\). In particular its lower density is at least \(\varphi(70)/70=12/35\).

*Proof.* For fixed template \(g\), layer \(j\) and shell \(r\), count the integers \(s\) in \([3^r,(21/20)3^r)\) with \(s\le N/(g3^j)\) and \(\gcd(s,210)=1\). The count is \(\lambda3^r f(N/(g3^{j+r}))+O(1)\) by the period 210. Distinct triples yield distinct atoms by uniqueness of stripped seeds and their layer. There are \(O((1+\log N)^2)\) possible shell and layer pairs. Group by \(j+r=h\), using \(\sum_{r=0}^h3^r=(3^{h+1}-1)/2\). After dividing by \(N\) and setting \(t=h-k\), the terms from the \(-1\) and the added geometric tail at \(t<-k\) fit the displayed error. At fixed \(y\), the difference between the count of \(\widehat F_y\) and \(N-C_2(N)\) is bounded by the smooth count in Lemma 11 because the other binary owners \(A,R_1\) use only \(y\)-smooth indices. All indices coprime to 70 avoid \(R_2\), since every template contains a factor of 70. Removing the \(y\)-smooth indices from this residue set gives the lower bound.

**Theorem 12 (tail and window budget).** For any of the native index sets \(E\), let \(Y_E=\sum_{k\in E}L_b(k)\), \(P_E(n)=b^n\sum_{k\in E,\ k\le n}L_b(k)\), and \(r_E(n)=b^nY_E-P_E(n)\). If \(k_1<k_2\) are the next two arrivals after \(n\), then

\[
0\le r_E(n)-\frac{a b^{n-k_1}}{k_1}
\le\frac{a b^{n-k_2}}{k_2(1-b^{-\kappa_b})},\qquad
0\le r_E(n)\le\frac{a}{(b-1)(n+1)}.
\]

If there is only one more arrival, the first bound has zero error. If there are none, \(r_E(n)=0\). There is an exact finite transition
\[
P_E(n+1)=bP_E(n)+\frac{a\,1_{\{n+1\in E\}}}{n+1},\qquad
r_E(n+1)=b r_E(n)-\frac{a\,1_{\{n+1\in E\}}}{n+1}.
\]

The carry from \(P_E(n)\) to the next \(\ell\)-word is a boundary test. Whenever \(b^\ell r_E(n)<1\), that word changes exactly if \(\{b^\ell P_E(n)\}+b^\ell r_E(n)\ge1\). For the phase seam \(\ell=0\), the mean phase difference between full shifts and rational-prefix phases is exactly the mean of \(r_E(n)\) minus the seam frequency.

*Proof.* Isolate the first term and estimate the remainder by a geometric series beginning at the next arrival, with spacing at least \(\kappa_b\). The second bound uses the full geometric series with denominator at least \(n+1\). The recurrences follow by adding the new term at \(n+1\). The integer part changes by the indicator in the word test, and reduction modulo \(b^\ell\) produces the word, with \(\ell\ge1\). At the seam use \(r_E(n)<1\) whenever \(n>0\), and also at \(n=0\) by the strict geometric bound. Take fractional parts and average. In particular the mean unwrapped correction is \(O(\log(N+1)/N)\) for every \(E\), uniformly in the family. The circle distance between full and prefix phases is bounded by \(r_E(n)\). For any \(\delta>0\), all but \(O(1/\delta)\) initial shifts have circle distance \(\le\delta\). Expanding a test arc by \(\delta\) at both endpoints and using complementary arcs shows that the two empirical discrepancies differ by at most \(2\delta+O(1/(\delta N))\). Thus the full and moving-prefix discrepancy have identical limit inferiors and superiors.

For \(E=G_y\), the number of shifts through \(N\) with an arrival in the next \(M\) positions is at most \(M\#(E\cap[1,N+M])\). Off these shifts the bound improves to \(a b^{-M}/((b-1)(n+M+1))\) by using the first possible index \(n+M+1\). This gives a sparse-arrival budget for the fresh tail. The phase of the already completed rational prefix retains large prime denominators. For each of \(F_y,G_y,J_y,\widehat F_y\) and any prime \(q>y\) in \((n/2,n]\), \(v_q(P_E(n))=-1\), since \(q\) is the only multiple of \(q\) at this cutoff, and its numerator after multiplication by \(q\) is \(a b^{n-q}\), a unit. Consequently the reduced denominator contains the product of these primes, which also occur in the reduced denominator of the full native prefix. A count of arrivals alone gives no seam bound for these completed phases.

**Corollary 13 (threshold versus observable window).** Let \(q_y\) be the first prime greater than \(y\). For each of \(F_y,G_y,J_y,\widehat F_y\), its total \(R\) satisfies

\[
R=\frac{a b^{-q_y}}{q_y}(1+\theta),\qquad
0\le\theta\le\frac{q_y\,b^{-(k_2-q_y)}}{k_2(1-b^{-\kappa_b})}.
\]

Here \(k_2\) is the second native index of the filter. For an initial segment of \(m\) shifts the condition \(b^{m-1} R\le\delta\) is exactly

\[
m-1\le q_y+\log_b(\delta q_y/a)-\log_b(1+\theta).
\]

For containment inside one \(\ell\)-word bin, the same lifted perturbation bound uses \(b^\ell\delta\) at word scale and a boundary test. The exact inequality follows by monotonicity of \(b^n R\), with the error interval from Theorem 12 at \(n=0\). Thus raising the threshold extends the small-displacement portion of a finite observation window according to the first excluded prime. At fixed \(y\) this lifted bound covers a vanishing fraction of shifts as \(N\to\infty\). For a growing \(y\), the window test can be combined with a discrepancy estimate uniform in \(y\) by Theorem 15. The asymptotic discrepancy and signed seam frequencies of the complete residuals remain **Open**.

## 5. Direct ternary comparison (C5)

**Proposition 14 (exact comparison).** The change \(z=2t/(1+t)\) sends the binary logarithm evaluation at \(z=1/2\) to the odd ternary evaluation at \(t=1/3\). At each positive formal degree \(k\),

\[
\sum_{n=1}^k \frac{2^n(-1)^{k-n}}{n}\binom{k-1}{n-1}
=\frac{1-(-1)^k}{k}.
\]

*Proof.* Expand \(z^n/n=2^nt^n(1+t)^{-n}/n\). Multiply the coefficient at degree \(k\) by \(k\) and use \((k/n)\binom{k-1}{n-1}=\binom{k}{n}\). Completing the binomial sum adds \((-1)^k\), giving 1. As real functions, \(-\log(1-z)=\log((1+t)/(1-t))\) for \(0\le t<1\).

- Up to native cutoff \(M\) binary uses \(M\) atoms and ternary uses \(\lceil M/2\rceil\). The undilated core denominator axis is 3 in binary and 5 in ternary. Ternary has an improved geometric tail bound using spacing 2, and reaches the next normal core layer at a larger multiplicative interval. The rational grid of a completed prefix is controlled by its actual reduced denominator, including off-axis primes as in Theorem 12.
- In the zero-offset reset test the binary positive companion is \(2q\) and the ternary opposite-sign companion is \(3q\). The isolated weighted packets with weights \((1,2)\) and \((1,3)\) have window-density ranges \([1/4,1/2]\) and \([1/6,1/2]\) respectively. In general the proportion rises across each window and falls between windows. At entry \(Uh^k\) its limiting value is \((hL-U)/((h-1)U)\), and at exit \(Lh^{k+1}\) it is \((hL-U)/((h-1)L)\), by the geometric sum of completed lengths. These are local prefix reset densities. Actual addition carries depend on all fractional states.
- The four-component carries \(c_n\) take values 0 through 3 in both radices. In ternary the second statistic in Corollary 4 is required. A carry rate or mean by itself does not detect ternary simple normality. The finite rates for the two fixed decompositions and separate rational-prefix wrap counts are given in §7. No asymptotic ordering of their native carry rates is established.

**Proposition 14a (ternary axis 7).** Any odd prime \(p\ne3\) can replace 5 in the ternary ray identity and gives the normal core \(2/3+2\alpha(3,p)\). On the axis 7 the positive exact reset law for odd normalized indices requires equal weighted reciprocal totals in the three classes \(1,3,5\bmod6\). Every nonempty positive reset packet therefore has at least three rays. For prime \(q\ge11\), the zero-offset packet \(q,3q,5q\) with weights \(1,3,5\) resets, and dividing the weights by 5 gives conserving positive tags. Under the bounded catalogue hypothesis of Barrier 8 at zero offset for \(q\), \(1/5\) is the maximum \(q\) weight assignable to reset packets for sufficiently large \(q\).

*Proof.* The identity follows from stripping \(p\) on odd indices. Apply the same Stoneham and affine theorems as in Corollary 2. The order of 3 modulo 7 is 6. If \(B_j\) is the sum of \(w_m/e_m\) at normalized exponents \(e_m\equiv j\bmod6\), the cyclotomic criterion for \(\Phi_6(T)=T^2-T+1\) is
\[
B_1\omega+B_3\omega^3+B_5\omega^5
=(B_1-B_5)\omega+(B_5-B_3)=0 .
\]
The two rational coefficients must both vanish. Multiplying \(1,3,5\) by \(q\) permutes these classes, and the three displayed weights make the totals equal with spread 5. For any zero-offset packet containing \(q\), the only odd multiples of \(q\) with normalized index below \(7q\) are \(q,3q,5q\). Multiply the rational class-equalities by \(q\) and reduce modulo \(q\). Clearing the fixed coefficient denominator and \(1,3,5\) and using the weight bound forces the three local fractions to agree as rational numbers for all sufficiently large \(q\). Thus companion masses three and five times the \(q\) mass are necessary. The native \(5q\) mass bounds the combined \(q\) mass across all packets by \(1/5\), attained by the normalized example. The division by 5 preserves 7-integrality.

## 6. Countable aggregation and Lean 4 targets (C6)

**Theorem 15 (countable carry and uniform-window transfer).** Let \(X=A+\sum_{i\ge1}X_i\) for an absolutely summable sequence of real components, \(H_J=A+\sum_{i\le J}X_i\), and \(T_J=X-H_J\). At each fixed \(n\), the exact carry identity of Theorem 3 holds with

\[
v_n=\sum_{i\ge1}\operatorname{sgn}(X_i)\{b^n|X_i|\},
\qquad c_n=\lfloor t_n(A)+v_n\rfloor.
\]

For nonnegative \(X_i\) this uses ordinary fractional parts. Fix a window of \(N\) shifts starting at \(h\), and a head \(J\). Let \(\eta_n=b^nT_J\), \(u_n=t_n(H_J)\), and call a shift small if \(|\eta_n|\le\delta<1/2\). Let \(f\) be the fraction of shifts outside the small set. Let \(C_+,C_-\) be the proportions of all shifts that are small and satisfy respectively \(u_n+\eta_n\ge1\) or \(u_n+\eta_n<0\). Then

\[
\left|\overline{t(X)}-\overline{t(H_J)}+C_+-C_-\right|\le\delta+f,\qquad
|D_{\rm win}(X)-D_{\rm win}(H_J)|\le 2\delta+f.
\]

Bars denote averages and \(D_{\rm win}\) uses the same window. Both bounds hold as well if \(\eta_n\) is replaced at each shift by any representative modulo the integers. If signed displacement is small off \(o(N)\) shifts with \(\delta\to0\) and the head digit mean converges, the full digit mean has the same limit exactly when \(C_+-C_-\to0\). If the head discrepancy tends to zero, the same displacement hypothesis suffices for full normality on initial windows. The discrepancy assertion, with bounds uniform in \(h\), transfers uniform window estimates. A sufficient finite budget for initial windows is to choose \(J=J(N)\) and \(m\le N\) with \(b^{m-1}|T_J|\le\delta\), in which case \(f\le(N-m)/N\). On windows starting at \(h\) the power is \(h+m-1\).

*Proof.* The signed fractional parts are bounded in absolute value by \(b^n|X_i|\), so their sum converges absolutely. The subtracted signed integers are eventually zero for fixed \(n\), since \(b^n|X_i|\to0\). Remove their finite sum to take the fractional part of \(u_n+v_n\). The telescope is now identical to Theorem 3. On the small set the phase difference is \(\eta_n-1_{\{u_n+\eta_n\ge1\}}+1_{\{u_n+\eta_n<0\}}\). On the remaining set the absolute phase difference is at most 1. Averaging gives the first bound. On the small set arc membership for the output implies membership in the arc expanded by \(\delta\) for the head. The excess over arc length is at most \(D_{\rm win}(H_J)+2\delta+f\). Use complements for deficits and exchange the two sequences to get the absolute bound. Telescoping digit means gives the equivalence for signed crossings. The lift bound follows by monotonicity of \(b^n|T_J|\) on the first \(m\) positions.

**Barrier 16 (why absolute convergence and fixed heads are insufficient).** With infinitely many negative, nonzero \(X_i\), ordinary component phases diverge as a sum for every fixed \(n\), because their terms along these indices tend to 1. Even with positive summands and every nonempty finite head normal, the limit can be a specified positive terminating number \(x\).

*Proof.* Fix any positive normal \(Z\) and start the partial sum at zero. When the current gap from \(x\) is \(g>0\), choose a positive dyadic \(r\) in \((g/(2Z),3g/(4Z))\) and add \(rZ\). The gap stays positive and decreases by at least half. Every nonempty head is a positive rational multiple of \(Z\) and hence normal. The series converges absolutely to \(x\), whose orbit is eventually zero.

**Applications.** A countable addition that does transfer is \(A+\sum_{j\ge1} b^{-2^j}\) with normal \(A\). The tail displacements modulo integers are \(\le b^{-L}/(b-1)\) off shifts with an arrival in the next \(L\) positions. For fixed \(L\) these exceptional shifts have density zero, since there are \(O(\log(N+L))\) arrivals up to \(N+L\). Apply the discrepancy bound with the fixed normal head, then let \(L\) tend to infinity. The example shows how countable carry can be controlled for arithmetic far tails. For \(\ln 2\), the \(y\)-smooth heads \(H_y=\ln 2-F_y\) are individually normal by LS-01 (they contain the axis prime coprime to \(b\)). Along thresholds with \(b^{m_N-1}F_{y(N)}\to0\) and \(m_N/N\to1\), Theorem 15 gives \(|D_N(H_{y(N)})-D_N(\ln 2)|\to0\). For example the displacement bound holds for \(y(N)=N\). The **Conditional** transfer needs \(D_N(H_{y(N)})\to0\) on that growing sequence. The uniform estimate and the signed seam condition for the native finite-family step both remain **Open**.

**Priority 4 · Lean 4 finite and countable carry.** Reuse `shift`, `wordAt`, `collectiveCarry`, `collective_carry_state` and `radix_digit_sum`. For a finite index type and a distinguished real core, state the arbitrary-radix shifted-window equation of Theorem 3 with `∑ n ∈ range N` evaluated at `h + n`. Add the cocycle for two successive additions, then the word identity from integer floor translation. Formalize Proposition 5 by splitting finite counts into disjoint bin fibers, preserving the half-open convention. For countable carry use `Summable (fun i => |X i|)`, prove eventual vanishing of the signed integer parts at each fixed shift, and sum the fractional parts by domination. The finite arc comparison is independent of `tsum` and can reuse `arcCount` and `radixDiscrepancy_eq_sampleDisc`. [Phase 44 carry declarations](../../NormalityChecker/ArithmeticBalance.lean) · [Existing discrepancy budgets](../../NormalityChecker/RepresentationSynthesis.lean)

**Priority 5 · Lean 4 arithmetic enclosures and resets.** Prove the native cutoff recurrences and geometric tail bounds first, with a separate lemma for the first two retained indices. For reset tests start with integer divisibility after clearing denominators. The binary and odd ternary signed rational tests and the ternary axis-7 three-class test are directly executable. Extend `large_prime_seed_obstruction` to a common cleared denominator and bound the weighted numerator by \(BWK\,K!\). The composite statement can later use compatible roots modulo prime powers and cyclotomic remainders. Keep the rational valuation result, the interval completion lemma, and the residual coefficient conservation lemma separate from discrepancy or digit conclusions. These are formalization targets.

## 7. Exact finite replay

**Finite certificate.** The standalone replay reconstructs the native sums by seed enumeration and by single-index classification, checks the formal change of variable, compares certified binary and ternary logarithm enclosures, and checks carry and word identities on exact rationals and certified native digits. It tests the Phase 44 seven-ray shell reset, weighted and unweighted packets, and the composite-axis congruences. It checks the contribution from each native atom across packet and residual tags, the failed reset for binary seed 5 at offset 1, and Barrier 8 above its catalogue threshold at offsets 0 through 2 on both axes. [Replay script](../../scripts/phase45_c_collective_carry_sol.py)

For the first 256 shifts, enclosures through native cutoff 448 certify the following.

- Binary carry counts in order \(0,1,2,3\) are \((27,122,91,16)\). The output digit counts are \((119,137)\) and the core counts are \((124,132)\). Adding all three remainders gives a digit sum change of \(+5\), compared with the individual changes \(+4,-1,-12\) measured from the same core. The absolute changes sum to 17. There are five wraps in the separate rational-prefix test.
- Ternary carry counts are \((22,102,123,9)\). The output digit counts are \((92,77,87)\) and the core counts are \((84,87,85)\). The digit sum change is \(-6\) compared with \(-25,-23,-2\) individually. The middle digit count changes by \(-10\), and the separate prefix test counts two wraps.
- At \(y=11\) the binary counts for \(F_y,G_y,J_y,\widehat F_y\) through native index 256 are \(160,71,74,160\), and the ternary counts are \(96,59,62,96\). The binary first 14 shifts and ternary first 13 shifts meet the lifted displacement budget \(1/8\) for each filter. Raising \(y\) to 127 gives 23 arrivals in each filter, and the maximal lifted windows lengthen to 136 binary shifts and 133 ternary shifts.

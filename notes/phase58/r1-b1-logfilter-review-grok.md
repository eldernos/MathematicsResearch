# R1-B1-LogFilter-Grok · Cross-provider review of W1-B1-LogFilter

**Verdict: Accept.**

Reviewed [notes/phase58/w1-b1-log-filter-sol.md](w1-b1-log-filter-sol.md) and [scripts/phase58_w1_b1_log_sol.py](../../scripts/phase58_w1_b1_log_sol.py) on the working tree at base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`. No Critical, Major, Minor, or Nit finding. The mod-5 and mod-7 vanishing law, the threshold \(J_0=5\), the rotation count, the tail constant \(15/148\), the odd-part criterion including the staggered windows and the empty heads at \(15\) and \(17\), the old-grid caveat, and the \(q=243\) fixture all re-derive as stated. The finite certificate replays exactly.

**Provenance.** This is a cross-provider AI review. It is not independent human peer review. It changes no evidence label, registry entry, or benchmark status. The infinite removal statement stays a **Paper proof**. The row replay stays a **Finite certificate**. The joint hit lower bound stays **Open**. The Phase 57 discrepancy transfer stays **Conditional**, and base-4 normality of \(S\) stays **External input**. The only file written for this review is this note.

## Exact replay

Local Windows AMD64 CPython 3.13.13, the interpreter named in the lane note. Both processes were started from the repository root.

| Command | Exit | Stderr | Stdout SHA-256 |
| --- | --- | --- | --- |
| `python -I -B scripts/phase58_w1_b1_log_sol.py` | 0 | empty | `a7e87440429623a49a6daa57d76469aa8312409bb6bf9bee45172b983c752c41` |
| `python -I -B -O scripts/phase58_w1_b1_log_sol.py` | 0 | empty | `a7e87440429623a49a6daa57d76469aa8312409bb6bf9bee45172b983c752c41` |

The two stdouts are the same 676 bytes. Stderr is 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The script file is 10,888 bytes, SHA-256 `3286b7fe5043bb1b70aa9a174d9c7780a62896479102996335f21573f07b83d9`. All three hashes match the lane receipt.

An independent walk of the source AST, separate from `audit_ast`, finds no `ast.Div`, no `ast.Assert`, no `float` or `complex` name, attribute, or constant. The same walker rejects the eight probes `1.0`, `2j`, `float(1)`, `complex(1)`, `numeric.float(1)`, `from builtins import complex as numeric`, `1 / 2`, and `assert condition`. Floor division is the integer division the certificate uses. The `-O` run has nothing to strip, and the bytes match.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## 1. Residue cycles and the integrality threshold

**Paper proof, re-derived.** Let \(s_{d,j}=d2^j+j\) and \(r_d(j)=2^{-s_{d,j}}\bmod d\). The order of 2 modulo 5 is 4, and \(s_{5,j}\equiv j\pmod4\) for \(j\ge2\). Direct powers give
\[
r_5=(3,2,4,2,1,3,4,2,1,3,\ldots),
\]
with prefix sums \(3,0,4,1,2,0,\ldots\). Through \(J<48\) the zeros are exactly \(J\equiv1\pmod4\). Modulo 7 the order of 2 is 3 and \(s_{7,j}\equiv(-1)^j+j\pmod3\), so
\[
r_7=(4,1,1,2,2,4,\ldots),
\]
with prefix sums \(4,5,6,1,3,0,\ldots\). Through \(J<48\) the zeros are exactly \(J\equiv5\pmod6\). The only class modulo 12 obeying both congruences is \(J\equiv5\pmod12\). A direct scan through \(J<48\) finds the same common zeros. For \(i\ge s_{d,J}\) the shifted head is an integer precisely when \(P_d(J)=0\), because its numerator is congruent to \(2^i P_d(J)\) modulo \(d\) and 2 is invertible.

Put \(m(J)=2^J/5-J\). Then \(m(0)=1/5\), \(m(1)=-3/5\), \(m(2)=-6/5\), \(m(3)=-7/5\), \(m(4)=-4/5\), and \(m(5)=7/5\). The forward difference is \(2^J/5-1\), which is positive for every \(J\ge3\), so \(m\) is strictly increasing on that range and \(m(J)\ge7/5>1\) for every \(J\ge5\). Every nonnegative solution of \(J\equiv5\pmod{12}\) satisfies \(J\ge5\). Thus on the whole family
\[
q-s_{7,J}>\frac{36}5\cdot2^J-7\cdot2^J-J=m(J)>1,
\]
so the integers obey \(q\ge s_{7,J}+2\). The first even shift is \(q+1\ge s_{7,J}+3\). The same lower bound clears \(s_{5,J}\), since that exponent is smaller. The closed corner \(q=(36/5)2^J\) already lies more than 1 above \(s_{7,J}\). The exact threshold for the admissible class is \(J_0=5\).

## 2. Infinitely many packets

**Paper proof, re-derived.** If \(\log_{2^{12}}3=h/k\) in lowest terms, then \(3^k=2^{12h}\), which is impossible. The same unique-factorization obstruction applies to the step \(\log_{2^L}3\) used for a composite modulus \(L\). The condition \(36/5<3^a/2^J<37/5\) with \(J=12m+5\) is the fractional-part condition
\[
\{a\theta-5/12\}\in\Bigl(\frac{\log_2(36/5)}{12},\frac{\log_2(37/5)}{12}\Bigr),
\qquad\theta=\log_{2^{12}}3,
\]
and \(J=5+12\lfloor a\theta-5/12\rfloor\). Since \(4<36/5<37/5<8\), the arc lies in \((1/6,1/4)\subset(0,1)\). Neither endpoint is attained: \(5\cdot3^a=36\cdot2^J\) would require the prime 5 on the right, and \(5\cdot3^a=37\cdot2^J\) would require the prime 37 on the left. The pigeonhole argument in the note is the standard density proof and matches Milnor's Lemma 14.14: \(N+1\) successive points put two in one arc of length \(1/N\), and the resulting step of circular size less than \(1/N\) has forward multiples within \(1/N\) of every point, including when the representative step is \(1-\varepsilon\). Every forward tail is therefore dense, so the open arc is visited for infinitely many unbounded \(a\), and the corresponding \(J\) are unbounded.

## 3. The tail bound, including both endpoints

**Paper proof, re-derived.** On \(36/5<q/2^J<37/5\) and \(q<i\le5q/4\),
\[
5\cdot2^{J+1}-i>5\cdot2^{J+1}-\frac54 q>\Bigl(\frac{50}{37}-\frac54\Bigr)q=\frac{15}{148}q.
\]
The constant identity \(50/37-5/4=15/148\) is exact. At the closed corner \(\rho=q/2^J=37/5\) both \(10-(5/4)\rho\) and \((15/148)\rho\) equal \(3/4\), so the open corner makes the original-index gap strict. For each sampled ratio strictly between \(36/5\) and \(37/5\) the same comparison stays strict. For odd \(q\), including every packet \(3^a\), the product \(5q\) is \(1\) or \(3\) modulo 4, so \(5q/4\) is never an integer and the last even shift is at most \(5q/4-1/4\).

The next effective exponent is the next original index plus \(J+1\ge6\). Ray 7 has the larger next index. Hence both effective gaps exceed \((15/148)q\), and \(2^{i-s_{d,J+1}}<2^{-15q/148}\). Consecutive tail exponents differ by \(d2^{J+k}+1\ge6\), so each later term is at most \(1/64\) of the previous one and the ray tail is strictly less than twice its first term. Therefore
\[
0<\varepsilon_i<\frac25\,2^{i-s_{5,J+1}}+\frac27\,2^{i-s_{7,J+1}}<\Bigl(\frac25+\frac27\Bigr)2^{-15q/148}=\frac{24}{35}\,2^{-15q/148}.
\]
The original indices retained through \(i\) are exactly \(d2^j\) for \(d\in\{5,7\}\) and \(0\le j\le J\): the head index \(7\cdot2^J\) lies at least \(7\) below \(q\), and the next original index \(5\cdot2^{J+1}\) lies beyond \(i\). Every even \(i\) in the window belongs to \(B_q\), because the packet runs through \(3q-1\) and \(5q/4\le3q-1\) for \(q\ge9\). The number of such shifts is \(\lfloor5q/8\rfloor-(q-1)/2\). This count matches a direct enumeration at \(q=9,27,81,243,729\). At \(q=243\) it equals 30, while the fixture stops at the prescribed index 288 and says so.

The same constant \(c=15/148\) remains the binding gap for both staggered windows below. Their extra coefficients all exceed 5, so their next original indices are larger than \(5\cdot2^{J+1}\).

## 4. Which heads vanish, and the staggered windows

**Paper proof, re-derived.** For odd \(d>1\), with \(t=\operatorname{ord}_d(2)\), \(v=v_2(t)\), \(u=(t/2^v)/\gcd(t/2^v,d)\) and \(\ell=\operatorname{ord}_u(2)\), the summand period is \(L_d=\operatorname{lcm}(t,\ell)\) and the preperiod is \(v\). Subtracting consecutive period congruences forces \(j_0\ge v\), \(u\mid2^h-1\) and \(t\mid h\); the converse holds for every \(j\ge v\). An independent implementation of this formula was compared with the raw sequence \(r_d(j)\) for every odd \(d\le119\) and for \(343\) and \(355\): the claimed cycle repeats, no proper divisor is a period, the preperiod is sharp, the cycle sum is \(0\), there is no zero of \(P_d\) on \(0\le J<v-1\), and every later zero lies in the length-\(L_d\) window (3).

The period-sum argument was also checked at the prime-power step it uses. For each \(p^e\) exactly dividing \(d\), writing \(T_p=\operatorname{ord}_{p^e}(2)\), \(u_p\) for the odd part of \(T_p/\gcd(T_p,d)\) and \(\ell_p=\operatorname{ord}_{u_p}(2)\), the tested range satisfies
\[
r_d(j+\ell_p)\equiv2^{-\ell_p}r_d(j)\pmod{p^e}\qquad(j\ge v).
\]
Since \(0<\ell_p<t_p=\operatorname{ord}_p(2)\), the factor \(1-2^{-\ell_p}\) is a unit modulo \(p^e\), and a full period sum is unchanged by the shift, so the sum vanishes modulo \(p^e\). This is why \(P_d\) itself has period \(L_d\) from index \(v-1\).

The stored cycles in the verifier agree with this scan. In particular \(P_{15}\) begins \(2,4,8,10,11\) and then repeats \(4,8,10,11\), never \(0\), and a direct continuation through \(J<40\) is still never \(0\). For \(d=17\), the prefixes begin \(9,7,11\), and
\[
P_{17}(J)\equiv7-2^{-J}\pmod{17}\qquad(2\le J<24).
\]
A zero would require \(2^{-J}\equiv7\). The subgroup generated by 2 modulo 17 is \(\{1,2,4,8,16,15,13,9\}\), which does not contain 7. A direct continuation through \(J<80\) is never \(0\). Among odd \(d\) with \(3\le d<40\), the rays wholly contained in \(R\) are those whose odd part is not a positive power of 3. The first such \(d\) with empty zero set is \(d=15\). The smaller odd parts \(5,7,11,13\) do vanish, at classes \(1\bmod4\), \(5\bmod6\), \(\{5,7,14\}\bmod20\) and \(3\bmod12\).

For the simultaneous test, \(k_7=-1\) would require \(J\equiv0\pmod6\) and \(J\equiv1\pmod4\). No class modulo 12 does both. With all offsets zero, any new \(d\ge11\) makes \(A\ge11>10\ge2B\). The only offsets of \(11\) and \(13\) inside \((37/8,36/5)\) are \(-1\). Then \(J-1\equiv4\pmod{12}\). That misses the unique zero class \(3\bmod12\) of ray 13. It is also incompatible with every zero class of ray 11, because \(5,7,14\) are respectively \(1,3,2\) modulo 4, while \(4\equiv0\pmod4\). A search through a complete set of residues modulo 120 finds no solution.

Both advertised windows fit the original strip. The order of 2 modulo 23 is 11 and \(L_{23}=\operatorname{lcm}(11,10)=110\), with zero classes \(21,34,48,62,96,109\) and preperiod 0. Then \(221-2\equiv109\pmod{110}\), \(221\equiv1\pmod4\), \(221\equiv5\pmod6\), and \(660\) is a common multiple. The coefficient \(23/4\) lies in \((37/8,36/5)\). The order of 2 modulo \(343=7^3\) is 147, so \(L_{343}=\operatorname{lcm}(147,2)=294\), the preperiod is 0, and the only zero class is \(293\equiv-1\pmod{294}\). The order of 2 modulo \(355=5\cdot71\) is 140, so the preperiod is 2 and \(L_{355}=\operatorname{lcm}(140,3)=420\), with zero classes \(291\) and \(419\). The selected class is \(419\equiv-1\pmod{420}\). Both periods divide 2940, and \(J\equiv5\pmod{2940}\) shifts by \(-6\) onto those classes. The coefficients \(343/64\) and \(355/64\) lie in \((37/8,36/5)\). In both windows the maximum coefficient is 7 and the minimum is 5, so \(\alpha=5/4\) gives \((5/4)\cdot7=35/4<10\), and \(c=15/148\) is admissible.

The four-ray residue \(J=5\) has shifted index \(-1\). The first member with a nonnegative head is \(J=2945\), where the head index is \(2939\). That index is at least 1, so it lies in the periodic regime of \(P_{355}\), which begins at \(J\ge v-1=1\). The closed lower corner still absorbs the additive \(J+k_d\) at \(J=221\) for ray 23 and at \(J=2945\) for rays 343 and 355. This is the largeness already required by the sufficiency argument.

## 5. Old-grid control and evidence labels

**Paper proof, re-derived.** On the window the deleted head \(K_i\) is an integer, so \(Y_i-Y_i^Z=K_i\). Multiplication by \(E_i=\operatorname{lcm}(1,\ldots,i)\) therefore gives the same residue on the original grid, the same reduced denominator, and the same odd-prime-power coordinates, including at \(5\) and \(7\). The count (6) removes only the \(2(J+1)\) pure ray indices; multiples such as \(25,35,49\) remain, and both surviving collections still have size proportional to \(i\). A test that sees only those grid residues takes the same values on the literal head, the filtered head, and a translate of either. The absolute anchors compare the unscaled head, so they use the restored sum \(2^{-i}(Y_i^Z+K_i)\). The note states this limitation explicitly.

The label identity \(b_n=\lfloor12G_i\rfloor\bmod4\) also re-derives. The denominator of \(12G_i\) divides \(q/3\), so \(12G_i\) is a multiple of \(3/q\). Its upward distance to the next integer is 1 when the value is integral and at least \(3/q\) otherwise. The first omitted core term contributes at most \(2/q\), with equality at \(i=3q-1\), and the later core terms are a subsum of the Taylor tail from \(m\ge3q+2\), which contributes strictly less than \(1/q\). The positive correction is therefore strictly less than \(3/q\) and does not cross the next integer.

The opening statement is the two-ray theorem, labeled **Paper proof**. The ratio \(243/32\) lies above \(37/5\) by \(31/160\), and the note uses that fact to keep the 23-row replay a **Finite certificate** with gaps checked directly. The joint count (9) and the predictor bound are marked **Open**. The discrepancy transfer is marked **Conditional**, and normality of \(S\) is marked **External input**. Nothing in the fixture is used as an asymptotic hit count.

## 6. The fixture at \(q=243\)

**Finite certificate, re-derived.** There are 23 even shifts from 244 through 288. The head exponents are \(165,229\) and the first tail exponents are \(326,454\). The original head indices are \(160,224\) and the next original indices are \(320,448\). Every fixture row satisfies \(s_{d,5}<i<d\cdot2^6\) and \(s_{d,6}-i\ge38\), so the geometric majorant is strictly less than \(2^{-38}\). Truncation at \(m=450\) has Taylor tail strictly below \(2^{-450}/451\), and the odd atanh tail from \(m=321\) is strictly below \(9/(4\cdot321\cdot3^{321})\). The ray indices retained by the cutoff are exactly \(d2^k\) for \(d\in\{5,7\}\) and \(0\le k\le6\), which includes the two first tail terms and no later ray term.

An independent fraction replay, with a separate atanh enclosure for \(\ln2\) and a separate core-tail enclosure for \(S\), reproduces all 23 verifier lines. The \(R\) and \(Z\) quarters agree on every row. The five matches, their labels, and the floored joint clearances in units of \(1/4096\) are

| \(i\) | label | clearance lower bound |
| --- | --- | --- |
| 252 | 3 | 194 |
| 262 | 2 | 155 |
| 266 | 1 | 440 |
| 272 | 0 | 490 |
| 278 | 2 | 321 |

Each of those integers is at least 155, and \(155/4096>1/64\). The exact joint clearance on each match is strictly greater than \(1/64\). Over all 23 rows the smallest floored bound is \(18/4096\), at \(i=282\). The shifts \(i\equiv2\pmod4\) whose only surviving term under \(i-m<v_2(m)\) is \(m=i\) are \(246,254,270,278,286\). On each of them the dyadic numerator is congruent to half its modulus \(2^{\lfloor\log_2 i\rfloor}\). The only match in that set is \(i=278\).

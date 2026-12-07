# R2-Ex-Log review of the paired logarithm heads and carry automata

## Verdicts

**A. W1-Log repairs — revise M5.** The mathematical repairs to C1 and M1–M4, the card correction M6, and the original Minor/Nit items hold. All seven displayed decisions reproduce. The executable still uses a stronger margin threshold than the published rule and prints a false literal-control count for the single-head row. Both anchored promotions have strictly positive margins under either test. [W1 note](w1-log-paired-opus.md) · [W1 verifier](../../scripts/phase54_w1_log_opus.py) · [R1 findings](r1-log-review-astra.md)

**B. W2-Ex-Log — revise Theorem 4(3) and the interpretation of the word counts.** The minimal ternary forcing triple, both logarithmic coefficients, the \(O(D)\) bound, all three anchored zero counts and the unanchored \(j=6\) two-coordinate zero-free witness pass independent checks. The \(j=6\) witness targets a different cell from the least joint-unprotected cell. At \(D=126\), 640 counts alphabet-pair incidences and 576 counts distinct input cylinders. Theorem 4(2) needs cyclic indexing at the wraparound cell. [W2 note](w2-ex-log-carry-opus.md) · [W2 verifier](../../scripts/phase54_w2_ex_log_opus.py)

The universal implications below are **Paper proof**. Exhaustive graph classifications, window counts and explicit translations are **Finite certificate**. The published irrationality bounds and Shen's theorem are **External input**. The unanchored asymptotic sieve in W1 is **Conditional**. Single-coordinate recurrence for \(\ln 2\) and infinitely many anchored protected levels remain **Open**. Neither **Kernel-verified** nor **Lean-supported paper proof** applies to these reviews. R2-Ex-Log-Astra is a cross-provider AI review of the Opus/Neon work. Cross-provider AI review is **not independent human peer review**.

## Findings

### Critical

No critical finding. The two-coordinate and three-coordinate results do not select \(\ln 2\) itself.

### Major

1. **W1 M5 remains partly open.** Section 7 defines certification by \(M>0\) at every shift. The verifier takes \(\lfloor 2^{32}M\rfloor\) at line 1094 and tests its minimum against zero at lines 1098 and 1123–1132. This tests \(M\ge 2^{-32}\). For example, the published predicate accepts a positive margin \(2^{-33}\) and the implemented margin test rejects it. Use the exact rational sign for the decision and retain the floor for display. The demonstration also hard-codes some inputs. In particular line 1123 records one literal control for \(L_{81}\) alone. Both controls occur. The script exhibits the rational one. For the BA-243 word on digits 43–84 I checked \(\Delta=c/3^{237}\) with the following \(c\).

   ~~~text
   105807503221062902332186846911793390430196037928236223414974258461663997090486857313386698230346615376398826047020
   ~~~

   This numerator is \(1\bmod3\). Direct fraction arithmetic preserves the reduced denominator of \(L_{81}\) and gives the precise 42 control digits. The displacement is integral at every band prime, and \(3^{247}\Delta=3^{10}c\) preserves the specified normalized numerator modulo \(3^{10}\). The single-head verdict remains REJECT. On the three anchored decision rows, the computed \(\kappa\), six counts, literal controls and positive margins support their recorded decisions. The empty-anchor clause is now present, although each displayed empty-anchor rejection also has a positive proxy flag.

2. **W2 Theorem 4(3) misidentifies its explicit witness.** The first-predecessor rule at lines 585–586 and the final-state sort at line 595 select one path. They do not minimize the cell integer. Here are the two exact indices in spatial order.

   ~~~text
   least joint-unprotected t
   770607075364083476487885606249948460829053717392862550031112393571181128961
   t selected by the verifier
   1042193097256272595132882080680689041024210728929440855018638888705077774464
   ~~~

   At the true minimum, midpoint steering first succeeds at \(j=0\). The two translated windows each contain one zero. At the selected cell it first succeeds at \(j=6\), and neither window contains a zero. State Theorem 4(3) for the selected cell and pin its integer or offset. Switching to the least cell would lose the published midpoint example. Both cells pass the unprotected test at every shift. Lines 888–900 require the existence of a selected witness and print its index and zero counts. The pinned output digest and the independent digit check certify those values for this revision.

### Minor

- **W2 Theorem 3 counts words once per ordered alphabet pair.** The sums \(196,304,640\) and maxima \(30,84,252\) are correct. The unions of input words have sizes **132, 240, 576**, respectively. Section 4's final sentence describes 640 as a target cylinder count. On the single-coordinate side \(6\cdot2^D\) also counts incidences. For \(D\ge1\) the union has \(6\cdot2^D-8\) words because each of the four constant words occurs in three alphabets. Either comparison gives the claimed upper bound.
- **W2 Theorem 4(2) needs consecutive indices modulo \(G\).** In the cell containing the initial remainder phase, the two ordinary runs in \([0,G)\) have lengths \(301551347887106614523688\) and \(79745089852553913934290\). Each is smaller than the displayed \(H\). Lift the cell's index interval to \(\mathbb Z\), sieve \(H\) consecutive integers there, and reduce modulo \(G\). The residue restrictions are periodic, and \(H<G\) ensures distinct reductions. The stated Bonferroni lower bound survives.
- **W2 Theorem 2 needs the closed-cylinder endpoint convention in its proof.** A cycle emitting \(b-1\) throughout can give a rational upper endpoint whose greedy expansion terminates. For example, the quaternary graph has \(8\xrightarrow{(3,3)}8\). The rational defined by the periodic series and the irrational input lie in the same closed cylinder of width \(b^{-(p+\ell)}\). This is exactly the distance inequality used in the proof. Claiming that their *greedy digits* agree in this case is incorrect.
- **W2 §5 and §7 should specify the scope of the comparisons.** The \(j=6\) witness has digit 3 in its first coordinate. It therefore differs from either literal control word. On digits 127–252 the BA-243 control itself has counts \((0,63,63,0)\), and its multiple by 9 has counts \((4,60,59,3)\). W1's steering of either prescribed first-coordinate control and W2's separate joint zero-free witness are both valid. The reported forty- to fifty-fold proxy reduction concerns the two tested families with survivors. The bit-decay floors at the three levels do not establish an all-level relative decay rate or an arithmetic necessity for anchors at every level.

### Nit

- W1 §3 says the checks skip 19. The individual \(2/3\) test includes 19 at \(n=26,27\). The \(L_q\) nonzero-pole check and the associated paired test skip it. In W1 §2 the homogeneous \(N_n\) recurrence starts at \(n=1\), as the code does. Its initial conditions are \(N_0=0,\ N_1=2\).
- In W2 §2 “escape” means that **at least one** coordinate leaves its assigned alphabet. The rate for the observed count is a logarithmic lower bound, conventionally \(\Omega(\log N)\). W2 §5 abbreviates the evidence label as “Finite cert”. Use **Finite certificate**.
- The literal request for zero negative-exponent calls to \(\mathrm{pow}\) fails the W2 AST inspection. Its three calls with exponent \(-1\) are exact three-argument modular inverses. There is no inexact two-argument negative power in the executed source. The embedded checker by itself accepts the synthetic input \(\mathrm{pow}(2,-1)\), which would return a float if evaluated. The replay receipts below concern the current file.

## W1 closure by original finding

- **C1 closed.** Fixing one signed tail fixes that head's displacement. Fixing another tail or difference gives a common displacement. Its reduced denominator divides the full gcd. Clearing the dyadic part leaves a subset of the odd grid. At \(q=27\), \(1/9784775\) loses poles, while \(2/9784775\) keeps both denominators. I independently obtained the word-count change \(11\to8\) and the scaled boundary distances \(74702442\to45772075\). At 81 the two exhibited controls give \(14\to2,4\). Proposition 5′ now uses translation-invariant data.
- **M1 and M2 closed in the mathematical statements.** For \(n=a\ell+r\), \(2r<\ell\), Lucas gives high-digit block weights \(1,2\) for \(a=1\) and \(1,6,6\) for \(a=2\), times \(D_r\). The harmonic poles give \(2/3\) and \((12-6/2)/13=9/13\) precisely on the stated unit domains. Subtracting these from \(19/27\) gives \(1/27,4/351\). Both excluded counterexamples reproduce. At \((27,26,7)\) the three valuations are \(3,4,1\). Theorem A anchors the integral quantity \(\ell L_q\). The small Delannoy primes in §8 really divide the indicated reduced partner denominators. The claimed lower bound from the unreduced \(D_{q-1}\) has been withdrawn.
- **M3 closed in substance.** Shen's Theorem 2, equation (3), gives the alternating sum of the digit-one positions plus one for precisely this Delannoy sum. For \(q=3^m,\ m\ge1\), the two terms in the \(N_{q+1}\) recurrence have valuations \(1-m\) and at least 1. Division by \(q+1\) preserves the first valuation. Since \(v_3(D_{q+1})=m\), the denominator exponent is \(2m-1\). The general reduced-denominator law has its own **Open** status. [Shen, Theorem 2, p. 2](https://arxiv.org/pdf/2112.11135v2#page=2) · [Published article](https://doi.org/10.1093/imrn/rnac047)
- **M4 closed.** The 16-head CRT example forbids every nonzero offset on \(255255\) despite passing the size test. The replacement uses the actual prime-by-prime forbidden classes. On the unanchored \(q=243\) 252-bit grid I recovered \(H=3431667939656944756121798\), main-term floor \(181051928194749238899299\), and error \(64705475\). The two control offsets replay at \(j=19,16\). The infinite extension explicitly requires a band mass and a reciprocal-sum hypothesis.
- **M5 partial.** The two anchored promotions have exact positive margins at each of their 41 and 125 shifts. Their minimum scaled floors are \(1035226\) and \(4935774\). Independent prefix enumeration over all nine displayed anchored grids gave zero literal controls throughout. Only \((L_{27},S_{27})\) had alphabet-contained offsets, with admissible counts \(2,1,1,2,1,2\). The residual predicate and single-head control errors are identified above.
- **M6 closed.** I called the actual \(n=18\) adapter and matched all 28 original words. I recomputed 28 distinct translated words with empty intersection, with first words \(1257093599134185899\) and \(1537228672876243557\). The code retains the word list, approximation and target enclosure. The rational literal control has one inadmissible phase class and the irrational literal control has none. [Actual adapter](../../scripts/arithmetic_engine/discovery.py#L702)
- **Original Minor/Nit items closed.** The 13-depths at \(S_{242},S_{244},L_{243}\) are \(2,1,2\). The cancellations at \(S_{162}\) and \(S_{486}\), and the possible gcd increase at \(2q\), are correctly stated. The overlap comprises \((p-1)/2\) shifts and \(p+1\) bits. The strict size bound is equivalent to \(\kappa\ge0\). The paper's prime-product bounds for all four partner orders lie below \(2^{q+1}\) at \(m=3,\ldots,8\). For \(m\ge9\) all four are bounded in log base 2 by \((3+\sqrt{2q}/2)\log_2q<q+1\). This supplies only the universal-steering exclusion. All 25 transcribed \(q=9\) rows matched an independent reconstruction. The error uses a floor, and the stated equalities of minimum margins are after flooring. The unanchored \(q=27\) band scan independently gave \(46,25,58,53,50,60\). The card comment and printed numerator now match digits 2–46.

## Independent re-derivations for W2

### Carry graphs, recurrent digits and the quantitative bounds

I generated edges **backwards**. Given next carry \(t_j\) and input digit \(d\), Euclidean division of \(c_jd+t_j\) by \(b\) gives the unique previous carry \(h_j\) and output digit \(e_j\). I retained each labelled edge and computed SCCs by two depth-first passes. A longest-path calculation on the component DAG counted cyclic components and component transitions separately.

- For \(b=3,\ (4,7)\) I used all 28 carry states and all 27 ordered alphabet triples. The maximum internal labelled out-degree was 1. The heights \(0,1,2\) occurred \(2,23,2\) times. The maximum cycle length was 3 and the maximum number of component transitions was 5.
- For \(b=4,\ c=9\) the 36 ordered alphabet pairs had heights \(0,1,2\) with counts \(1,32,3\), maximum internal labelled out-degree 1, maximum cycle length **4** and maximum component transitions **5**. The smaller multipliers have sparse blocks \(1,1,1,1,1,2,3,1\), in multiplier order.
- Testing all 66 pairs \(1\le c_1<c_2\le12\) recovered the twelve ternary forcing pairs listed in W2 and zero quaternary pairs forcing four digits. For the 18 ternary predecessors, grouped by \(c_2=2,3,4,5,6,7\) and increasing \(c_1\), the witness numerators were \((1),(1,1),(1,1,1),(2,2,2,2),(1,1,1,1,2),(4,4,4)\). For each coordinate multiplier \(c\), including \(c=1\), I checked that \(cm\) and zero together use at most two ternary letters. Placing the blocks at successive factorial positions gives disjoint blocks with unbounded zero gaps and infinitely many nonzero digits. Each is an irrational avoiding witness. The scan to 12 settles sum-minimality as every later pair has sum at least 14.
- I separately recovered branching for every single multiplier through 200 in the four-digit quaternary problem and through 300 in the ternary problem. The bounded sparse-block searches reproduce all 200 quaternary witnesses and the exact 33 ternary exceptions listed in W2.

Every actual greedy orbit follows the graph, including after discarding any finite prefix. A nonbranching infinite path eventually stays on a single labelled cycle. Conversely, two internally returning edges give two closed walks with different first labels. Their concatenations are distinct. Telescoping gives \(c_ju=h_{0,j}+v_j\). For fixed initial state and \(u\), each coordinate has at most two digit representations, and labels determine the path. Thus only finitely many paths can map to one \(u\). Some of the uncountably many paths yield irrational \(u\), for which each \(c_j u\) is irrational and its fractional expansion is unique. This covers all-maximal tails, terminating alternatives and integral wraparound in Proposition 1.

Marcovecchio's **Theorem 1.1**, *Acta Arithmetica* **139** (2009), 147–184, p. 147, gives the strict inequality \(\mu(\ln2)<3.57455391<179/50\). The exponent gap gives \(|x-P/Q|\ge c_xQ^{-179/50}\) for all denominators after taking the minimum over finitely many small denominators. Zeilberger–Zudilin give the corresponding input below \(711/100\) for \(\pi\). For a quadratic irrational its minimal polynomial, evaluated at \(P/Q\) near the root and factored over the two conjugates, gives a fixed positive constant times \(Q^{-2}\). [Marcovecchio, published Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/82234#page=1) · [Zeilberger–Zudilin, published paper](https://doi.org/10.2140/moscow.2020.9.407)

For a run of \(\ell\) digits on a cycle of length \(L\) after prefix length \(p\), the rational periodic series has reduced denominator dividing \(b^p(b^L-1)\). The closed-cylinder distance bound gives \(p+\ell\le\eta p+C\). Two cyclic stays give exponent \(\eta^2\) in the next-escape recurrence. The five intervening edges change only the additive constant. One can start with a fictitious escape at place 0 and apply the same bound to the first run. Iteration gives \(M\ge\log N/(2\log\eta)-O(1)\) for the union of escapes. Constants are uniform over the finite alphabet choices. In base 4 each coordinate's two omitted counts total at most \(2H_3\). In base 3 the one omitted count equals \(H_{\min}\). Thus the sum coefficients are \(1/(4\log\eta)\) and \(1/(2\log\eta)\). Averaging gives respective maximum coefficients \(1/(8\log\eta)\) and \(1/(6\log\eta)\). Rational translation changes the Diophantine constant by at most a fixed denominator factor for the bound. Separate rational atanh enclosures reproduce every displayed coefficient bound, including \(0.196022653\) and \(0.392045306\) as lower endpoints for the two logarithm sums.

### Window words and Stoneham cells

For a finite carry path, any tail \(u_D\in[h_D/9,(h_D+1)/9)\) realizes the input and output labels when read backwards. Each fixed component itinerary has at most two cyclic stays, so its \(D\)-step paths have at most \(D+1\) choices of the division of time between them. The finitely many labelled entry and exit choices give \(O(D)\). The verifier's subset construction counts each input once for a *fixed* alphabet pair. Independently I prepended digits to explicit suffix words, tracking possible previous carries by division by 4. For every surviving \(w\) I also checked that at least one of \((9w+r)\bmod4^D,\ 0\le r<9\), has all output digits in \(T\). Keeping the union yielded the three distinct-cylinder counts above. The linear order is also attained. For \(S=\{1,2\},T=\{0,3\}\), every word \(1^s2^{D-s}\) is readable using the loop at carry 3, a digit-1 edge \(3\to6\), and the loop at 6. The words \(2^s1^{D-s}\) use the loops at 5 and 2 and a digit-2 edge \(5\to2\). Constant words need only one loop. These families give \(2D\) distinct words for each \(D\ge1\).

For the numerical checks I bounded \(\ln 2\) by \(\sum_{j=1}^{1900}1/(j2^j)\) with upper error \(1/(1901\cdot2^{1900})\). I truncated the Stoneham series at \(3^6=729\) with upper error \(2/(2187\cdot2^{2187})\). Endpoint integer parts agreed at every certified digit extraction. This reproduced both 760-place quaternary counts, all three 900-place ternary counts and the four protected-shift count triples \((2,1,2),(2,4,5),(12,14,23),(29,32,55)\), with the union last. The rational control alternates \(12\) and its multiple alternates \(21\). The square-pair defects make the BA-243 control irrational. Its multiple by 9 has all four digits by place 390 and first escapes at \(2,6,8,16,18,30\).

For \(M=1,9\), addition modulo 16 introduces a carry of 0 or 1. A residue from 0 through 3 forces the total word into \(0,\ldots,4\), each containing a zero. The truncated core has 3-depth \(m\) before multiplication, since only the last summand has that depth. After multiplying by 9 and clearing the dyadic part, the spacing to the next two-digit boundary is at least \(9/(16q)\) for \(m\ge3\). The shifted tail is \(9\epsilon_n<3/(16q)\). At \(q=9\) the truncated multiple clears by \(n=5\).

For Proposition 2, \(\lfloor4^D\rho\rfloor=\lfloor t/9\rfloor\) and \(\lfloor4^D\{9\rho\}\rfloor=t\bmod4^D\) on the entire half-open cell. This proves the proposed low-to-high carry test, including endpoints. My independent DP ran **from the leading end**. At depth zero initialize the nine cell indices \(t=0,\ldots,8\). Subdivide each cell by \(t'=4t+v,\ 0\le v<4\). With \(r=t\bmod9\), the new input digit is \(\lfloor(4r+v)/9\rfloor\), the new output digit is \(v\), and the next residue is \((4r+v)\bmod9\). Retain the last two coordinate digits needed for the next tests. Summing multiplicities and retaining the minimum prefix integer per state gives both the exact count and the genuine minimum, since future acceptance depends only on that state.

~~~text
q     single-clock N1                                          joint N2
27    19131876                                                 4209610
81    145891985508683145612                                    24463876857233310
243   1746694011516827136521610794283336098618994309966791275421772   62361648149920039256448231534008830248147528462
~~~

For a separate exhaustive grid check, write \(J=9\cdot4^D,\ \rho_0=\{4^{n_0}R\}\), and certify \(K=\lfloor JG\rho_0\rfloor\). The exact cell for index \(i\) is \(\lfloor(K+Ji)/G\rfloor\bmod J\). I enumerated surviving eight-digit cell prefixes for joint searches, inverted their half-open ranges including wraparound, and tested every remaining suffix and both reduced denominators. At \(G=125250125\), this left **2,531,225** prefix candidates and zero joint survivors. For grids \(25,54675,1225,1956955,125250125\), the respective joint survivor counts were **0, 8, 0, 446, 0**. The four single-clock counts were **0, 396, 0, 18234**. The true point was protected in each family.

### Unanchored barrier and exact witness

I recomputed \(L_q\) by collecting its three Taylor summands over \(j27^j\), and \(S_n\) by the independent three-term recurrences for \(N_n,D_n\). For a head \(a/d\) and \(G\mid d\), denominator loss at a prime \(p\mid G\) occurs precisely when \(a+c(d/G)=0\bmod p\). There is one forbidden class when \(d/G\) is a unit modulo \(p\), and none otherwise. In phase indices, multiplication by \(4^{n_0}\) permutes these classes. Factoring the complete \(G\) gave 50 primes, with one forbidden class at 19 and 31 and two elsewhere. For \(H=381296437739660528457977\) lifted consecutive indices, CRT gives each intersection's expected count to within one per residue class. Fifth-order Bonferroni gives the main-term floor \(20116880910527693211033\) and total error \(64705475\). The difference exceeds one even after allowing for the zero translate. This proves nonzero admissible steering into every joint cell at this level.

For \(j=6\) the exact unreduced grid entry \(\Delta=c/G\) is

~~~text
c = 21863272240471455670873874117544079755905004939342266926389344763740915841751604667675481363273163003
G = 24835000018849622254085582423536404777861834359538905356233594088598724681988551165754704416434129625
~~~

Both grid integers have 334 bits and their gcd is 71. The reduced numerator and denominator each have 328 bits. I checked both original head denominators after addition, the integer cell index, all 125 protection tests for each clock and all digits at positions 127–252. The translated counts in digit order \(0,1,2,3\) are **\((0,46,58,22)\)** and **\((0,54,49,23)\)**. Common translation preserves the exact signed tails and pair difference by subtraction.

## Replay receipts

The four commands ran locally on Windows 11 AMD64, CPython 3.13.13, at base commit `7e0812e972c416fdc47b9e98d7b6292c8d66d113`. The audited notes and verifiers were untracked. I compared captured stdout bytes directly within each pair and hashed the scripts before and after execution.

~~~sh
python -I -B scripts/phase54_w1_log_opus.py
python -I -B -O scripts/phase54_w1_log_opus.py
python -I -B scripts/phase54_w2_ex_log_opus.py
python -I -B -O scripts/phase54_w2_ex_log_opus.py
~~~

- **W1** — exits 0 and 0, 2.64 s and 2.55 s. The two outputs were byte-identical, 18,181 bytes, 97 LF, zero CR. The 49,449-byte script SHA-256 was `3518c9f5a2da25e983d6d0a093cbb9bb8b885e6bd0870fc4cc8073ec6d81fe55`. Stdout SHA-256 was `e264e8d06ef406e5d030f56c50fe82ef5e8ea6825400e9f9802b17a42fd00882`.
- **W2** — exits 0 and 0, 19.58 s and 19.52 s. The two outputs were byte-identical, 6,191 bytes, 33 LF, zero CR. The 32,678-byte script SHA-256 was `2dc7faa8d57beef6e83ff10af76f9ef78b731e5bb448ecdd1b5b7ec6d5531265`. Stdout SHA-256 was `6dea05b27cac1ac76a5f0605aa7577cda03e804854ec98870e0468501f2e2fac`.
- All four stderr streams were empty, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Every published script and output digest matched.
- Independent AST traversal found zero float/complex literals or constructors, genuine division nodes, infix power nodes, and assertions in either verifier. The W2 negative-exponent calls at lines **639, 837, 878** are modular inverses. I checked the ranges of all other W2 power exponents. The embedded negative tests reside in strings and are parsed separately.
- Audited note SHA-256 values were `576dc579c4568d0eea2af69b445106d398907be1153baa19c1c37dee96b3c348` (R1), `495c3849aa2386a3a2ba8708da561e72c4f30efa928585fbafb4646a376ec2fa` (W1), and `356ca4a185b80169f3f7427f6d14eeb0765b95d93f7e98797a154741d7866818` (W2).

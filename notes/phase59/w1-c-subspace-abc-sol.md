# Phase 59 Wave I C · Fixed-prime parts, radicals, and ternary avoidance

Math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, branch `research/phase-59-classical-digit-distribution`. The audit is a same-author review. Cross-model review supplies machine review only.

- **C0 · Paper proof, unconditional.** The fixed-prime parts of the numerator and norm are subpower, and the norm has exponent one. The sole external theorem is the published \(p\)-adic Subspace Theorem.
- **C1 · Conditional.** Ordinary rational \(abc\) gives numerator and norm radicals of exponent one. For the golden ratio the numerator in this deduction is \(2p-q\), where \(p=\lfloor q\varphi\rfloor\).
- **C2 · Paper proof and Open.** Late outer trits preserve parity, and the resulting dyadic norm valuations are bounded. A one-cut congruence construction admits squarefree avoiding data at arbitrarily large cuts. Obtaining a power-sized divisor on infinitely many **genuine** avoiding cuts remains open.

## C0 · Unconditional fixed-prime parts

For a nonzero integer \(n\), let \([n]_T=\prod_{\ell\in T}\ell^{v_\ell(n)}\). Fix \(b\ge2\), a positive nonsquare integer \(d\), and a finite prime set \(T\). Write \(B=\{\ell:\ell\mid b\}\), \(q=b^m\), \(\alpha=\sqrt d\), \(P=\lfloor q\alpha\rfloor\), \(D=dq^2-P^2\). Then

$$
[P]_T=q^{o(1)},\qquad [D]_T=q^{o(1)},\qquad D=q^{1+o(1)}.
$$

**External input.** In dimension two the \(p\)-adic Subspace Theorem gives the following implication. Fix a finite set of places \(S\) containing \(\infty\). At each place fix two independent linear forms with coefficients algebraic over \(\mathbb Q\), embedded in \(\mathbb C\) or \(\overline{\mathbb Q}_\ell\) as appropriate. For fixed \(C,\delta>0\), the primitive integer vectors \(x\) with \(\prod_{\nu\in S}|L_{1,\nu}(x)L_{2,\nu}(x)|_\nu\le C\|x\|_\infty^{-\delta}\) lie in finitely many proper rational linear subspaces. Evertse gives this normalization in Theorem 1.1, inequality (1.1), and applies it with two forms in two variables in the example immediately preceding §2. The original publication metadata and Evertse's exact formulation were checked on 2026-12-11. [Schlickewei, Arch. Math. 29 (1977), 267–270](https://link.springer.com/article/10.1007/BF01220404) · [Evertse, *The \(p\)-adic Subspace Theorem*, May 2011, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

**Paper proof.** The argument works for any integer \(P=P_m>0\) with \(|P-q\alpha|\le L\) eventually, for fixed \(L>0\). Use \(|D|\) for this generality. Since \(d\) is nonsquare, \(D\ne0\). The floor has \(0<q\alpha-P<1\) and \(0<D<2\alpha q\). The general size bound is \(|D|\le L(2\alpha+L)q\). At the real place \(X-\alpha Y,Y\) have determinant \(1\), and their product at \((P,q)\) has absolute value

$$
q|P-q\alpha|=\frac{|D|}{\alpha+P/q},
\qquad \alpha \le \alpha+P/q\le 2\alpha+L.
$$

Take \(S=\{\infty\}\cup B\cup T\) and normalize \(|\ell|_\ell=\ell^{-1}\). For \(\ell\in B\), use \(X,Y\). The product at these places is \(1/(q[P]_B)\), including composite radices and repeated prime factors of \(b\). For \(\ell\in T\setminus B\), use one system of forms for each bound.

1. Use \(X,Y\) for the numerator. Since \(\ell\nmid q\), the factor is \(|P|_\ell\).
2. Use \(X-\alpha_\ell Y,X+\alpha_\ell Y\) for the norm, with \(\alpha_\ell\) either root of \(X^2-d\) in \(\overline{\mathbb Q}_\ell\). These coefficients are algebraic over \(\mathbb Q\). The determinant \(2\alpha_\ell\) is nonzero in characteristic zero, including at \(\ell=2\) and at ramified primes. Multiplicativity and \((P-\alpha_\ell q)(P+\alpha_\ell q)=-D\) give exactly \(|D|_\ell\), including at \(\ell=2\). Either choice of root gives the same product.

Thus the two unnormalized products at \((P,q)\) are

$$
\Lambda_P=\frac{|D|}{(\alpha+P/q)\,q[P]_{B\cup T}},
\qquad
\Lambda_D=\frac{|D|}{(\alpha+P/q)\,q[P]_B[D]_{T\setminus B}}.
$$

For \(g=\gcd(P,q)\) the primitive pair \((a,v)=(P/g,q/g)\) has projective height \(H=\max(a,v)\le A q\), where \(A=\max(1,\alpha+L)\). Homogeneity leaves both raw products unchanged on division by \(g\). The scaling multiplier is \(\prod_{\nu\in S}|g|_\nu^{-2}=1\), since all prime factors of \(g\) lie in \(B\). In particular the non-unit \(2\)-adic determinant in some applications makes no change to this argument.

For either system, fix \(\delta>0\) before varying \(m\). If \(\Lambda\le q^{-\delta}\), then \(\Lambda\le A^\delta H^{-\delta}\). A proper rational line with second coordinate nonzero has constant rational slope \(a/v\). Each such line contains at most one primitive pair with positive second coordinate. Moreover \(a/v=P/q\to\alpha\), so only finitely many \(m\) can lie on any fixed such line, even allowing repeated primitive pairs. The line with second coordinate zero gives no \(m\). Consequently each product is \(>q^{-\delta}\) for all sufficiently large \(m\). Applying this to \(\Lambda_P\) gives both

$$
[P]_{B\cup T}< Lq^\delta,\qquad
|D|>\alpha q^{1-\delta}.
$$

Applying it to \(\Lambda_D\) gives \([D]_{T\setminus B}<Lq^\delta\). For each \(\ell\in B\), the first bound, for every \(\delta>0\), gives \(v_\ell(P)=o(m)\). In contrast \(v_\ell(dq^2)=v_\ell(d)+2m v_\ell(b)\) has positive linear slope. Eventually the smaller valuation in \(dq^2-P^2\) is \(2v_\ell(P)\), so \(v_\ell(D)=2v_\ell(P)\) exactly, also for a signed norm and at \(\ell=2\). Since the prime sets are finite, the product of their subpower parts is subpower. Equivalently, one can use \(\delta=\eta/4\) in the two product estimates for a target exponent \(\eta\), so \(L^3 q^{3\eta/4} < q^\eta\) eventually for any fixed \(L \ge 1\), then let \(\eta\downarrow0\). The upper and lower bounds for \(|D|\) give its exponent one. The threshold in \(m\) is ineffective.

### Golden ratio and fixed shifts

**Paper proof.** For \(\varphi=(1+\sqrt5)/2\), put \(p=\lfloor q\varphi\rfloor\), \(Z=2p-q\), \(F=q^2+pq-p^2\). Then

$$
0<q\sqrt5-Z<2,\qquad 5q^2-Z^2=4F.
$$

The bounded-error argument for \(\alpha=\sqrt5\) controls \(Z\) and \(4F\). It gives \([Z]_T,[F]_T,[4F]_T=q^{o(1)}\) and \(F,4F=q^{1+o(1)}\). There is also direct C0 control \([p]_T=q^{o(1)}\). Use \((X-\varphi Y,Y)\) at \(\infty\) and \((X,Y)\) at every finite place on \((p,q)\). The product is \((q\varphi-p)/[p]_{B\cup T}\) and the same primitive-vector argument applies, with slope limit \(\varphi\). For \(\ell\mid b\) it also gives \(v_\ell(F)=2v_\ell(p)\) eventually, since \(v_\ell(p)<v_\ell(q)\) makes \(-p^2\) the unique term of minimum valuation in \(F\).

For every fixed \(j\in\mathbb Z\) the C0 argument also controls \(P+j\), the fixed-prime part of \(|dq^2-(P+j)^2|\), and the size of this absolute norm. Take \(L=|j|+1\) and discard the finitely many cuts with \(P+j\le0\).

## C1 · Radicals under ordinary rational \(abc\)

**Conditional.** Assume that for every \(\varepsilon>0\) there is \(K(\varepsilon)>0\) such that \(C\le K(\varepsilon)\operatorname{rad}(ABC)^{1+\varepsilon}\) for pairwise coprime positive integers \(A+B=C\). The December 7 Alpöge release supplies statements with proof placeholders. The argument below uses the explicit hypothesis just stated and is independent of C0. [December 7 statements archive](https://alpo.ge/statements_only.tar.gz) · [December 7 statement inventory](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/alpoge-statements.pdf)

Fix \(b,d\) as in C0. This proof applies to any positive integer \(P\le Uq\) with \(0<|D|=|dq^2-P^2|\le Vq\) for constants \(U,V>0\) independent of \(m\). For the floor one can take \(U=\alpha\), \(V=2\alpha\). One may pass to an eventual range for a shifted numerator.

Set \(g=\gcd(P,q)\), \(a=P/g\), \(v=q/g\), \(E=D/g^2\). The divisibility of \(P,q\) by \(g\) makes \(a,v,E\) integers, with \(E\) retaining the sign of \(D\). Coprimality of \(a,v\) gives

$$
h=\gcd(a^2,|E|,dv^2)=\gcd(a^2,dv^2)=\gcd(a^2,d)\mid d.
$$

The middle equality follows from \(a^2+E=dv^2\), and the last follows prime by prime. For \(E>0\) take \((A,B,C)=(a^2,|E|,dv^2)/h\). For \(E<0\) take \((A,B,C)=(dv^2,|E|,a^2)/h\). Each ordered triple is positive and has \(A+B=C\). Its overall gcd is exactly one by construction. A divisor common to any two terms divides the third, so the terms are pairwise coprime. In both signs \(C\ge dv^2/h\ge q^2/g^2\). The factor \(h\) can contain prime powers. For example \(b=3,d=8,m=1\) gives \(P=8\), \(q=3\), \(D=8\), \(g=1\), \(h=8\), and \((A,B,C)=(8,1,9)\).

Write \(R_0=\operatorname{rad}(db)\), \(R=\operatorname{rad}(ABC)\) and \(W=\operatorname{rad}(P)\operatorname{rad}(|D|)\). Every prime of \(v\) divides \(b\), primes of \(a\) divide \(P\), and primes of \(|E|\) divide \(|D|\). Therefore

$$
R\le R_0 a|E|\le R_0UV\,q^2/g^3,\qquad R\le R_0 W .
$$

The first bound uses the **reduced** numerator \(a\), which retains a third power of \(g\) in the denominator. For fixed \(\varepsilon>0\) set \(K_0=K(\varepsilon)R_0^{1+\varepsilon}\). The first radical bound and \(abc\) give

$$
q^2/g^2\le K_0(UVq^2/g^3)^{1+\varepsilon},
\qquad
g^{1+3\varepsilon}\le K_0(UV)^{1+\varepsilon}q^{2\varepsilon}.
$$

With \(C_g=[K_0(UV)^{1+\varepsilon}]^{1/(1+3\varepsilon)}\), the second radical bound gives

$$
W\ \ge\ (K_0 C_g^2)^{-1/(1+\varepsilon)}q^{2/(1+3\varepsilon)} .
$$

Indeed \(q^2/g^2\le K_0 W^{1+\varepsilon}\) and \(2-4\varepsilon/(1+3\varepsilon)=2(1+\varepsilon)/(1+3\varepsilon)\). Use \(\operatorname{rad}(P)\le Uq\) and \(\operatorname{rad}(|D|)\le Vq\) to bound each radical below by a constant times \(q^{2/(1+3\varepsilon)-1}\). Divide the logarithms by \(\log q\) for \(m\ge1\). For each fixed \(\varepsilon\) the logarithms of all fixed constants vanish in the limit. Taking \(\varepsilon\downarrow0\) in the resulting lower limits gives

$$
\frac{\log \operatorname{rad}(P)}{\log q}\longrightarrow1,\qquad
\frac{\log \operatorname{rad}(|D|)}{\log q}\longrightarrow1 .
$$

For the shifted numerator \(P_j=\lfloor q\sqrt d\rfloor+j\), choose the eventual range \(P_j>0\). If \(j\le0\), then \(P_j<q\sqrt d\) and \(D_j>0\). If \(j\ge1\), irrationality gives \(P_j>q\sqrt d\) and \(D_j<0\). In both cases the error is at most \(|j|+1\), so \(U=\alpha+|j|+1\) and \(V=(|j|+1)(2\alpha+|j|+1)\) suffice. The above normalization and coprimality proof are valid in either sign.

For \(\varphi\), apply the same inequality with \(d=5\) and numerator \(Z=2p-q\), which is positive for all \(q\ge1\). The norm is \(4F\) and \(1\le\operatorname{rad}(4F)/\operatorname{rad}(F)\le2\), so the log-radical conclusions apply to \(Z,4F,F\). This substitution gives no log-radical conclusion for \(p\) itself. The identity \(p(p-q)+F=q^2\) introduces both \(p\) and \(p-q\) on the radical side, so an estimate of their product from this identity would need a further argument to control \(p\) individually.

### Lean 4 blueprint for Wave III

The following code specifies the hypothesis and the proof interfaces. The final theorem should take `abc : RationalABC` explicitly. In the blueprint, `Nat.sqrt` defines the integer floor with no real coercion inside the norm. The signed norm and `Int.natAbs` handle both sides of the root before division in \(\mathbb N\).

~~~lean
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Phase59C1

def rad (n : ℕ) : ℕ := n.primeFactors.prod id

structure RationalABC : Prop where
  bound : ∀ ε : ℝ, 0 < ε →
    ∃ K : ℝ, 0 < K ∧ ∀ A B C : ℕ,
      0 < A → 0 < B → 0 < C → A + B = C → Nat.Coprime A B →
      (C : ℝ) ≤ K * Real.rpow (rad (A * B * C) : ℝ) (1 + ε)

def signedNorm (d q n : ℕ) : ℤ :=
  (d : ℤ) * (q : ℤ) ^ 2 - (n : ℤ) ^ 2

def shiftedPrefix (b d m : ℕ) (j : ℤ) : ℕ :=
  ((Nat.sqrt (d * (b ^ m) ^ 2) : ℤ) + j).toNat

def Normalization (b d q n : ℕ) : Prop :=
  let D := signedNorm d q n
  let g := Nat.gcd n q
  let a := n / g
  let v := q / g
  let E := D.natAbs / g ^ 2
  let h := Nat.gcd (a ^ 2) (d * v ^ 2)
  Nat.Coprime a v ∧ g ^ 2 ∣ D.natAbs ∧
    h = Nat.gcd (a ^ 2) d ∧ h ∣ E ∧
    ∃ A B C : ℕ, 0 < A ∧ 0 < B ∧ 0 < C ∧ A + B = C ∧
      Nat.Coprime A B ∧ v ^ 2 ≤ C ∧
      rad (A * B * C) ≤ rad (d * b) * a * E ∧
      rad (A * B * C) ≤ rad (d * b) * rad n * rad D.natAbs

def PowerBounds (b d : ℕ) (U V : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → 2 ≤ b → 0 < d → 0 < U → 0 < V →
    ∃ G R : ℝ, 0 < G ∧ 0 < R ∧ ∀ m n : ℕ,
      let q := b ^ m
      let D := signedNorm d q n
      0 < n → D ≠ 0 → (n : ℝ) ≤ U * (q : ℝ) →
      (D.natAbs : ℝ) ≤ V * (q : ℝ) →
      (Nat.gcd n q : ℝ) ≤ G * Real.rpow (q : ℝ) (2 * ε / (1 + 3 * ε)) ∧
      (rad n : ℝ) * (rad D.natAbs : ℝ) ≥
        R * Real.rpow (q : ℝ) (2 / (1 + 3 * ε))

def RadicalExponentOne (b : ℕ) (f : ℕ → ℕ) : Prop :=
  Filter.Tendsto
    (fun m => Real.log (rad (f m) : ℝ) / Real.log ((b : ℝ) ^ m))
    Filter.atTop (nhds 1)

def ShiftedConclusion (b d : ℕ) (j : ℤ) : Prop :=
  2 ≤ b → 0 < d → (∀ t : ℕ, t ^ 2 ≠ d) →
    RadicalExponentOne b (fun m => shiftedPrefix b d m j) ∧
    RadicalExponentOne b
      (fun m => (signedNorm d (b ^ m) (shiftedPrefix b d m j)).natAbs)

def ConditionalPowerBounds : Prop :=
  RationalABC → ∀ (b d : ℕ) (U V : ℝ), PowerBounds b d U V

def ConditionalShiftedConclusion : Prop :=
  RationalABC → ∀ (b d : ℕ) (j : ℤ), ShiftedConclusion b d j

def phiPrefix (q : ℕ) : ℕ := (Nat.sqrt (5 * q ^ 2) + q) / 2

def phiNumerator (q : ℕ) : ℕ := (2 * (phiPrefix q : ℤ) - q).toNat

def phiNorm (q : ℕ) : ℕ :=
  let p : ℤ := phiPrefix q
  ((q : ℤ) ^ 2 + p * q - p ^ 2).natAbs

def ConditionalPhiConclusion : Prop :=
  RationalABC → ∀ b : ℕ, 2 ≤ b →
    RadicalExponentOne b (fun m => phiNumerator (b ^ m)) ∧
    RadicalExponentOne b (fun m => phiNorm (b ^ m))

end Phase59C1
~~~

1. Prove a normalization lemma with premises `2 ≤ b`, `0 < d`, `q = b ^ m`, `0 < n`, and `signedNorm d q n ≠ 0`. Work with exact divisibility and `Nat.div_mul_cancel` before using equalities in the quotients. Split the sign in \(\mathbb Z\), use the two normalized triples from the proof, and use prime factors to show \(h\mid d\) and coprimality after dividing by \(h\).
2. For the two radical bounds, show `rad (A * B * C)` has prime support contained in that of `(d*b)*a*E` and in that of `(d*b)*n*D.natAbs`. Bound the prime-factor products using \(\operatorname{rad}(x)\le x\) for \(x>0\) and submultiplicativity. A support inclusion alone is used for \(\operatorname{rad}(ABC)\), which is squarefree.
3. Prove `ConditionalPowerBounds` by introducing `abc : RationalABC` and using the explicit \(C_g\) and \(W\) constant above. Obtain \(K\) from `abc.bound` before introducing \(m,n\). Cast the exact divisibility identities into \(\mathbb R\) only after establishing positive \(g,v\) and nonzero norm. The real proof uses positive-base `Real.rpow` product and exponent rules.
4. Prove `ConditionalShiftedConclusion` with the two integer square-root brackets and eventual positivity of the shifted integer. Squeeze each log ratio on the eventual range \(m\ge1\) using \(\log((b:\mathbb R)^m)=m\log b\). For a desired lower error \(\eta>0\), fix \(\varepsilon\) with \(2/(1+3\varepsilon)-1>1-\eta/2\), then absorb the fixed log constants for large \(m\). Prove `ConditionalPhiConclusion` using the square-root brackets to identify `phiPrefix`, the positivity of \(Z\), and \(4F=5q^2-Z^2\) in \(\mathbb Z\). Apply `PowerBounds` to the resulting bounded-error sequence.

## C2 · What avoidance would have to force

Use \(q_m=3^m\), \(P_m=\lfloor q_m\sqrt d\rfloor\), \(D_m=dq_m^2-P_m^2\). For the \(\sqrt5\) target the interval test is on the **raw square residue** \(r_m=(P_m^2\bmod q_m)/q_m=\{-D_m/q_m\}\), where the braces denote fractional part. The closed forcing union is \(I=[0,1/20000]\cup[4/81,1/2]\). [Phase 58 forcing bands and exact modular survivors](../phase58/w1-a1-ternary-union-sol.md)

### Exact consequences of the linked cuts

**Paper proof, unconditional.** If \(Q=3^k\) and \(w=P_{m+k}-QP_m\) is the integer for the next \(k\) trits, then

$$
D_{m+k}=Q^2D_m-2QP_mw-w^2,\qquad
Q^2D_m-D_{m+k}=w(2QP_m+w).
$$

Any \(s^2\) common to both norms divides the product on the right. Conversely a square divisor of that product and of \(Q^2D_m\) transfers to the later norm. These identities hold with symbolic trits as soon as the polynomial definitions hold.

Under eventual omission of 1, the late word satisfies \(w=2u\) for an integer \(u\). This forces a factor \(4\) in the product and preserves the parity of \(P_m\). In the \(\sqrt5\) branch \(D_m\) is odd if \(P_m\) is even, and \(D_m\equiv4\pmod8\) if \(P_m\) is odd, since \(q_m^2\equiv1\pmod8\). In the \(\sqrt2\) branch \(v_2(D_m)=0\) for odd \(P_m\) and \(1\) for even \(P_m\). For \(\sqrt8\) the orders for \(P_m\) odd, \(P_m\equiv2\pmod4\), and \(P_m\equiv0\pmod4\) are \(0,2,3\), respectively. These are congruence identities at every cut and exclude any unbounded dyadic norm exponent in these cases. For \(\varphi\) with \(q_m\) odd, \(F_m=q_m^2+p_m q_m-p_m^2\) is always odd.

An all-zero late block of length \(k\) gives \(P_{m+k}=3^kP_m\) and \(D_{m+k}=9^kD_m\). Each late 2 instead has \(P_{m+1}\equiv2\pmod3\) and resets \(v_3(P_{m+1})=v_3(D_{m+1})=0\). An all-2 block gives \(P_{m+k}+1=3^k(P_m+1)\). Thus C0, also applied to the shift \(P+1\), unconditionally forbids cofinally occurring constant outer blocks with length at least a fixed positive fraction of their terminal cut. It allows sublinear blocks and mixed outer blocks. The fixed factor \(4\) in linked differences yields no growing power of 2 in either norm.

**Conditional on rational \(abc\).** For a positive integer \(N\), let \(s_{\max}(N)=\prod_{\ell\mid N}\ell^{\lfloor v_\ell(N)/2\rfloor}\). Prime by prime,

$$
s_{\max}(N)\le\frac{N}{\operatorname{rad}(N)}\le s_{\max}(N)^2.
$$

In particular \(s^2\mid D_m\) gives \(\operatorname{rad}(D_m)\le D_m/s\). C1 and \(D_m=O(q_m)\) exclude \(s\ge q_m^\eta\) at arbitrarily large \(m\), for any fixed \(\eta>0\). A power-sized loss in \(D_m/\operatorname{rad}(D_m)\) would conversely force a square divisor with a power-sized square root, at worst halving the exponent.

### Squarefree one-cut controls

**Paper proof, unconditional.** For each fixed \(0<\gamma<1/2\), at every sufficiently large \(m\) and for **every** specified ternary suffix of length \(1\le H\le\gamma m\) with digits in \(\{0,2\}\) ending in 2, the following data exist. Write \(q=3^m\), \(M=3^H\), and \(w\) for the suffix value. There are squarefree integers \(P,N\) such that

$$
2q\le P<3q,\quad P\equiv w\pmod M,\quad
q/1000<N<q,\quad N\equiv5q^2-P^2\pmod q,\quad
(P^2\bmod q)/q\notin I .
$$

In particular \(0<N<2P+1\) and both radicals equal the integers themselves. For any fixed \(T\) their \(T\)-parts are bounded by \(\prod_{\ell\in T}\ell\). Both integers are coprime to \(q\), and the construction uses only that coprimality. It preserves the one-cut congruence, the norm-size bounds, the specified suffix and avoidance of the raw union. Its integer \(N\) is the least positive residue of \(5q^2-P^2\) modulo \(q\). The equality \(N=5q^2-P^2\) and successive-cut normalization are outside this construction.

To construct the data, run \(P\) through the progression \(2q+w,2q+w+M,\ldots<3q\), and use \(N=(-P^2\bmod q)\). Because \(P\equiv2\pmod3\), any two such \(P_1,P_2\) have \(3\nmid P_1+P_2\). Hence \(P_1^2\equiv P_2^2\pmod q\) implies \(P_1\equiv P_2\pmod q\). The map is a bijection from the progression onto all \(N\in(0,q)\) with \(N\equiv-w^2\pmod M\), by equal cardinality \(q/M\). Restrict \(N/q\) to

$$
J=(1/1000,1/2)\ \cup\ (1-4/81,1-1/20000).
$$

Then \(r=1-N/q\) belongs to the complement of \(I\). Let \(\theta=|J|=1/2-1/1000+4/81-1/20000\) and \(\sigma=\sum_{\ell\text{ prime},\,\ell\ne3}\ell^{-2}\). There are \(\theta q/M+O(1)\) candidates before removing square divisors. For each \(\ell\ne3\), a progression condition and \(\ell^2\) divisibility combine into one progression modulo \(M\ell^2\). In the full numerator interval this excludes at most \(q/(M\ell^2)+1\) values of \(P\). The two allowed norm intervals exclude at most \(\theta q/(M\ell^2)+2\) values of \(N\). Only primes up to \(\sqrt{3q}\) can contribute. The union bound leaves at least

$$
\bigl(\theta-(1+\theta)\sigma\bigr)q/M-O(\sqrt q)
$$

survivors with absolute error constants independent of the suffix. The coefficient is positive. Indeed

$$
\sigma\le \sum_{\ell\in\{2,5,7,11,13,17,19,23\}}\ell^{-2}+1/48
<\frac{\theta}{1+\theta}.
$$

For the tail, each odd \(n\ge25\) has \(1/n^2<1/(n^2-1)\), and the latter terms sum to \(1/48\) by telescoping. The strict rational comparison is also in the verifier. Since \(q/M\ge q^{1-\gamma}\), the number of survivors grows without bound. At most one of them satisfies \(N=5q^2-P^2\), since \(0<N<2P+1\) would then identify the genuine floor. The least surviving \(P\) with unequal norm is an explicit deterministic choice. This establishes a barrier for these one-cut positional and congruence data even with squarefree radicals. Phase 58 gives complementary finite linked controls modulo fixed dyadic moduli, with the exact floor identity still missing. [Phase 58 linked controls](../phase58/w1-a1-ternary-union-sol.md#3-long-exact-modular-survivors-and-a-cycle-in-the-relaxed-graph)

### Wave II handoff

- **Unconditional route.** From the linked identities on one genuine trajectory plus eventual trit omission or eventual raw interval avoidance, derive a fixed finite prime set \(T\), a fixed \(\eta>0\), and arbitrarily large \(m\) with a \(T\)-supported divisor \(\ge q_m^\eta\) of \(P_m\), \(P_m+j\) for one fixed \(j\), or the corresponding absolute norm. For a named prime this is a valuation \(\ge c m\) for fixed \(c>0\). C0 closes that implication by itself.
- **Conditional route.** With the same genuine-cut quantifiers, derive \(s_m^2\mid D_m\) with \(s_m\ge q_m^\eta\), or equivalently a power-sized loss of \(D_m/\operatorname{rad}(D_m)\), allowing a change in exponent. The primes may vary with \(m\). C1 closes this implication under rational \(abc\).
- **Open input from A1.** The missing step in both routes is a power-sized divisor forced by avoidance on one genuine trajectory. The one-cut squarefree construction locates the loss of positional information in the relaxation. The equality and carry constraints tie distinct genuine cuts to the same algebraic root and are available for a further argument.

## Finite certificate and replay

The [exact Python verifier](../../scripts/phase59_w1_c_subspace_abc_sol.py) audits its own AST for floating and complex literals and references, true division, and optimization-sensitive assertions. Its arithmetic uses integers and `Fraction`. It uses integer square-root brackets, independent trial factorization and divisibility checks, exact rational local-product factors after the archimedean error is factored out, and integer-power comparisons. For each finite \(abc\) triple and \(\varepsilon=r/s\) in the test, it takes \(K^s=C^s/R^{s+r}\) for that triple, with \(R=\operatorname{rad}(ABC)\). This verifies the algebraic rearrangements with exact arithmetic. Uniformity of \(K(\varepsilon)\) remains the hypothesis of C1. The finite radical grid reports the largest integer \(k\in[0,8]\) with \(\operatorname{rad}(n)^8\ge q^k\), minimized over the stated samples with \(m\ge1\).

- Quadratic range \(b\in\{2,3,5,6,10,12\}\), \(d\in\{2,3,5,8,12,18,27\}\), \(0\le m\le6\), \(j\in\{-2,-1,0,1,2\}\). It covers 294 floors, 1,139 positive shifted numerators and 42 golden-ratio cuts. The 37 skipped shifts have nonpositive numerator. Finite prime support is \(\{2,3,5,7,11,13\}\) together with base support. There are 1,800 valuation checks under the strict-order hypothesis and ten observed normalization factors \(h=1,2,3,4,5,8,9,12,18,27\). The grid minima in eighths for \(P,|D|,Z,F\) are \(2,0,2,0\).
- Linked-cut range \(d\in\{2,5,8\}\), \(0\le m\le16\), \(k\in\{1,2,4\}\). There are 51 parity checks and 153 linked square-divisor checks, including 19 constant-0 blocks and 22 constant-2 blocks. The congruence control covers every outer suffix ending in 2 for \(6\le m\le10\), \(1\le H\le\lfloor m/2\rfloor\), with 19,327 squarefree survivors across 75 suffix cases and a minimum of six. A separate trial factorization checks the first survivor of every case against the squarefree sieve. Every case has a survivor with unequal exact norm. The first is \(q=729\), \(H=1\), \(w=2\), \(P=1478\), \(N=329\), giving raw residue \(400/729\) and exact norm \(472721\).
- Hail replay used CPython 3.14.4 on Linux x86_64. The exact workspace script bytes were passed over SSH into a memory-backed file and run with `python3 -I -B <script>` and `python3 -I -B -O <script>`. Both exited 0 with zero stderr bytes and byte-identical stdout of 477 bytes. The calculation is deterministic.
- Script SHA-256 `97962687f6356b366c04cca07eed9dc5d40018720bc15bbe27b3d48f4760b53a`. Stdout SHA-256 `27d9dd6c4ac55c16c461b22d0921541b9e60d4ebdf4ebd9310c82aa488e87b69`.
- The Lean blueprint listing typechecked with Lean 4.36.0 on Hail using `lake env lean --stdin`, with exit 0 and empty stdout and stderr. This check covers the declarations and interfaces. The mathematical proof obligations are the Wave III work described above.

**Audit verdicts.** C0 is proved as stated with the identified external input, including primitive reduction, both local form systems and base-prime dominance. C1 is conditional on ordinary rational \(abc\). Both signs and the bounded \(h\) pass the normalization audit. C2 proves the valuation identities and the stated restricted countermodel. The avoidance-to-divisor implication for genuine linked cuts is open. The finite certificate covers identities evaluated on the stated bounded instances.

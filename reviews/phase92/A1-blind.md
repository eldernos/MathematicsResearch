# Phase 92 · Package A1-blind · Independent overhead bounds

**Verdict.** For every continuous encoder whose outputs are all binary normal, uniform recovery of the source has overhead tending to infinity. The same conclusion holds under the weaker hypothesis that the image is closed and has empty interior. No rate such as \(\log\log n\) is proved here, and a concrete encoder with overhead \(o(n)\) shows that no linear lower bound is necessary.

| Question | Conclusion | Status |
| --- | --- | --- |
| Can \(r(n)\) stay bounded? | No. In fact \(r(n)\to+\infty\) | Proved |
| Can \(r(n)\) have a bounded subsequence? | No | Proved |
| Necessary growth or summability rate for a deadline \(g(n)\) | Only \(g(n)\to+\infty\) | Proved; no stronger rate |
| Individual overhead \(L_X(n)-n\) | \(\limsup=\infty\) on a comeager set; bounded limsup is meager | Proved |
| Whether \(L_X(n)-n\to+\infty\) for every \(X\), or even for comeager \(X\) | Not settled | Open |

**Provenance.** Blind independent analysis on base commit `6f91ee813486a2f5225b896e62853064495a87d4`. The only external control used is the equal-length counting argument in the Phase 91 Collatz edits note: uniform recovery of \(N\) bits from \(N\) bits is impossible once every length-\(N\) output appears. No dispatch text and no builder draft were consulted. Cross-model review is not independent human peer review. **Paper proof** below. No Lean verification, priority claim, or benchmark change.

## 1. Setting and elementary comparisons

Let \(\mathcal{X}=\{0,1\}^{\mathbb{N}}\) carry the product topology, and let \(F:\mathcal{X}\to\mathcal{X}\) be continuous. Write \(X_{<n}\) for the prefix of length \(n\), and write \(\mathcal{N}\) for the set of binary normal sequences: for every finite word \(w\), the frequency of overlapping occurrences of \(w\) in \(Y_{<N}\) tends to \(2^{-|w|}\). The standing hypothesis is \(F(\mathcal{X})\subset\mathcal{N}\).

For \(n\ge 1\), let \(L(n)\) be the least \(L\in\mathbb{N}\cup\{+\infty\}\) such that
\[
F(X)_{<L}=F(X')_{<L}\implies X_{<n}=X'_{<n}
\]
for all \(X,X'\). For a fixed source \(X\), let \(L_X(n)\) be the least \(L\) such that the same implication holds for every \(X'\) once \(F(X')_{<L}=F(X)_{<L}\). Set \(r(n)=L(n)-n\), with the usual arithmetic in the extended integers, and set \(R(n)=\max_{1\le j\le n}r(j)\).

Three comparisons are used repeatedly.

1. **Pigeonhole.** For every map on all of \(\mathcal{X}\), finite or not, \(L(n)\ge n\) whenever \(L(n)<+\infty\). There are \(2^n\) input prefixes and only \(2^L\) output prefixes of length \(L<n\).
2. **Monotonicity.** If \(L(m)<+\infty\) for some \(m>n\), then \(L(n)\le L(m)\). Hence either \(L(n)<+\infty\) for every \(n\), or \(L(n)=+\infty\) for all sufficiently large \(n\). In the second case \(r(n)\to+\infty\) holds in the extended sense.
3. **Compactness.** Continuity and compactness make \(K:=F(\mathcal{X})\) compact, hence closed. If every \(L(n)\) is finite, then \(F\) is injective, hence a homeomorphism from \(\mathcal{X}\) onto \(K\), and \(L(n)\) is the uniform prefix modulus of \(F^{-1}\). In that case \(L(n)=\max_X L_X(n)\).

The set \(\mathcal{N}\) meets every cylinder and contains no cylinder: every cylinder contains an eventually constant sequence, and an eventually constant sequence is not normal. The same is true of the simply normal sequences, those for which the frequencies of \(0\) and \(1\) both tend to \(1/2\). Consequently every subset of \(\mathcal{N}\) has empty interior. If the subset is closed, it is nowhere dense.

The equal-length control applies as soon as \(L(n)=n\). Then each of the \(2^n\) input prefixes determines a unique output prefix of length \(n\), these output prefixes are distinct, and therefore every word of length \(n\) occurs. The control records that this counting uses equal lengths and does not by itself exclude a positive additive overhead. The argument below supplies the missing lower bound, and it does so without assuming that every output word of every length appears.

## 2. Uniform overhead tends to infinity

**Theorem A.** Let \(F:\mathcal{X}\to\mathcal{X}\) be continuous and suppose \(F(\mathcal{X})\subset\mathcal{N}\). Then \(r(n)\to+\infty\). In particular \(r(n)\) is unbounded, \(r(n)\) has no bounded subsequence, and \(R(n)\to+\infty\).

**Theorem B.** The same conclusion holds if the normality hypothesis is replaced by the assumption that \(K=F(\mathcal{X})\) is closed and has empty interior.

Normality is used only to obtain empty interior of the closed image. Simple normality is therefore enough for Theorem A. Theorem B is the form proved below.

### Proof of Theorem B

If \(L(n)=+\infty\) for some \(n\), then \(L(m)=+\infty\) for all \(m\ge n\), and there is nothing to prove. Assume henceforth that \(L(n)<+\infty\) for every \(n\). Then \(F\) is injective, \(K\) is closed, and the empty-interior hypothesis says that \(K\) contains no cylinder.

The integer \(r(n)\) is nonnegative. Fix an integer \(c\ge 0\), and suppose for contradiction that the level set
\[
\mathcal{G}_c=\{n\ge 1:r(n)=c\}
\]
is infinite. For \(n\in\mathcal{G}_c\) one has \(L(n)=n+c\). For each input word \(u\) of length \(n\), define
\[
S_u=\{F(X)_{<n+c}:X_{<n}=u\}.
\]
Recovery makes the sets \(S_u\) pairwise disjoint, and each is nonempty. Their union \(\mathcal{P}_n\) is the set of realized output prefixes of length \(n+c\), so \(|\mathcal{P}_n|\le 2^{n+c}\). The average cardinality \(|S_u|\) is therefore at most \(2^c\). If \(u\) is a prefix of \(u'\), every word in \(S_{u'}\) extends a word in \(S_u\).

**Claim.** For every integer \(k\ge 1\) there exists \(N_k\) such that every \(n\in\mathcal{G}_c\) with \(n\ge N_k\) satisfies \(|S_u|\ge k\) for every input word \(u\) of length \(n\).

The claim yields the contradiction. Take \(k=2^c+1\). For large \(n\in\mathcal{G}_c\),
\[
|\mathcal{P}_n|\ge(2^c+1)2^n>2^{n+c},
\]
which is impossible. Thus \(\mathcal{G}_c\) is finite. Since \(c\) is arbitrary and each \(r(n)\) is a nonnegative integer, \(\liminf_{n\to\infty}r(n)=+\infty\).

It remains to prove the claim, by induction on \(k\). For \(k=1\) the claim holds with \(N_1=1\), because every piece is nonempty.

Assume the claim for a fixed \(k\), and suppose it fails for \(k+1\). Then there are arbitrarily large \(n\in\mathcal{G}_c\) and some word \(u\) of length \(n\) with \(|S_u|<k+1\). For \(n\ge N_k\) the inductive bound gives \(|S_u|\ge k\), hence \(|S_u|=k\).

Choose such an \(n\ge N_k\), and choose \(n'\in\mathcal{G}_c\) with \(n'>n\) and \(n'\ge N_k\). Write \(d=n'-n\ge 1\). The two recovery lengths are \(L(n)=n+c\) and \(L(n')=n'+c\), so the output length increases by exactly \(d\). The piece \(S_u\) splits into the \(2^d\) pieces \(S_{uw}\) indexed by words \(w\) of length \(d\). Each of those subpieces has size at least \(k\), by the inductive claim at level \(n'\). All of them consist of length-\(d\) extensions of prefixes in \(S_u\). Therefore the \(k\) prefixes in \(S_u\) have at least \(k\cdot 2^d\) descendants in \(\mathcal{P}_{n'}\).

A set of \(k\) binary prefixes has at most \(k\cdot 2^d\) descendants of extra length \(d\). Both bounds are equalities. Every binary extension of length \(d\) of every prefix in \(S_u\) is realized, and every subpiece has size exactly \(k\).

The index \(n'\) may be taken arbitrarily large, so \(d\) may be taken arbitrarily large. Every finite binary extension of every prefix \(v\in S_u\) is therefore a realized output prefix. The image \(K\) is dense in the cylinder \([v]\). Since \(K\) is closed, \([v]\subset K\). This contradicts empty interior.

The supposition is therefore false: only finitely many levels in \(\mathcal{G}_c\) can contain a piece of size less than \(k+1\). Enlarging \(N_k\) past those levels gives the claim for \(k+1\).

This completes the induction, the contradiction, and the proof that \(r(n)\to+\infty\).

### Consequences for deadlines

Let \(g:\mathbb{N}\to\mathbb{N}\) be any function satisfying \(L(n)\le n+g(n)\) for every \(n\), or even for every sufficiently large \(n\). Then \(g(n)\ge r(n)\) on that range, so \(g(n)\to+\infty\). The same holds if \(g\) is required to be nondecreasing. In particular no bounded deadline works, and no deadline with a bounded subsequence works.

The proof produces no rate. It shows that each fixed overhead \(c\) occurs for only finitely many \(n\), but the last such \(n\) depends on \(F\). No argument in this note forces \(r(n)\ge\log\log n\), an iterated logarithm, or a divergent series \(\sum 2^{-r(n)}=\infty\).

### Why the equal-length control is the case \(c=0\)

If \(r(n)=0\) for infinitely many \(n\), the pieces at those lengths are singletons and every output word of that length occurs. The image is then dense, hence equal to \(\mathcal{X}\) because it is closed, which already contradicts normality. The level-set argument recovers this and extends it to every fixed overhead.

## 3. Quantifier separation

### Uniform overhead on the whole space and on a cylinder

Theorem A is uniform in the source: \(L(n)\) is a worst-case deadline over all pairs of inputs. The same statement holds after restriction to an arbitrary cylinder \([u]\). The restricted domain is homeomorphic to \(\mathcal{X}\), the restricted map is continuous, and its image is a closed subset of \(\mathcal{N}\), hence has empty interior. Theorem B therefore gives \(r_{[u]}(n)\to+\infty\) for the overhead computed only from inputs in \([u]\).

Restriction can only decrease the deadline needed to separate inputs inside the cylinder, because fewer competitors are present. Thus the unrestricted individual quantity satisfies \(L_X(n)\ge L_X^{[u]}(n)\) for \(X\in[u]\). Large restricted overhead forces large unrestricted individual overhead for some sources in every cylinder.

### Individual overhead

The uniform overhead is the maximum of the individual overheads:
\[
r(n)=\max_{X\in\mathcal{X}}\bigl(L_X(n)-n\bigr)
\]
whenever \(L(n)<+\infty\). Consequently \(L_X(n)-n\) cannot remain bounded uniformly in \(X\).

The individual limsup diverges for topologically typical sources.

**Theorem C.** Under the hypotheses of Theorem A, the set of sources \(X\) for which \(\limsup_{n\to\infty}(L_X(n)-n)<+\infty\) is meager. Equivalently, \(\limsup_{n\to\infty}(L_X(n)-n)=+\infty\) for a comeager set of sources.

**Proof.** Fix integers \(C\ge 0\) and \(N\ge 1\), and let
\[
A_{C,N}=\{X:\forall n\ge N,\, L_X(n)\le n+C\}.
\]
The set \(A_{C,N}\) is closed. Indeed, the condition \(L_X(n)\le n+C\) says that every input whose output agrees with \(F(X)\) on \(n+C\) bits has the same first \(n\) bits as \(X\). If \(X^{(j)}\to X\) and each \(X^{(j)}\) satisfies the condition, then for large \(j\) the outputs of \(X^{(j)}\) and \(X\) agree on \(n+C\) bits and the inputs agree on \(n\) bits. A witness \(X'\) against \(X\) would then be a witness against \(X^{(j)}\).

The set \(A_{C,N}\) has empty interior. If it contained a cylinder \([u]\), then every source in \([u]\) would satisfy \(L_X(n)\le n+C\) for all \(n\ge N\). The restriction of \(F\) to \([u]\) is a continuous normal-valued encoder on a space homeomorphic to \(\mathcal{X}\). To recover \(n\) tail bits of a source in \([u]\), it is enough to recover the first \(|u|+n\) bits of that source, which costs at most \(|u|+n+C\) output bits once \(|u|+n\ge N\). The restricted uniform overhead would therefore be at most \(|u|+C\) for all large lengths, contradicting Theorem A on that cylinder.

A closed set with empty interior is nowhere dense. Therefore
\[
\bigcup_{C\ge 0}\bigcup_{N\ge 1}A_{C,N}
\]
is meager. Outside this set, \(\limsup_n(L_X(n)-n)=+\infty\).

Theorem C does not say that \(L_X(n)-n\to+\infty\) for comeager many \(X\). The limsup may diverge while the liminf stays finite. It also does not decide whether some source, or a dense set of sources, has bounded individual overhead. The set of sources with bounded limsup is meager, but a meager set may still be dense, and the argument above only shows that this set has empty interior.

For every source, continuity of the inverse on the image gives \(L_X(n)<+\infty\) whenever \(F\) is injective. Finiteness of each individual deadline is weaker than divergence of the individual overhead.

### Which hypotheses are used

| Hypothesis | Role in the divergence theorem |
| --- | --- |
| Continuity of \(F\) | Makes the image compact, hence closed, so density in a cylinder upgrades to containment of the cylinder |
| Closed image with empty interior | Supplies the contradiction once full branching fills a cylinder |
| Full binary normality | Implies empty interior, because every cylinder contains a non-normal sequence |
| Simple normality | Already implies empty interior, by the same eventually constant sequences |
| Mere empty interior, without closedness | Not enough for the written proof: density in a cylinder need not put a non-normal point in the image |
| Nowhere dense image | Follows from closed plus empty interior; not an additional input |
| Computability of \(F\) | Not used. The lower bound applies to computable and noncomputable continuous encoders alike |
| Injectivity | Equivalent to finiteness of every \(L(n)\). Without it, some \(L(n)=+\infty\) and the overhead diverges automatically |

A continuous injection whose image contains a cylinder can have bounded overhead. If \([v]\subset F(\mathcal{X})\) and the image is all of \(\mathcal{X}\), the identity has overhead zero. If the image is the single cylinder \([v]\), the map \(X\mapsto vX\) has overhead \(|v|\). Empty interior is therefore essential, and normality enters the coding problem by forcing empty interior.

### Sparse-edit Collatz encoders

A continuing Collatz parity encoder is one continuous map \(\mathcal{X}\to\mathcal{X}\). If every output stream is binary normal, Theorem A applies to it verbatim: its uniform recovery overhead tends to infinity. The equal-length control is the case of overhead zero, and it is already incompatible with normality of every output once equal-length recovery is demanded at every length.

The general argument uses no affine recurrence, no sparsity of edits, and no parity inversion. Those features can affect the achievable overhead, and they can affect individual deadlines, but they do not create an exception to \(r(n)\to+\infty\). No stronger lower bound special to sparse-edit Collatz encoders is proved here. In particular, the argument does not decide whether such an encoder must satisfy \(r(n)\ge\log n\) or any other explicit rate.

## 4. An encoder with overhead \(o(n)\)

The divergence theorem is compatible with sublinear overhead. The following construction is independent of any Collatz recurrence.

**Theorem D.** There exists a computable continuous injection \(F:\mathcal{X}\to\mathcal{X}\) such that \(F(X)\) is binary normal for every \(X\), and \(r(n)=O\bigl(n/(\log n)^2\bigr)\).

**Proof.** For \(j\ge 1\) set
\[
B(j)=\max\bigl(8,\lceil(\log_2(j+2))^2\rceil\bigr),\qquad
\ell(j)=\lfloor\log_2 B(j)\rfloor,\qquad
\varepsilon(j)=\frac1{\log_2\log_2(j+16)}.
\]
Call a word \(W\) of length \(B(j)\) \(j\)-good if, for every length \(\ell\le\ell(j)\) and every word \(w\) of length \(\ell\), the frequency of \(w\) among the windows of \(W\) differs from \(2^{-\ell}\) by at most \(\varepsilon(j)\).

For large \(j\), at least half of all words of length \(B(j)\) are \(j\)-good. To see this, draw \(W\) uniformly. For a fixed \(w\) of length \(\ell\), split the windows into \(\ell\) residue classes so that windows in one class are separated by \(\ell\) and therefore independent. Each class contains at least \(B(j)/(2\ell)\) windows once \(B(j)\) is large. Hoeffding's inequality bounds the probability that one class average deviates by more than \(\varepsilon(j)\). If the overall frequency deviates by more than \(\varepsilon(j)\), some class average does. The union bound over classes, word lengths \(\ell\le\ell(j)\), and words \(w\) tends to zero, because
\[
\varepsilon(j)^2 B(j)/\ell(j)\ge c\,(\log j)^2/(\log\log j)^2
\]
grows faster than \(\log B(j)\). Thus the bad probability is eventually less than \(1/2\), and at least \(2^{B(j)-1}\) words are \(j\)-good.

Fix \(j_0\) large enough for this count, and fix for each \(j\ge j_0\) an injection \(\iota_j\) from binary words of length \(B(j)-1\) into the \(j\)-good words. Lexicographic ranking of the good words gives a computable choice.

Split the input into successive blocks, the \(j\)-th input block having length \(B(j)\) for \(j<j_0\) and length \(B(j)-1\) for \(j\ge j_0\). For \(j<j_0\), emit the input block unchanged. For \(j\ge j_0\), emit \(\iota_j\) of the input block. The output block lengths are the fixed numbers \(B(j)\), so a decoder who knows the construction can find every boundary.

The encoder is continuous and computable: each output block depends on one finite input block. It is injective, because each block map is injective. A finite prefix does not affect normality, so the identity coding on the finitely many early blocks is harmless.

The infinite output is normal. Fix a word \(w\) of length \(\ell\) and a tolerance \(\varepsilon>0\). Choose \(J\ge j_0\) so that \(\ell(j)\ge\ell\) and \(\varepsilon(j)<\varepsilon/2\) for all \(j\ge J\). In a long output prefix, the contribution of blocks before \(J\) is bounded. Each later complete block has internal frequency within \(\varepsilon/2\) of \(2^{-\ell}\). There are \(O(N/(\log N)^2)\) blocks in an output prefix of length \(N\), so the windows that cross block boundaries contribute a fraction \(o(1)\). The final partial block has length \(O((\log N)^2)=o(N)\). For large \(N\), the frequency of \(w\) is therefore within \(\varepsilon\) of \(2^{-\ell}\).

It remains to bound the recovery length. To recover the first \(n\) input bits, it is enough to read through the end of the unique output block containing the \(n\)-th input bit. If that block has index \(j\), then \(n\) is at least a constant times \(j(\log j)^2\), so \(j=O\bigl(n/(\log n)^2\bigr)\) and \(B(j)=O((\log n)^2)\). The number of unpaid overhead bits from earlier blocks is \(O(j)\). Hence
\[
L(n)\le n+O\bigl(n/(\log n)^2\bigr)+O((\log n)^2),
\]
and \(r(n)=O\bigl(n/(\log n)^2\bigr)\). In particular \(r(n)=o(n)\) and \(r(n)\to+\infty\), in agreement with Theorem A.

The same estimates give a nondecreasing deadline \(g(n)=C n/(\log n)^2\) for large \(n\) and a suitable constant \(C\).

## 5. Counter-controls and stress tests

**Identity and cylinder embeddings.** The identity is continuous and injective, with \(r(n)=0\), but its image is not contained in \(\mathcal{N}\). The map \(X\mapsto vX\) has bounded overhead \(|v|\) and image with nonempty interior. Both are excluded by empty interior, and both show that the divergence theorem is false without that hypothesis.

**Discontinuous selectors.** The proof of Theorem B uses closedness of the image to pass from density in a cylinder to containment of the cylinder. A discontinuous injection need not have closed image. The written argument therefore does not apply unchanged to discontinuous selectors. Equal-length counting still obstructs \(L(n)=n\) for all \(n\) if the image lies in \(\mathcal{N}\): prefix bijections at every length would nest, and the inverse prefixes of \(0^\infty\) would produce a source mapped to a non-normal output. Positive overhead for discontinuous normal-valued injections is not classified here.

**Non-normal empty-interior ranges.** If the image is closed and has empty interior, Theorem B applies even when some outputs are not normal. Normality is one source of empty interior, not a separate ingredient of the counting. Conversely, a closed image of positive measure can consist entirely of normal sequences. One example is the set of sequences whose length-\(N\) window frequencies, for every \(N\ge N_0\) and every word of length at most \(\log\log N\), lie within \(1/\log N\) of the fair value. The defining inequalities are closed, the limiting frequencies are fair, and a standard concentration estimate makes the measure positive for large \(N_0\). Thus closedness, positive measure, and normality can coexist. The obstruction to bounded overhead is the nested recovery constraint, not a claim that every closed set of normal sequences has measure zero.

**Variable-delay prefix codes.** The quantities \(L(n)\) and \(L_X(n)\) already describe variable delay: the decoder may consume a number of output bits that depends on \(n\), and for individual delay also on the source. Theorem A says that no continuous normal-valued encoder keeps this delay within a bounded additive slack of \(n\). The block encoder of Theorem D is a variable-delay code with delay \(n+o(n)\).

**Non-monotone overhead.** The function \(r(n)\) need not be monotone. Since \(L(n)\) is nondecreasing, one has \(r(n)\ge r(n-1)-1\), so \(r\) can fall by at most one when \(n\) increases by one. A drop occurs when a single output length determines several successive input bits. The necessary condition \(r(n)\to+\infty\) permits such drops. The proof never assumes that \(r\) is nondecreasing.

**Eventually constrained images with bounded overhead fail.** The bit-doubling map \(X\mapsto X_0X_0X_1X_1\ldots\) is continuous and injective, and its image is closed and nowhere dense, but \(r(n)=n\). Prepending a fixed bit, or inserting a zero at positions \(2^k\), changes the overhead without changing the conclusion that a nowhere-dense closed image forces the overhead to diverge. These maps are controls on the empty-interior theorem; their outputs are not normal.

**What continuity contributes beyond counting.** Counting alone gives \(L(n)\ge n\). Counting plus normality gives the equal-length obstruction when every output word of length \(n\) appears. Continuity supplies the closed image used to forbid eventual full branching. Computability is stronger than continuity and does not appear in the lower bound.

## 6. Prior literature, used only as orientation

The normality side is classical. Borel's theorem gives normality of almost every sequence, Champernowne's construction gives a computable normal sequence, and the set of normal sequences is a dense \(G_\delta\) of measure one and empty interior. Those facts explain why a compact image can sit inside \(\mathcal{N}\) and why it cannot contain a cylinder. They do not by themselves give a recovery deadline.

The coding side is also classical. Enumerative coding and arithmetic coding send constrained sources to bit strings, and symbolic dynamics studies embeddings of finite-type systems. Bounded-delay and finite-state codes are the usual setting in which a decoder lag is kept constant. Theorem B says that constant lag is impossible when the encoder is continuous, defined on every binary source, and normal-valued. The block construction of Theorem D is an elementary enumerative code with growing blocks; it is included only as an upper bound on the minimal overhead.

Effective randomness points in a different direction. A computable sequence is not Martin-Löf random, while computable normal sequences exist. The present problem asks for normality of every output, not for randomness, and it asks for continuous recovery rather than for an effective almost-everywhere inverse. No theorem from that literature is used as a premise.

No priority claim is made for the divergence statement. The proof above is self-contained.

## 7. First unsupplied premise

The first unsupplied premise is a rate. Theorem A proves \(r(n)\to+\infty\), and Theorem D proves that overhead \(O\bigl(n/(\log n)^2\bigr)\) is achievable. Nothing in this note decides whether every admissible encoder satisfies \(r(n)\ge\log\log n\), or any other explicit unbounded lower bound, and nothing decides whether every prescribed function \(\omega(n)\to+\infty\) is an upper bound for some admissible encoder.

Two secondary gaps remain. The individual overhead satisfies \(\limsup_n(L_X(n)-n)=+\infty\) on a comeager set, but the note does not prove \(L_X(n)-n\to+\infty\) for comeager \(X\), nor for every \(X\). The sparse-edit Collatz structure is likewise not shown to force any lower bound stronger than the general divergence \(r(n)\to+\infty\).

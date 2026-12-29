# What the Berkeley papers would change here

**D1 · External input examined for context. Zero direct theorem dependencies found.**
At revision f07865481ee57b478703106376ea917c17ee66b2, searches of tracked sources for the three filenames, the group, Goldberg, Taranovsky, Woodin, extendible cardinals and HOD terminology found the assignment and integration record, with no supporting citation in the standing proofs, registry or Lean sources. The [prefix theorem](README.md) uses digit cylinders, large deviations and a second moment. Its game comparison uses ordinary Borel determinacy. None requires a Berkeley claim. This bounded audit checks statements and applications here. It does not independently verify the inner model constructions.

## Versions checked on 29 December 2026

The supplied copies matched fresh reads of all three public targets by length and SHA-256. The first date is printed in the document. The second is HTTP Last-Modified.

| Document and byline | Printed | Last-Modified | Bytes |
|---|---|---|---:|
| [A canonical model of set theory](https://math.berkeley.edu/~goldberg/Papers/CanonicalModel.pdf), Berkeley Inner Model Theory Group | 28 Dec 2026 | Tue, 29 Dec 2026 03:10:09 GMT | 380331 |
| [Determinacy beyond the continuum](https://math.berkeley.edu/~goldberg/Papers/DetCon.pdf), same group | 26 Dec 2026 | Sun, 27 Dec 2026 02:28:16 GMT | 263842 |
| [Statement on AI](https://math.berkeley.edu/~goldberg/Papers/AI_statement.pdf), Gabriel Goldberg | 27 Dec 2026 | Sun, 27 Dec 2026 20:52:08 GMT | 96910 |

SHA-256 in table order

~~~text
17fd4321ed9e91a99fad8a692cd6fb0c8f9fd7fa44a46cde23b69def5b3a2a57
0145efa885d49fa7929600f94114c816322bccab3fa6098cbf39ccd52a58ab81
4bc4a54abc4bb5bff18f317357d4eee171c8b9d1c7b3993ea1a5818e3b74d18e
~~~

[Goldberg's page](https://math.berkeley.edu/~goldberg/) lists the manuscripts under *Papers and Preprints*. Both credit Goldberg with the current writing and leave authorship open. Treat both as unrefereed preprints. The first calls itself a group publication, but neither entry supplies journal acceptance or evidence of peer review. No separate erratum or revision history for these items was identified there or in these snapshots. Modification times alone establish no specific correction. Recheck changed bytes before reusing theorem numbers. The [linking post](https://x.com/captain_sude/status/2136985791993934132) serves only as a pointer to the homepage. No theorem is attributed to its author.

The third item is a personal statement. It describes collaboration with GPT 6.3 Astra and credits earlier human work. Compare the first paper's AI statement on p. 19 (definition and tower constructions) and the second's on p. 10 (proof discovery, direction and writing). These are provenance disclosures. Cross-model review is not independent human peer review.

## The HOD distinction

HOD consists of the hereditarily ordinal-definable sets. The **HOD hypothesis** says there are arbitrarily large regular cardinals which are not $\omega$-strongly measurable in HOD. Here $\omega$-strong measurability for regular uncountable $\theta$ means that for some $\kappa<\theta$ with $(2^\kappa)^{\rm HOD}<\theta$ there is no partition in HOD of the ordinals below $\theta$ of cofinality $\omega$ into $\kappa$ stationary pieces (stationarity in the ambient universe). See [Goldberg on the dichotomy](https://math.berkeley.edu/~goldberg/Papers/StronglyCompactCardinalsAndOrdinalDefinability.pdf), introduction. The **HOD conjecture** targeted in §3.2 is the proposed derivability of the hypothesis from ZFC with an extendible cardinal. A countermodel need not decide the hypothesis in the universe constructing it.

* **Ambient assumptions and inner model.** The standing background on p. 2 of *A canonical model* is ZFC with a proper class of supercompact cardinals. Definitions 2.1–2.2 form $\mathcal N$ from canonical sets of ordinals and the club-filter predicate on countable subsets of its sets. Theorem 2.5 asserts invariance of its theory under set forcing. Corollaries 2.9 and 2.11 place supercompactness of $\omega_1$ and determinacy for games on reals ($\mathrm{AD}_{\mathbb R}$, hence AD) **inside** $\mathcal N$. Choice is lost there. Theorem 3.7 assumes an extendible $\delta$ for the weak extender model and cover/approximation claims. Theorem 3.9 specifies downward transfer of extendibility above an inaccessible with those properties. The authors explicitly leave the scope of the broader Theorem 3.10 informal.
* **Theorem 3.11, §3.2, p. 18.** The additional hypothesis is a **proper class of extendible cardinals**. The paper claims a refutation of the conjecture under this assumption. It transfers a proper class of extendibles to $\mathcal N$ and invokes Woodin's class iteration of collapses over it to obtain $W$ satisfying ZFC with a proper class of extendibles. Weak homogeneity gives $\mathrm{HOD}^W\subseteq\mathcal N$. Proposition 3.12 concerns measurability in $\mathcal N$ of ambient uncountable regulars via the $\omega$-club filter. Proposition 3.13 gives singularity and correct successor in $\mathcal N$ at singular limits of extendibles. The proof uses measurable successors there for a proper class of singular $\lambda$, the resulting absence in $\mathcal N$ of injections of $\lambda^+$ into its power set of $\lambda$, and hence $(\lambda^+)^{\mathrm{HOD}^W}<(\lambda^+)^{\mathcal N}$. It invokes the HOD dichotomy to infer failure of the hypothesis **in $W$**, then cuts $W$ at a supercompact above its first extendible to obtain a **set model** of ZFC with an extendible and failure of the hypothesis. These are the manuscript's steps, including external forcing and dichotomy inputs. No unconditional ZFC refutation of the hypothesis in the ambient universe follows from this reading.

## Which strategies are at issue?

*Determinacy beyond the continuum* starts in **ZF + DC**. In §§1–2 a nondeterministic strategy has internal states and nonempty sets of allowed move and state transitions. Every play following it must win, including every permitted resolution of its choices. TA asserts such determinacy for arbitrary set alphabets. It implies AD and conflicts with full choice. This differs both from finding one successful branch and from a randomized algorithm with high success probability.

Theorem 3.2 (p. 4) assumes AD, that the quasi-club filter on countable subsets of $X$ is an ultrafilter, **and** full elementarity of its associated generic ultrapower. Its conclusion is Taranovsky determinacy for games on $X$. In §4 the two-alphabet version bounds each player's states by the opponent's move set. TA$^+$ demands this for all pairs of infinite rank levels. Lemma 4.4 needs collection and finite-sequence size hypotheses for the conversion. Theorem 4.6 assumes TA, $|X^{<\omega}|\le^*|X|$ and $X$-collection for its fine normal measure closed under $X$-indexed intersections. Here $\le^*$ denotes comparison by partial surjection from the right. Theorems 4.9–4.10 use $\mathrm{cf}(\lambda)=\omega$ and $\mathrm{TA}(V_\lambda)$ for the prewellordering by $\Delta_1$ definability with parameters over $(V_{\lambda+1},B)$ and the coding lemma for a fixed well-founded relation on $V_{\lambda+1}$. The promised further implication on p. 6 is prospective. No runtime, effective strategy extraction or numerical discrepancy estimate is supplied.

## Why the arithmetic questions stay put

Two suitable transitive models with the same standard natural numbers and defining data agree on arithmetic formulas. Finite computations have the same codes and step relation, and induction on formulas preserves truth through quantifiers over the same integers. For a fixed computable digit sequence, word counts and their rational comparisons are arithmetic, as are the nested integer quantifiers expressing convergence of each frequency. Fix the expansion convention and the same digit algorithm or defining predicates in both models. Similarly, a program-length bound for an ordinary machine can quantify over program codes and finite halting histories. Even the negation of such an existence claim is absolute. No uniform solution to a real-name equality test is assumed.

[Shoenfield absoluteness](https://sites.math.rutgers.edu/~jch258/assets/Set%20Theory%20Set%20Up.pdf#page=254) is stronger, for example for $\Sigma^1_2$ and $\Pi^1_2$ statements with shared real parameters between the universe and an inner model of ZFC containing all ordinals. The arithmetic argument needs only the elementary agreement above. It gives no blanket transfer for arbitrary quantification over strategies or sets of reals, and implies neither provability, independence nor decidability.

Finally, category and probability differ even on binary sequences. For each lower length bound the union of cylinders having some longer prefix with over three quarters zeros is open dense, by appending zeros. Their intersection is comeager and fair-coin null by binomial tails. No category argument or qualitative determinacy assertion substitutes for the Lebesgue estimates here.

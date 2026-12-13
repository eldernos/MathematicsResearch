# Specialist reviewer inquiry templates (drafts only — do not send without owner approval)

These are generic templates for the repository owner. Replace `[Name]` and `[link]` before any use. Do not add email addresses to this file.

---

## Inquiry 1: Normal numbers, word coverage, and digit expansions (Theorem A, Corollary B)

Dear [Name],

In connection with your work on digit expansions, factor complexity, and disjunctive numbers (for example [Title/Citation]), I am writing to ask whether you might look over a short unreleased manuscript draft (18 pages, with a concise reviewer packet) on the binary expansion of the cube of Euler's product, $X = (\prod_{n \ge 1}(1 - 2^{-n}))^3$.

Using Jacobi's identity $(\prod(1-q^n))^3 = \sum_{m \ge 0}(-1)^m(2m+1)q^{m(m+1)/2}$, the binary expansion of $X$ after digit $1$ is the concatenation of $n$-bit two's-complement blocks of $2n$ (even $n$) and $-(2n+1)$ (odd $n$). Theorem A determines, for every $L \ge 5$, the exact least prefix length $N_{\min}(L)$ containing all $2^L$ binary words of length $L$: $N_{\min}(L) = T_{2^L - 10} - 2$ except on an explicit set of lengths $L = 8, 15, 17, 30, 32, 34, 36, \dots$ (lower density $1/8$, upper density $1/5$) where an early block-boundary hit drops the threshold to $T_{2^L - 18} - 2$. At every $L \ge 5$ a unique word completes last. The exact coverage equivalence for the actual infinite product is kernel-verified in Lean 4 (standard axioms only), while the written exposition gives an independent hand proof together with the uniqueness, oscillation ($\pm\frac{1}{2}$), and exceptional-length parametrization deductions.

My specific questions are: (1) whether you are aware of any prior published determination of exact word-coverage prefixes or block-seam classifications for $X = E_2^3$ (we have not yet completed a MathSciNet/zbMATH search), and (2) whether the hand proof of the hit table (Proposition 5.1) and the multi-boundary seam classification (Proposition 6.1) looks clean and gap-free to you.

The manuscript, reviewer packet, verification map, and zero-float exact Python checker are at [link]. The draft was produced in an AI-assisted research project (fully disclosed in the manuscript) and has had cross-provider AI review only, not independent human peer review.

With thanks,
Christopher Anderson

---

## Inquiry 2: $q$-series, Jacobi's cube identity, and bibliography check (Sections 2 and 8)

Dear [Name],

Given your expertise in $q$-series and partition identities (including [Title/Citation]), I would be grateful for brief feedback on an unreleased manuscript draft on the binary expansion of $X = (\prod_{n \ge 1}(1 - 2^{-n}))^3$.

The manuscript uses Jacobi's cube identity $\bigl(\prod_{n \ge 1}(1 - q^n)\bigr)^3 = \sum_{m \ge 0}(-1)^m(2m+1)q^{m(m+1)/2}$ at $q = 1/2$ to determine the exact least prefix length $N_{\min}(L)$ covering all binary words of length $L$ for every $L \ge 5$ (Theorem A). Both Jacobi's triple product and cube identities and the exact coverage equivalence for $X$ are kernel-verified in Lean 4 (adapting Chapters 2–4 of Xiang Huang's `invitation-to-qseries-lean` after Chan's *An Invitation to $q$-Series*).

My specific question is whether the binary-digit block structure or word-coverage behaviour of $(\prod(1 - 2^{-n}))^3$ (or related modular/theta products at rational nomes) has been studied previously in the $q$-series literature, and whether our historical attribution to Jacobi's *Fundamenta nova* (1829) and Andrews's expositions (1965, 1976) is accurate.

The draft and a concise reviewer packet are at [link]. Substantial AI assistance was used in drafting and formalization (disclosed in full in the paper), and no human specialist has reviewed the manuscript yet.

With thanks,
Christopher Anderson

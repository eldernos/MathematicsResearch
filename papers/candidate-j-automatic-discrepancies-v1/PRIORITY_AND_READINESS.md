# Historical priority, plain summary and release readiness — Candidate J

[Manuscript](paper.tex) · [Claim ledger](LEDGER.md) · [Verification receipt](VERIFICATION.md)

**Cross-provider AI review is not independent human peer review.** No human has assessed priority. The literature picture below comes from the Phase 42 research note and its cross-provider audit (R6), plus the bibliographic checks recorded in the ledger. **No systematic literature search was performed.** Every "new" below means "not found in the sources the agents could consult", never "known to be new".

## 1. Historical-priority assessment

### Classical inputs (used, not claimed)

| Input | Role | Source and status |
|---|---|---|
| Transcendence of the Thue–Morse number and of Mahler's `Y_b` | Transcendence of every closed form | Mahler 1929; Dekking 1977 (bibliographic details recalled, not rechecked) |
| Transcendence of irrational automatic numbers; of Sturmian numbers | Closed forms for `rho_b`, `P_b`; Sturmian remarks | Adamczewski–Bugeaud, Ann. of Math. 165 (2007) (located); Ferenczi–Mauduit 1997 (recalled) |
| Exact cylinder frequencies of Thue–Morse and Fibonacci measures; paperfolding factor counts; three-distance frequencies | The floors and masses | Dekking 1992; Allouche 1992; Alessandri–Berthé 1998 |
| Lexicographic and kneading-order extremality of the Thue–Morse word | Context for Lemma 3.2 only | Berstel 1994; Allouche–Currie–Shallit 1998; Allouche–Cosnard 1983 |
| Finite-state dimension and its block-entropy characterisation | `Dim_FS = 0` | No external input: direct block bet in the manuscript; Bourke–Hitchcock–Vinodchandran 2005, Thms 5.9–5.10 (binary) cited for comparison only |
| Büchi–Bruyère characterisation of automatic sets | Transcendence for paperfolding | Bruyère–Hansel–Michaux–Villemaire 1994 |

### Prior art inside the project (not external publications)

`GF-32` and `EA-25` (Mahler's reciprocal `Y_b = 1/X_b`; simple normality of `Y_2`, `Y_3`), the Phase 40–42 automatic-constant material, and the `BA-135` barrier. Candidate J's new content relative to these is the discrepancy itself: an exact computation of `D_inf` and its arithmetic dichotomy.

### Results claimed as new in this manuscript (subject to a human priority search)

1. The finite-depth extremal-endpoint principle for `D_inf` (Theorem A).
2. The exact values `D_inf(tau_b; b) = Y_b` for every `b ≥ 2` and the three-regime formula for Mahler's reciprocal, including the exact fixed point `D_inf(Y_2; 2) = Y_2` (Theorem B).
3. The closed forms for the Rudin–Shapiro and regular paperfolding constants, including the `2`-adic constant `P_2^(-1/3)` and the quartic Mahler equation, and the binary simple normality of `P_2/3` (Theorems C, D).
4. The universal Sturmian lower bound `1 - 1/b`, sharp at the Fibonacci word, and the Christoffel spikes above `1/2` (Theorem E).
5. The Fermat-order dichotomy for `Y_b/d` and the eight explicit denominators at which `tau_2/d` is not simply normal (Theorem F).

### Uncertain priority — assessed as the most likely to overlap with existing work

* **Cylinder frequencies and the extremal words** of the Thue–Morse system are classical (Dekking; Berstel). A reader may regard the extremality statement as a known fact; the new content is its use to give the exact discrepancy, and the general principle behind it.
* **The 1/2 plateau of Sturmian discrepancy** is a claim of the source note that R6 falsified; the paper says so (Open item 1). Whether others have studied discrepancy along orbits {`b^n x`} for Sturmian `x` was **not** searched.
* **Discrepancy of `{b^n x}` for explicit automatic `x`.** The literature on distribution modulo one of automatic and Mahler-type numbers (Bugeaud's monograph and the work of Adamczewski, Bugeaud, Becher and others) was **not** searched in detail. A statement of the form "`D_inf(tau_2; 2) = Y_2`" may be known in other terms, for example via the measure of maximal spectral type of the Thue–Morse system.
* **Coons (2020).** Cited as background on degree-one Mahler functions. The project note dated it 2013; the Phase 43 record found is 2020 (ledger). The agent did not read the paper.

## 2. One-page plain summary (for a mathematician outside the area)

Write a real number in base `b`. Multiplying by `b` and discarding the integer part shifts the digits to the left. For a typical number the shifted points `{b^n x}` fill the unit interval evenly, and the *extreme discrepancy* measures the worst failure of that evenness, over all intervals, in the long run. It is `0` for Lebesgue-typical `x` and at most `1` always.

For a number whose digits are given by a very regular rule, such as the Thue–Morse constant (the digits are the parity of the number of binary ones in `n`), the long-run distribution of the shifted points is a specific probability measure on `[0, 1]` that has no atoms but is very far from Lebesgue measure. The discrepancy is the largest vertical oscillation of its cumulative distribution function around the diagonal. The paper's main tool says: for such measures that come from a uniquely ergodic digit system, with cylinder masses decaying no faster than `b^-(L-1)` beyond a fixed depth, the largest oscillation is attained at the *endpoints of finitely many cylinders* of bounded length. So the discrepancy is a finite optimisation over exact cylinder masses, which are known for the classical sequences.

*What the theory gives.* For the Thue–Morse constant `tau_b` the answer is `D_inf = Y_b = (1 - 1/b)(1 - 1/b^2)(1 - 1/b^4)(1 - 1/b^8)...` in every base `b`. For Mahler's reciprocal `Y_b` itself the answer has three regimes in the base, with `D_inf(Y_2; 2) = Y_2`: in base two the number is a fixed point of its own discrepancy. The Rudin–Shapiro and paperfolding sequences are normal of orders three and two, so every shorter block is perfectly equidistributed, but their discrepancy is far from `0` (about `0.0973` and `0.1848`). For a Sturmian sequence with irrational slope the discrepancy is at least `1 - 1/b`, with equality for the Fibonacci word.

*Arithmetic of rational multiples.* Dividing the Thue–Morse constant by an integer `d` coprime to `b` rescales the discrepancy by exactly `1/d` as long as no prime factor of `d` has order of `b` a power of two. If `d` is a product of Fermat-type primes the behaviour is completely different: along `d = (b-1)(b^2-1)(b^4-1)...` the discrepancy tends to `1`, and for eight explicit denominators `3, 5, 15, 17, 51, 85, 255, 257` the number `tau_2/d` is not even simply normal. Because every constant here has finite-state dimension `0`, dimension alone cannot bound the discrepancy of rational multiples.

*Honest scope.* No statement is Lean-verified. The closed forms are written proofs; finite parts are exact rational certificates replayed by an independent script; transcendence and finite-state dimension are cited external theorems. The paper does not decide normality of any constant.

## 3. Suggested specialist readership

Based on the kinds of published work the project's audits and the agent know; **the agent did not check any person's current activity, availability or interest, and no one has been contacted.**

* **Automatic and morphic sequences** (Thue–Morse, Rudin–Shapiro, paperfolding: cylinder frequencies, spectral measures, Mahler functions).
* **Discrepancy and distribution modulo one** (the extreme discrepancy of `{b^n x}`; work in the tradition of Bugeaud's monograph).
* **Combinatorics on words** (Sturmian words, Christoffel words, three-distance structure).
* **Finite-state dimension and automatic randomness** (the zero-dimension barrier `BA-135`).

## 4. Optional outreach draft (NOT sent)

The standalone drafts (abstract, summary, announcement, alphaXiv setup, reviewer inquiry templates and reviewer packet) are in [`submission/`](submission/) and are indexed by the package [README](README.md). All are marked not submitted / not sent / not posted.

> **Subject:** Exact limiting discrepancy of the Thue–Morse constant — request for a critical read
>
> Dear [Name],
>
> I am an independent researcher. I have a short manuscript (19 pages) computing the limiting extreme discrepancy of the orbit {b^n x} for Thue–Morse, Rudin–Shapiro, paperfolding and Sturmian constants: for the Thue–Morse constant it equals the Mahler product Y_b in every base, and for Mahler's reciprocal Y_b it has three regimes, with an exact fixed point at b = 2. A finite-depth endpoint principle reduces the computation to cylinder masses. I would be grateful for a critical look at the principle (Theorem A) and for pointers to any earlier statement of these values. The manuscript was developed with extensive AI assistance and has only had AI review; no statement is verified in Lean. The paper and a reproducible verification package are at [link].
>
> Thank you for your time. — Christopher Anderson

*Owner decision required: whether, when and to whom to send. Nothing was sent or posted.*

## 5. Scope decision: the rational-scaling dichotomy and a possible sequel

**Decision: keep the Fermat-order dichotomy in this paper (Theorem F), and treat the universal existence of the limit for `tau_b/d` only as a remark.** A companion sequel on rational scaling is possible but not recommended now.

* **Same machinery.** Theorem F uses the endpoint principle and the exact values of `Y_b`, so a separate paper would restate Theorems A and B as background.
* **Length.** The paper is 19 pages. The state-space argument for non-dyadic-order `d`, the cancellation identity, the half-limit proposition and the mixed-denominator factorisation fit in one section (§6). The universal existence argument for `tau_b/d` via the modulus `E = 2(b-1)d` is not reproduced in full, which is recorded as ledger U6.
* **If a sequel is wanted.** A paper devoted to `Y_b/d`, `rho_b/d`, `P_b/d` and the supremum question (Open items 2 and 3) is the natural home, once the open problems have partial answers. It would need the complete existence argument.

## 6. §P6 release-readiness classification

Vocabulary of `papers/CANDIDATES.md`: Category 2 targeted specialist review, Category 3 strong candidate for a future public preprint, Category 4 merits immediate release consideration.

**Classification: Category 2 now (targeted specialist review); gated Category 3 (strong candidate for a future public preprint after the gates below). Not Category 4.**

Strengths: exact closed forms with a short, checkable core (a finite optimisation); every finite quantity independently recomputed with exact integer arithmetic (160,360 assertions, run on Hail and on the Windows host); the main theorem is accessible without reading prior phase notes; the audit R6 repaired the weak points, and the repairs are visible in the ledger.

Weaknesses and gates before any public preprint:

* **G1.** A human reading of Theorem A and the non-dyadic-order theorem (§6), whose proof has had AI review only.
* **G2.** Check the bibliographic details of the entries marked *not checked* in the ledger, the Coons year and volume, (the finite-alphabet normalisation of the Bourke–Hitchcock–Vinodchandran theorem is no longer needed: the manuscript proves finite-state dimension 0 directly).
* **G3.** A human priority search in the literature on distribution modulo one of automatic numbers, extremal orbit discrepancy, Sturmian discrepancy and Mahler-type numbers (section 1 above), after which the "new" claims may need to be reworded.
* **G4.** Owner decisions: manuscript numbering, release label, byline, the alphaXiv AI Track setup (see `submission/ALPHAXIV_SETUP.md`), whether to split the rational-scaling section into a sequel.

The Phase 42 audit R6 judged the source results sound with repairs; that is cross-provider AI review and does not lower gates G1–G4.

Not a gate but a caveat: no result here decides normality of any constant; the paper quantifies how far from uniform some automatic constants are, and shows a barrier (`BA-135`) at the same time.

## 7. §P5 package index

The alphaXiv AI Track setup sheet [`submission/ALPHAXIV_SETUP.md`](submission/ALPHAXIV_SETUP.md) lists 17 items, each a decision or field for the owner; every item is marked not submitted. The 15-row §P5 package table of Candidate A v1 is a different list and is not reproduced here; the 17 items in the setup sheet extend its categories (track, title, byline, abstract, PDF, categories, licence, disclosure, version, policy confirmations, evidence links, scope, status) with a duplicate check, slug and co-author consent.

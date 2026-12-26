# Phase 91 B1 adversarial review

**REVISE** · 0 Blocker, 5 Major, 6 Minor · 26 December 2026

I reviewed commit `9174ad639adc2e8fcb2954cca6f27708f7297ce6` (tree `b236ed26caf36d603939ca847e3af2eb0760d1f0`), including the B2 interface present in that tree. I checked the main arguments and ran the finite tests before consulting the earlier verdict. This is an independent automated review. Cross-model review is not independent human peer review.

For either sampled row, conditioning **each bit on the state and every other sampled bit** and bounding both probabilities below by a fixed positive constant gives the claimed state-uniform exponential estimate for each fixed width and tolerance. The proof survives. The requested revisions concern auxiliary arguments, reported examples and attribution. None requires changing the affine bijection or B2's probability premise.

| Sub-claim | Verdict | Decisive evidence |
|---|---|---|
| Probability Lemma | ACCEPT | [Core §2](../../notes/phase91/Collatz/Core/README.md) works for both directions, including correlated laws. Paper proof. |
| Provenance & Attribution | REVISE | Correct pins and bounded-gap credit. Four broken source paths and several incorrect theorem descriptions. |
| Primes & Continuing + GF-622 | REVISE | Reset and sublinear transfers survive. Correct the finite example and the bridge. The stronger paired bound stays Conditional. |
| B1 ↔ B2 Interface Compatibility | ACCEPT | Identical single-state decisions on valid complete blocks, including reverse mode. Different finite-input conventions are described below. |
| Lean 4 Hail Verification | ACCEPT | Kernel-verified finite core. All 26 statements checked and replayed. |
| Python Replay & Controls | ACCEPT | Finite certificate reproduced in both modes. The transcript's Check 2 uses printed digits. |
| Earlier-Review Reconciliation | REVISE | M2 remains open as stated. The available list ends at Minor 12. |

## Findings

### Major 1 · The multi-affine time bound omits generation and admission costs

[Core §3.3, lines 327–329](../../notes/phase91/Collatz/Core/README.md#L327-L329) admits pair *q* around site *s* ≍ 2^q. A generator taking 2^(3q) steps before returning even a small pair meets the stated polynomial hypothesis. Its cost alone at admission can be Θ(s³), exceeding either claimed near-quadratic bound. The size bound controls replay, not generation. Charge the actual sum of generation times or impose a matching cumulative time bound.

The arbitrary computable case needs a precise schedule. A budget for generating pairs and a size test alone do not limit the number of replays or simultaneously maintained states. One sufficient rule generates in order on a persistent budget, initializes only the first min(completed eligible prefix, block length) pairs, and replays each newly needed state once. This caps admissions through *N* at O(log N), each costing O(N²), with at most O(log N) states per trial. Each fixed index eventually enters. The reference routine takes a finite list and updates **every** supplied state. It does not implement the background schedule. The fixed-level union bound remains sound.

### Major 2 · The reverse entropy inequality counts nonexistent starts

[Primes §7.3, Step 3](../../notes/phase91/Collatz/Primes/README.md#L225) misses the M−1 starts crossing **each** internal L-block seam. For M = 2, L = 3, N = 30, the nine starts 2, 5, …, 26 are absent, already exceeding 2M + L = 7. For fixed L this loss does not vanish with N.

The displayed inequality can be retained with a different justification. Write m = ⌊N/L⌋, and let pᵢ be the empirical law at offset i across the m aligned blocks, 0 ≤ i ≤ L−M. The phase sum after subadditivity contributes Σᵢ H_q(pᵢ)/(ML). Each pᵢ has weight m/(N−M+1) in the sliding law. Include the omitted windows as another component. Concavity and nonnegativity bound the contribution by (N−M+1) H_q(slide)/(mML). The prefactor tends to 1/M. The head and tail still cost at most 2M/L. Explicitly choose subsequences realizing the liminf in both directions. Steps 1–2 already give the direction used in §7.4.

### Major 3 · The continuing prime example mixes two orientations

[Primes §4](../../notes/phase91/Collatz/Primes/README.md#L104) attributes the 49-bit result to reversed primes with carry (2,3). [Check 2](../../notes/phase91/Collatz/Core/check.py#L358-L359) feeds high-first printed words to the continuing map and compares against reversed reset parities. I reran both conventions on the first twelve primes, with zero-based indices.

| Input to continuing map | Reset comparator | Cut after 2 | First difference | Differences |
|---|---|---|---:|---:|
| Printed words, starting 10 | Reversed parities | (1,3) | 2 | 25/49 |
| Low-first words, starting 01 | Chronological parities | (2,3) | 6 | 21/49 |

For the second row the concatenated integer uses shifts S_{j−1}, since S_j includes the current prime. For the first row reverse each padded integer before shifting. A one-row reversal invalidates the simultaneous-count identity. It does not disprove Theorem 2.2.

### Major 4 · External theorem statements are misidentified

[Provenance §§2.2–3.3](../../notes/phase91/Collatz/Core/Provenance.md#L31-L64) needs the following corrections.

- [rStation 393 v1](https://rstation.ai/problems/collatz/papers/393/v1), §1 (1)–(4), Theorems 1 and 3 use the address Σᵢ w(bᵢ) qⁱ/pⁱ⁺¹, for coprime p,q > 1 and weights distinct modulo q. This is not ordinary multiplication of a positional expansion by m. Already at m = 1 the supposed product would duplicate its input. Theorem 3 uses binary input, a specified omitted digit and sufficiently spaced positions satisfying (4). Theorem 2 correctly concerns prescribed stationary ergodic positive-entropy parities and the empirical product law with ordinary digits. Its variable slope lies outside Theorem 3.
- [Plasma, first pin](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p03_long_parity_words/joint_digits.tex#L52-L61) gives the sampled law times fair bits in `entropy_affine`, with a predetermined sequence of coefficients. A biased Bernoulli sampled row precludes uniform base-4 joint normality. [Lines 843–856](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p03_long_parity_words/joint_digits.tex#L843-L856) concern a fixed Hamming weight. The fair counting used here follows from `entropy_tests` directly.
- For [Primes §7.1](../../notes/phase91/Collatz/Primes/README.md#L174), distinguish [Bourke, Hitchcock and Vinodchandran §5](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf) on aligned entropy from the sliding result. [Case and Lutz, Finite-State Mutual Dimension, Theorem 4.9 and Corollary 4.10](https://arxiv.org/pdf/2109.14574#page=27) restate the aligned characterization for finite alphabets and pairs. Their §4 credits Kozachinskiy and Shen for nonaligned frequencies. The cited 2015 *Mutual Dimension* is a different work. Alternatively use the repaired §7.3 for sliding equality.

### Major 5 · Correct digests point to wrong Plasma paths

[Provenance §2.1](../../notes/phase91/Collatz/Core/Provenance.md#L18-L25) gives four file paths returning 404 at the indicated pins. I located the following files and reproduced all nine tabulated Plasma SHA-256 values from the public sources. The introduction path applies at both pins. Links below use the second pin.

- [Introduction](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/paper/parts/front_matter/introduction.tex) lives under `parts/front_matter`.
- [Formal inventory](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/paper/parts/appendices/formal_statements.tex#L187-L190) lives under `parts/appendices`. Lines 187–190 and 274 support the disclaimer and mapping.
- [Probability and analysis](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/paper/parts/p07_machinery/probability_and_analysis.tex) lives under `parts/p07_machinery`.
- [L14162](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_index.md) is a wiki entry. Its tier concerns the listed claim. Avoid transferring the tier to `entropy_rows` without a separate record.

### Minor 1 · Qualify the tail example and edge probabilities

[Core §3.1(3)](../../notes/phase91/Collatz/Core/README.md#L315) correctly computes 3 → 5 → 8 → 4 → 2 → 1 → 2 and hence 11000(10)∞, with exactly one 11. The positive limsup test together with limiting one-frequency 1/2 suffices to exclude eventually zero input. Exact half-frequency on the alternating tail requires an even-length subblock. For odd length d the absolute error is 1/(2d). In [§2.5](../../notes/phase91/Collatz/Core/README.md#L286-L291) the half-atom, half-fair mixture assigns 0^N probability 1/2 + 2^(−N−1). The renewal estimate of order 1/N requires a stationary residual run, whereas a fresh run has tail of order 1/N². For slope 2, O(1/N) describes the marginal effect of the shift at fixed width, not the random frequency error itself.

### Minor 2 · Complete the optimized test and qualify its cost

[Core §3.2](../../notes/phase91/Collatz/Core/README.md#L321) divides by Gℓ, which can vanish. At (c,m) = (2,1), B = 00 gives E = 01 and G₁ = 0. Assign no restriction in this case. Also intersect with the Hamming cap, unrestricted at distance zero. Balanced sorting of O(M) keys of O(M) bits per width supports O(M³ log M) bit work per candidate. Python dictionaries alone do not certify a worst-case lookup bound of this strength. State the hash assumption or give a conservative bound as B2 does. The extra outer level loop costs up to another M, and enumerating candidates costs up to 2^M per block. Provenance §5(5) mislabels a per-candidate cost as per-block.

### Minor 3 · Specify the certified modulus

[Core §3.2](../../notes/phase91/Collatz/Core/README.md#L322-L323) uses a causal trigger. It checks completion before reading the next length and repeats only exact certified lengths. Align the budget in Provenance §5(5) with c₀s. State which errors the displayed modulus controls. For j = max(ℓ,⌈8/ε⌉), N ≥ S_{j+1} and 0 < ε ≤ 1, old sites cost at most N/(j+1), internal sums at most N/j, seams at most (ℓ−1)N/j² and the unfinished tile at most N/j². The denominator is at least N/2. This covers edits and the emitted pair. For the original source allow an extra ℓ starts per edit, for example by running the bound at ε/(1+ℓ). The code checks individual certificates. The online schedule is a paper algorithm.

### Minor 4 · Make the probability and prefix bookkeeping explicit

[Primes §§2, 6](../../notes/phase91/Collatz/Primes/README.md#L64-L70) should split overlapping fair windows into ℓ independent-within-class residue classes before applying Hoeffding. At a cut in shell K use N ≫ 2^K instead of the literal 2^K ≤ N. Even if all bad primes come first, their K-bit cost is O(K·2^K exp(−bK)) = o(N). Earlier shells have vanishing weighted bad fraction. In §5.1 allow M = 0 with δ₀ = 1 and restrict 0 ≤ δ_M ≤ 1 for the second inequality. In §8 the Dirac case satisfies Theorem 7.1 at θ = 1 with trivial lower bound zero.

### Minor 5 · Make the conditional almost-sure step countable

[Primes §7.4](../../notes/phase91/Collatz/Primes/README.md#L233-L248) needs the subsequential form of `entropy_rows`. For any competing limit use shrinking convex cylinder neighborhoods and the uniform law on violating prefix lists along an increasing subsequence. The componentwise chord contradicts their entropy lower bound. Use a **countable subcover** of the competing set by second countability, then Borel–Cantelli on each member. The low-entropy set need not be compact. This is the [source argument, lines 488–521](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/paper/parts/p03_long_parity_words/joint_digits.tex#L488-L521). The mixture at θ = 1/3 rules out the stronger inference from that entropy constraint alone. It is not a realization theorem for the prime model.

### Minor 6 · Correct the adaptation inventory and test descriptions

[Provenance §4](../../notes/phase91/Collatz/Core/Provenance.md#L76-L88) matches all eleven supplied byte sizes and raw digests. The ancestor has seven public theorem declarations and two private ones. The net public increase is 19, not 15. The reverse API is a separate function, not a mode keyword. Core §3.3 cites Check 5 for affine pairs, but Check 3 uses (−1,−1) and tests a complemented first parity. The text's (0,−1) gives equal first parities. Early coincidences do not alone settle asymptotic dependence. Duplicate pairs do.

## Independent proof checks

**Probability.** Padding only the sampled row and solving for its partner preserves finite prefixes in either direction. Division on the even 2-adics is continuous. Averaging cuts telescopes with endpoint error at most 2‖F‖∞/N. At fixed precision k the conditional increments decrease by dropping the oldest pair and transporting the invertible slope. Their mean tends to h since the information loss is at most k. Thus every increment is at least h for every k, which justifies taking k = r before summing. Stationarity cancels the even departures. The odd-departure mass is constant on cycles of length 2^(r−2) for r ≥ 3, by repeated squaring starting at 9. On seeing the first odd departure before L the initial slope has atom bound 4L·2^(−r) before normalization. Take r to infinity first.

Past conditioning alone bounds any prescribed block by (1−α)^r and excludes all-zero parity in the limit. The stronger conditioning gives the flip mass ratio α/(1−α), retained under averaging and finite-residue recomputation. In reverse mode changing the first parity changes the inverse residue by an odd amount. In both directions the old pair and new partner recover the slope. The mixture coin costs at most one bit, yielding conditional entropy r−o(r). Subadditivity on multiples forces equality at every width. No sampled marginal limit is needed.

The tower property preserves the hypothesis after exposing earlier blocks, even for correlated letters. Conditional centered block averages have range length one. Seam and tail loss is at most ε/4, yielding the stated union bound with exponent −Nε²/(4L). The LP checks the two orientations of each flip inequality, both sampling directions and all 2^(2L−1) residue states per direction. Past-only inverse biased sampling and post-word offset cancellation both defeat weaker formulations.

**Applications.** For primes 2 and 5 the low parities are 01 and 100, the printed companions 10 and 001. GF-590 has block integers 0 and 6 with low parities 00 and 011. The shell containing 2 separates 0 from 2. In larger shells the gap of at least two between odd primes makes the unrounded reciprocal difference greater than one. Simultaneous reversal reflects every complete start. This uses injectivity and shell density without a prime independence hypothesis.

[Phase 87](../../notes/phase87/Reciprocal/README.md) supplies the arbitrary-schedule input, extending [GF-595](../../notes/phase80/Primes/README.md) and [GF-600](../../notes/phase81/Primes/README.md). Two coarse cells suffice after changing radix. Multiplying the whole-prefix exceptional count by maximum binary mass 2^(−n+o(n)) gives a summable bound. For fixed θ the bijection preserves maximum mass, aligned type counting gives 1−θ per row and projection gives (1−θ)/2 per pair in base 4. The shift-by-L invariant limit, shifted-window sandwich and phase mixing cost at most log_q L extra entropy per window. The upgraded paired 1−θ still requires the **Conditional** componentwise input. GF-622 leaves at most six trailing decimal digits free. Taking the first slot cut with S_J ≥ n/log₂10 leaves a tail of diameter O(2^(−n)), hence O(1) binary cells per history and 2^o(n) cells overall. The zero exponent yields no transfer. BC-01, BC-08, BC-09 and BC-48 match √2, π, ln 2 and the increasing decimal prime concatenation. No benchmark change follows.

## Interface and finite verification

**B1 ↔ B2.** I compared [B1 reference](../../notes/phase91/Collatz/Core/c2_reference.py) and [oracle](../../notes/phase91/Collatz/Core/c2_oracle.py) with [B2's specification](../../notes/phase91/Collatz/Edits/README.md) and [codec](../../notes/phase91/Collatz/Edits/lossless_codec.py). Bit i has weight 2ⁱ in lowVal and chronological priority in the lexicographic comparison. Rank fields have their own MSB-first serialization. Both compute e = (C+Mb) mod 2, then (C′,M′) = ((3ᵉ(C+Mb)+e)/2,3ᵉM), with b = e xor (C mod 2) on inversion. Both copy [0,P), start ordinary C2 at P, take max(1,⌊log₂(s+2)⌋), descend levels, select the first feasible tuple and copy at level zero. B2 uses only valid levels in its internal predicate. Discarded trial states have no effect. Independent flips of probability 1/(2j) meet Theorem 2.2 for either sampled row. The edit failure probability is at most 2j/M, so fixed-level feasibility is uniform. B2's shortened reservations and forced headers are separate schedules.

I compared both emitted rows and exact final cuts on all 512 nine-bit sources followed by the fixed suffix 101101011100, P in {0,2,5}, states (0,1), (−7,5), (19,−3), both directions, through the full block reaching length 16. All 9,216 comparisons passed. Supply lookahead and slice to the desired prefix. B1 stops before an unavailable whole block and can overshoot a target, while B2 streams and requires enough input for the next block. For example eight available zeros give six B1 output sites. With nine bits the levels are 0,0,0,0,2. Both 000000000 and 000000001 choose 001 on [6,9), emit B = E = 000000001 and reach (2,3). The same future source then gives the same future output. Only the original ninth source bit is lost. Inversion of E still gives B.

**Lean.** In an isolated Hail directory using copied dependencies and the LF source, Lean 4.36.0 (611c117) passed these commands with no warnings or errors.

```sh
lake env lean -DwarningAsError=true NormalityChecker/Phase91CollatzCut.lean
lake build NormalityChecker.Phase91CollatzCut
lake env leanchecker -v NormalityChecker.Phase91CollatzCut
```

The [module](../../NormalityChecker/Phase91CollatzCut.lean) SHA-256 was `d34a2e7a77b4b857a9365534d3ec127eb309a2050fd01a67bf9cb5f24112531d`. I generated the list from public theorem declarations, required length 26, ran Lean.collectAxioms on each, checked the allowlist {propext, Classical.choice, Quot.sound} and compared per-name axiom output with [LeanReplay](../../notes/phase91/Collatz/Core/LeanReplay.md). No sorry or custom axioms. I checked the statements in inventory order.

- 1–11 cover lengths, integer suffix lifting, actual iterated parity at every valid index with general and zero suffix, slope and oddness, both inverses and both state bounds. The inverse uses odd slope. Positivity bounds require the stated initial interval.
- 12–15 use actual slices and reflected complete starts. The simultaneous theorem requires equal row and query lengths respectively.
- 16–21 prove size, membership and uniqueness of the full word list, deduplication and the missing-element criterion.
- 22–26 compare observed counts, including absent partners, with exhaustive tests and universal predicates. The final guard enforces 2 ≤ j ≤ M before testing widths 1 through j, so natural subtraction outside the window domain is irrelevant. No theorem formalizes the analytic limit or Python execution.

**Python.** From [Core](../../notes/phase91/Collatz/Core/) I ran `python -I -B check.py` and `python -I -B -O check.py` on Python 3.13.13 and the corresponding python3 commands on Hail 3.14.4. All four exited zero and matched the committed LF [expected.txt](../../notes/phase91/Collatz/Core/expected.txt), 817 bytes, SHA-256 `d0dd5683e552cdf0c88c2c35dd7b86dcae928382bf25240695cae1d56f5b4532`. The Windows checkout expands LF to CRLF. The comparison used the Git blob. The three scripts have no assertion statements or floating-point arithmetic.

Coverage includes 4·2¹⁰ + 2·2¹² words, 1,280 four-bit predicate cases plus 512 five-bit cases, Cert(4,2) over 128 states and 16 source words each, the 110∞ test through length 50 and the collision with a common continuation. The six deliberate controls detect the one-bit shift and loss of bijectivity at m = 2 versus collapse at 0 or 2^N, missing reversal at 17, post-selected cancellation, truncated state reuse, the alternating tail of 13 and destruction of the GF-631 center difference. These controls differ from the illustrative rows in Core §2.5.

## Source checks and reconciliation

The [first Plasma statement](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p03_long_parity_words/joint_digits.tex#L609-L626) and [later statement](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/paper/parts/p03_long_parity_words/joint_digits.tex#L613-L630) match the deterministic-state theorem. Lines 21–1828 agree with 25–1832, including the proof at 737–800 shifted by four lines. Upstream HEAD resolved to the later pin. The cut, slope, flip and concentration mechanisms are shared and credited. No private paths or unsupported priority claims were found in B1.

I checked the versioned rStation texts from archived copies. [301 v2 §9, Theorem 8 and Corollary 9](https://rstation.ai/problems/collatz/papers/301/v2) give marginal exponential control for shifts with multiplier 3ᵃ and independent coins at bounded gaps, allowing arbitrary fixed other digits. Almost-sure normality extends to each fixed unit. This is close precedent for the noisy marginal construction. It does not supply the observed joint test. The live version pages were unavailable for independent refresh. A bounded check of the [paper index](https://rstation.ai/problems/collatz/papers) and Plasma revision did not establish supersession or priority.

| Earlier issue | Disposition in this tree |
|---|---|
| M1 | Correct limsup repair and example. See Minor 1. |
| M2 | Partially addressed. See Major 1. |
| M3 | Correct six-free-decimal-digit scope. |
| M4 | Introduction and bibliography hashes verified. The unused ternary file is outside B1. See Major 5 for paths. |
| M5 | Required aligned-limit direction survives. The converse needs Major 2. Sharpness pertains to the chord argument only. |
| M6 | Bounded-gap precedent explicitly credited. |
| Minor 1–3 | Correct slope distinction, formal disclaimer lines and four-lemma count. |
| Minor 4 | Shell density and seam control suffice with Minor 4 above. |
| Minor 5–6 | Outer loop distinguished and causal trigger restored. See Minors 2–3 for residual qualifications. |
| Minor 7–8 | Earlier periodic-law claims omitted. The finite center example makes no impossibility claim. |
| Minor 9–10 | Only the upper envelope is summed. The second pin's statement and proof starts at 107, 397 and 459 agree. |
| Minor 11–12 | The frontier comparison, missing estimate and administrative status are not carried into B1. |
| Minor 13–14 | Unverifiable. The supplied record announces fourteen but enumerates only twelve. No additional findings were inferred. |

Recheck the five major items before acceptance. The original-source, entropy and attribution corrections do not expand the scope of the kernel or finite evidence.

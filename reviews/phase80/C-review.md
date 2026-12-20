# Phase 80 · Wave 2 · Package C independent adversarial review

**REVISE** at `ba5df85c3e17d023f2a1316a187e418cad75da60`. The continuing reciprocal series is almost surely absolutely normal under both specified permutation laws. Natural order remains unresolved by these arguments. The binary gap conclusion changes materially once later literature is included. Cross-model review is not independent human peer review.

All line numbers below refer to [the Package C note](../../notes/phase80/Primes/README.md) at that SHA unless a different file is named. I reviewed the raw proofs, [dispatch](../../docs/phase80-dispatch.md#c--prime-order-and-the-full-binary-gap), [design](../../docs/prime-representations.md#change-only-the-order), registry, prior phases and checker in an initially clean isolated checkout. These are mathematical and source-level verdicts. The Lean targets are proposals.

| Claim | Verdict | First issue or scope |
| --- | --- | --- |
| C1 | ACCEPT WITH MINOR REVISIONS | Theorem 1.1 and (1.5)–(1.7) pass. Restrict the strict bracket to positive cuts and remove the period assertion at 131. |
| C2 | REVISE | Lines 161–163 overstate the witnesses. Equations (2.2), (2.6)–(2.15) survive. |
| C3a | ACCEPT WITH MINOR REVISIONS | Both the criterion and full-permutation conclusion pass. Use limsup at 370. |
| C3b | ACCEPT WITH MINOR REVISIONS | The strict all-class bound fails at (2,1). The asymptotic loss, (3.9) and restricted normality pass. Correct the generalization at 417. |
| C3c | REVISE | Line 49 overstates the open bases for BC-48. Line 470 has a false cap. The control works slot by slot. |
| C4 | REVISE | The open-status assessment at 36, 45 and 577 misses a sufficient later theorem. The gap identity passes. Repair the sandwich proof and historical comparisons. |
| Six Lean targets | REVISE | Reject target 2 as stated. Target 5 omits the advertised cover. Target 3 covers only the span step. |
| C5 finite certificate | ACCEPT WITH MINOR REVISIONS | Both replays pass. Narrow the reported scope of Checks 2–5 and correct equation references. |

## C4 first priority — a sufficient external input exists

**External input checked 2026-12-20.** Ding, Li and Zhang, [Almost additive complements and cancellation between divisor sums of adjacent dimensions, arXiv:2612.11137v2](https://arxiv.org/pdf/2612.11137v2#page=4), 14 December 2026, Theorem 1.4, p. 4, with proof in §7.3, pp. 35–36. For each fixed C > 0 and every sufficiently large real Y, at least c(C)Y/log Y primes p in (Y,2Y] have **both** neighboring gaps greater than C log p. I checked the quantifiers, endpoint convention and proof's last passage from log weights to counts. This is an unconditional statement in a preprint. I have not independently verified its full sieve proof or replayed any external Lean development. It also credits [OpenAI, Positive lower density of large prime gaps](https://github.com/openai/math/tree/main/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026), Theorem 1.1, for the sufficient one-sided predecessor. The deduction here uses only the directly checked Ding–Li–Zhang statement.

**Paper deduction for re-review.** Set Y = X/2 and C = 2. For each counted p the right gap d contributes

$$
(d-k_2(p)-1)_+ \ge (2-1/\log 2)\log(X/2)-2
$$

for large X. The first sum in (4.4) includes all these primes. Thus the uncovered liminf is at least c(2)(2 − 1/log 2)/2 > 0. Dropping the one possible straddling gap also works. This is a positive lower bound for all large cuts, without assuming a gap distribution. The word bound in [Phase 78, Lemma 3.2(4)](../../notes/phase78/Primes/README.md#L430) loses at most (L−1)(π(N)+1) starts. Every fixed zero word therefore has lower frequency at least this same positive constant in T₂. Taking large L gives binary nonnormality and letting L grow gives the corresponding lower discrepancy bound. [Phase 79, Lemma 3.1 and Theorem 3.2](../../notes/phase79/Tails/README.md#L264) preserve the true liminf at every fixed margin, with sublinear boundary and vanishing error. This gives nonvacuous **conditional** transfer on the full (P₂,R₂) pair. Normality of one member remains a premise. No simple nonnormality or benchmark change follows here.

The historical BLZ calculation alone falls short. That shortfall proves no obstruction. Replace the claim that the estimate is missing, register the external dependency separately if adopted, and recheck the strengthened conclusion at a revised SHA.

### Finite identity and exact threshold

* Lines 490–527 pass. The two endpoint lists strictly increase. The uncovered pieces have lengths ℓ₁−1, (ℓₘ₊₁−1−eₘ)₊ and (N−e_M)₊ after the first interval becomes active, with N uncovered before then. The interior term is (dₘ−kₘ−1+Δkₘ)₊. Positive part is increasing and 1-Lipschitz, so the extra cost telescopes to at most k_M−k₁. In binary 31→37 gives k = 5→6 and endpoints 40,42. Site 41 counts first as the final gap at N=41 and then as interior excess 1 at N=42, although pure excess is zero. Omitting p=2 changes just site 3 once reached.
* Line 531 first fails at N=ℓ_{M+1}−1, e.g. binary N=3, when the claimed strict positive slack is zero. The stated bounds also add to 3k_b(N)−3, which need not be ≤2k_b(N)+2. In the case p_{M+1}≤N<ℓ_{M+1}, the signed difference **before** taking positive parts is N−p_{M+1}−k_M+2, between 2−k_M and k_{M+1}−k_M. Its absolute value is ≤k_b(N). Add k₁+Δ^{len}≤k_b(N). This proves (4.3) with room. Later completed terms vanish as at 529. The other case at 530 passes. PNT places both nearest primes at N+o(N), proving (4.4).
* Lines 548–550 and 565 correctly give one implication above and the other below the threshold. To justify the ledger's **equality at** λ = 1/log 2, compare the counts directly. In each full gap, (m,m+K] empty costs exactly floor K sites up to truncation at zero. The last gap costs o(X) by PNT. Discard p≤X/log X at total gap cost o(X). Above that cutoff, |k₂(p)+1−floor(log₂ X)| ≤ 3+log₂ log X. Multiplying by π(X) gives o(X). Thus |G_{floor X}(2)| and |B₁(log₂ X)| differ by o(X). Further changing λ by h costs at most (|h|log X+1)π(X)+o(X), so positivity persists for some slightly larger λ. This step was missing from the claimed equivalence.

### Historical sources and limits of the controls

* [Bazzanella–Languasco–Zaccagnini v1](https://arxiv.org/pdf/0809.2967v1#page=4), Theorems 3 and 5, pp. 4–6, and [TAMS 362 (2010), pp. 2667–2684](https://research.unipd.it/retrieve/e14fb267-822d-3de1-e053-1705fe0ac030/%5B27%5D.pdf#page=5) agree on the relevant distinction. Integer starts are in (10), the optimized endpoint with ε slack in **(12)** and the interval in (13), published (1.10), (1.12), (1.13). Equation (11) is a second moment of gaps. Use (6),(7) for R, Δ and (8),(9) for their conditional analogues, with the k-tuple assumption (18). Correct 546, 557, 563 and checker 840–889. Theorem 5 counts prime starts for fixed λ<2/B, a different statistic.
* With B=3.454 the rational substitutions and monotonicity on the two indicated domains give the displayed brackets 1.145358745–746 and 1.508146803–804, with 1/log 2 in 1.442695040–041. These are witness values. Use λ strictly below each computed endpoint for positive mass. At the endpoint the squared numerator in (10) for that witness vanishes. The numerical shortfall applies to this witness only. BLZ pp. 4–5 compare [Cheer–Goldston 1987, Theorem 3](https://doi.org/10.1090/S0002-9947-1987-0911080-7) on (X,2X] and give 1+1/(2B)=1977/1727. Their own comparison gives zero at the old endpoint for B=1. I could verify the older attribution through BLZ only, not retrieve the original theorem. Avoid claiming strict positivity at equality from this formula. The heuristic at 563 evaluates to about 0.236290, not 0.236325.
* Line 570 passes for bounded clusters by PNT, more generally when K(X)G_max(X)=o(X). Merely sublinear K does not suffice. A lower bound on the maximum cannot yield the asserted big-O rate. [Maynard, Thm 1](https://arxiv.org/pdf/1408.5110v2) and [FGKT, Thm 1](https://arxiv.org/pdf/1408.4505v2#page=2) have a **squared** third iterated logarithm in the denominator with unbounded multiplier. [FGKMT, Thm 1](https://arxiv.org/pdf/1412.5029v3#page=2) gives the displayed single power. For an upper rate on a bounded cluster use O(X⁻⁰·⁴⁷⁵) from [Baker–Harman–Pintz, Thm 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf) or keep o(1).
* At 571, [FGKMT, (1.3) and following discussion](https://arxiv.org/pdf/1412.5029v3#page=4) confirm the needed primorial form Y(y)=j(P(y))−1 ≪ y² attributed to [Iwaniec](https://doi.org/10.1515/dema-1978-0121). The publisher lists 225–232. This gives H/P(y)→0 for a **single** residue class. Also address H/X by restricting to actual composite runs starting within the observation range (PNT), taking y=O(log X), or using the least nonnegative representative and observing that t≥1 gives no starts if P(y)>X. This does not control a growing union of classes.
* Line 572 mislinks [Merikoski](https://arxiv.org/pdf/1811.03008v3#page=2). [1908.08816](https://arxiv.org/abs/1908.08816) concerns n²+1. [Banks–Freiberg–Maynard](https://arxiv.org/pdf/1404.5094v2#page=2), [Pintz](https://arxiv.org/pdf/1407.2213v2#page=3) and Merikoski give limit-point conclusions. Those do not supply the asserted upper count. One fixed progression permits at most X/P+1 starts, enough for o(X) total length at O(log X) per gap when P=X^{ε+o(1)} for fixed ε>0. The extra 1/log X and removal of the o(1) in the exponent are unjustified. Delete the blanket zero-density attribution. Existence alone forces no positive density.

## C1 — arithmetic and comparisons

Lines 61–109 pass. Each exponent is (S_J−S_j)+2k_j−1 ≥1. For a proper prime divisor of b, k=1, leaving an integer factor b/p. At p=b, k=2 and division leaves b^{S_J−S_j+2}. After clearing only off-base primes, modulo any retained p_r exactly term r survives as a product of units. The denominator is therefore exact, including 1 at J=0. Binary repetitions (3,3) and (3,3,3) give 40/3 and 56. Distinctness matters. The logarithmic loss is ≤J+log_b rad(b)≤J+1. At 42 require J≥1 for the strict upper bound, since 0<0 fails. At 111 use sufficiently large K because the previous class is empty at b=K=2. PNT gives S_J comparable to b^K and J=O_b(b^K/K) even at the first slot of class K.

I checked [GF-10](../../docs/registry/GF.toml#L171), [GF-33](../../docs/registry/GF.toml#L672), [GF-590](../../docs/registry/GF.toml#L10579) and [GF-593](../../docs/registry/GF.toml#L10625). GF-10 uses an odd protected prime away from b and distinct other off-base primes. The paper denominator for W gives logarithmic size Θ((log N)^{2/3}). GF-33's [Theorems 6–7](../../notes/phase23/nonlinear-multivariate-and-denser-mu.md#L189) give p^k times the square-index auxiliary product for the displayed series, unchanged by V's integer fillers, hence log size Θ(log N). GF-590 states increasing order. [Phase 78, Thm 2.4](../../notes/phase78/Primes/README.md#L212) supports the arbitrary intra-class extension. GF-593 is conditional transfer, with a separate shortened binary remainder.

Euclidean division in (1.7) retains the unscaled local 1 at p=b. In the fixed placement the exception instead contributes b^{−(b+1)} to R_b. Shifting P at X≥b+1 and R at E_b(X) leaves the claimed primorial away from b by the same residue test. The X=b exception for P is real. Their log slope follows from θ(X)∼X and E_b(X)∼X. Uncovered sites come from interval placement, not denominator growth alone. Delete “Period ... exceeds shift” at 131. For b=2, (2,3) gives D=3, order 2 and shift 4. Even asymptotically D dividing b^t−1 yields only t≥log_b(D+1), insufficient as written.

## C2 — tails, circle branching and prefix probability

**First false witness, lines 161–163.** The admissible prefix (3,2,7,5) has S₄=10. Every completion satisfies

$$
U_2 < 2/3+1/4+1/28+1/160+1/1024
=103177/107520 <29/30.
$$

In fact every 3-first order has U₂<11/12+1/16<1. Hence at j=0 the naive bound holds on that branch. Say it fails **uniformly** while 2 remains possible, and delete the false lower bound. Starting (2,3) gives U₂>7/6. Starting (3,2) gives Tail₁>1/4. The latter branch has minimum four-term tail contribution 163/560. These examples show that multiplier 1 can fail, without proving 5/4 optimal.

**Surviving proof.** At every ordinary prime the normalized term is strictly below 1−b^{-k} because b^{k−1}+1<b^k in nonempty classes. The only excess over the telescoping difference is b^{-S_i} at the unique p_i=b, at most b^{-S_j−2}. One fixed later ordinary term supplies strict slack in the limit. The first future term alone exceeds b^{-S_j−1}. Thus (2.2) works also before 3, 5 or 7 in the corresponding prime base. At b≥3 the first term is ≤1/2 and the rest <10/27. No independence of the tail was used.

* At 232 replace n=S_{j−1}+m_j(n) by ≥ (equality holds with min(n,S_j) on the left). The subsequent bounds need only ≥. At 205–207 define arbitrary-offset compatibility by substituting that real offset for the prefix sum. The proof works uniformly. The candidate interval has diameter ≤1/4 and the open target enlarged by all tail possibilities has length ≤34/243 for b≥3 or ≤11/64 in binary after slot one. In the former bound maximize b^{-2}+(1−1/b+1/b²)b^{-3} at 3, since the coefficient alone can exceed 7/9. Two translates cannot meet the candidate interval. The first binary slot and k=1 use pool size directly.
* Subtract extreme reciprocals and use p_min p_max<b^{2k} to get the strict span in (2.10). With n≥S_j+1 the binary k≥3 span is <2, excluding two odd primes, including 5 and 7. The {2,3} pool costs at most two. For b≥3, k≥2, span ≤b gives ≤1+floor(b/2) odd choices. At the final slot put A=b^{k−ℓ+1}≥b. Span ≤A+b−1 gives at most ceil((A+b)/2)≤A odd choices even when ℓ=k. The completed binary cap of one requires an extra digit. Intersecting with the remaining pool preserves every cap.
* Every length-J history has probability 1/[(m_K)_R ∏_{k<K}m_k!]. Count extendible prefixes by bounding every fiber, without conditioning future draws on the output. Small completed classes with m_k≤b cost factor 1. Comparing (m−i)/(R−i)≥m/R and R!>(R/e)^R gives (2.12). The last numerator ≤b^{R+K−ℓ} against (m_K/e)^R costs exactly −((R−1)K+ℓ)+O_b(R log K) in log base b. PNT gives m_k comparable to b^k/k and n comparable to b^K. The completed losses sum to O_b(b^K log K/K), and R≤1+n/K. This proves (2.13) at every cut after enlarging the constant for finitely many small n. The incorrect range witness never enters.

## C3 — the two random laws and natural order

**C3a, lines 335–372.** At n=floor(m log_b g) a target has length at most one source cell. Its left cell and next cell suffice, even at nonaligned endpoints. For instance [1/3,2/3) needs both binary halves. Half-open endpoints exclude a third cell and n=0 needs one. The mass loss is at most 2b at comparable resolution apart from the transferred sublinear exponent. Taking m=M+L−1 accounts for every start, including terminating expansions. Under uniform word counting only, each residue class has floor((m−r)/L) independent disjoint trials. After centering and allowing the L−1 end correction, [Phase 78, Lemma 2.2](../../notes/phase78/Primes/README.md#L161) gives the exponential factor exp(−m/(32q²L)). The cylinder loss eventually consumes at most half the exponent. The geometric series in (3.3) converges. At 370 first Borel–Cantelli gives eventual ≤1/q, hence **limsup** ≤1/q. Existence of the zero limit follows after intersecting over q, and the countable intersection over g,L gives simultaneous normality.

**C3b, lines 390–449.** At b=2,k=1, m=0 and Q=1, so (3.4) ends in 0<0. Use ≤ with strictness for m>0, as checker 713 already does. The multinomial bound gives loss ≤m log_b Q. Bucket capacity b^{k−s} gives ∏m_u!≤b^{(k−s)m}. Subtract from the factorial lower bound using PNT for the whole class to get loss ≥m(s−log_b k−O_b(1)). Thus (3.5) passes.

I tried empty buckets, then all singletons, then increasing pool sizes. At (2,4) both draws are deterministic. At (7,1) three buckets are empty and three are singletons. In general even putting **all** buckets of size ≤b first consumes at most bQ slots. More importantly, for any order the restricted history denominator is ≥∏r_u!≥R!/Q^R because the active falling factorial dominates its drawn factorial. Empty buckets contribute 1. The right side of (3.9) can exceed 1 for early cuts and remains valid. The error R log_b(e b^{K+1}Q/R) increases up to b^K/K² and there is O_b(b^K/K^{3/2}). Above that split the logarithm is O_b(√K), and R≤1+n/K. Completed losses sum to O_b(b^K/√K). This proves (3.6) even for hostile order. For 417 define the maximum over K/2≤k≤K and absorb earlier classes by geometric decay. For linear schedules use max(1,floor(θk)) and charge θk per draw plus logarithmic losses. At θ=1 the fixed order can be **any** prescribed ordering, e.g. reversing the two binary singleton buckets 3,2. Only increasing bucket order yields natural order.

**C3c, lines 460–478.** Scaling the earlier terms gives exactly (3.11) by C1 at J=j−1, including Φ₀=0 and zero residues at radix divisors. The scaled future term is strictly between b^{−k−1} and (1+b^{-2})b^{-k}. Line 470 nevertheless uses the wrong resolution. With b=5, k=3 the six primes 97,101,103,107,109,113 have reciprocal span 25/97−25/113=400/10961<1/25. Set η=1/125 and Φ=1−25/113−η. All six images land in [0,1/25). Use the b² cap for k−1 digits or state the b cap for k digits with the proper tail envelope.

The artificial offset cancels each local term even at p=b, leaving k−1 leading zeros. Define an artificial digit string by concatenating those k-digit outputs. At most J exceptions through S_J give limiting zero frequency one. These local reals need not form one orbit. In natural binary order, multiplying the first artificial remainder by four gives 2/3 plus the second remainder, contradicting consistency modulo one. The control only defeats an argument allowing arbitrary offsets. The actual recurrence is constrained and there is no remaining random draw. Slot-start sums alone do not control all internal positions. Keep natural normality open. [BC-48](../../docs/constants/bc-48.md#L21) concatenates primes themselves. At 49 replace “g ≠ 10” by “g multiplicatively independent of 10” since base 100 already follows from decimal normality.

## Wave 3 specifications

Source audit against [Phase78PrimeBlocks](../../NormalityChecker/Phase78PrimeBlocks.lean#L40), especially blockLen at 45, blockVal at 48 and uncovered_zero_run_card_ge at 627. The namespace and argument order match. No Lean elaboration or kernel verification was performed.

| Target and lines | Verdict | Exact scope, nonvacuity and repair |
| --- | --- | --- |
| 1 · 595–612 | ACCEPT | Zero-based take j is the preceding length and range makes indexing safe. Natural subtraction stays in range. Rat.den and the filtered Nat product match. Empty list gives 1, binary [3,2] gives 3. |
| 2 · 614–625 | REJECT | b=2, S_j=0, tail=[2,2] meets all premises and T=1+1/4=τ. Three copies exceed τ. Require tail.Nodup or at most one occurrence of b. With that premise finite telescoping leaves the positive last scale. A singleton [2] then passes. Retain a fixed ordinary-term margin for the infinite strict limit. |
| 3 · 627–634 | ACCEPT WITH MINOR REVISIONS | The hypotheses imply positive denominators and L>0. Binary k=3, S_prev=0, p₁=5, p₂=7, L=1/4 is feasible. Match the comment to strict p₁<p₂. This rational span lemma alone does not formalize circle lifting, odd-prime cardinality or the completed and partial caps. Add those for the dispatch branching priority. |
| 4 · 636–639 | ACCEPT | Factorwise comparison proves the cleared inequality. R=0 gives 1≤1 even for m=0. At m=3,R=2 it gives 18≤24. The exponential comparison remains on paper. |
| 5 · 641–646 | ACCEPT WITH MINOR REVISIONS | The Nat inequality includes empty U via 0^0=1 and two singleton buckets give 2≤4. No interval appears. Remove the cover claim from the comment or state a separate two-cell lemma with b^n≤g^m<b^{n+1}. |
| 6 · 648–664 | ACCEPT | All M starts are active, stronger than the comment's lo 0≤N. Truncated differences are exact, including overlap and overshoot. M=1, [3,5], N=3 gives 2 uncovered. Treat M=0 separately and clip intervals when connecting to the earlier Fin-indexed run lemma. |

## Finite checker and Hail receipt

[Checker](../../notes/phase80/Primes/check_prime_order.py) · [inputs](../../notes/phase80/Primes/inputs.json) · [expected stdout](../../notes/phase80/Primes/expected_output.txt). Deterministic standard library, no sampling seed. The sieve through 100200 suffices for this configuration. AST counts were 0 Assert nodes, 0 float literals and 0 float calls. Division paths use Fraction or integer floors. Explicit require guards survive optimization.

1. Lines 157–331 use 8 bases × 3 orders × 36 cuts including zero, with 13,849 residue comparisons and separate repeated-prime controls. At X=60, U, P and R agree on the off-base denominator while shifted C is integral.
2. Lines 334–525 enumerate 2!³·5!=960 and 1!·3!·5!=720 histories at S=43,22. Open enclosures and modular cell deduplication give **upper bounds** on hits through n=30,16. The printed “max exact/bound” concerns enclosures. Line 461 checks only the upper side when 3 leads. Add the (3,2,7,5) regression and test the repaired lower bound. At 395 check width directly or use cell-index difference ≤1. The configured widths already suffice.
3. Lines 528–626 maximize over all translations of the enlarged open arc by strict spans on doubled sorted points. The 329 configurations use the full class at draws 1 and, where available, 2, completed extras 1,2 and every ℓ. This is exact for the envelope, potentially conservative for extendible histories.
4. Lines 629–750 exhaust lengths through 5 then sample seven indices each through 12 across six radix pairs, 223,364 covers. The 42 partitions and 30,130 partial multinomial tests use numerical bucket order. They verify ingredients of (3.9), without exhausting orders or testing its asymptotic rate.
5. Lines 753–837 compare modular and directly scaled offsets at 75 slots, check local cancellation and certify differing digits at binary 4, ternary 1 and decimal 3. They do not test line 470 or orbit consistency.
6. Lines 840–1068 compare an explicit site union with (4.1)–(4.3) at N=1…5000 in bases 2,3,4,10. The four larger binary reports are formula diagnostics, including final gap 12 at 50,000. The atanh remainder, integer root bracketing, Stirling recurrence and increasing endpoint function give exact outward bounds for the configured inputs. No finite result establishes a density.

**Replay passed.** I streamed `git -c core.autocrlf=false archive ba5df85c3e17d023f2a1316a187e418cad75da60 notes/phase80/Primes` as binary stdin to `ssh -o BatchMode=yes hail`. Linux Hail 7.0.0-43-generic x86_64, Python 3.14.4. The remote shell used the following steps inside a private temporary tree.

```sh
set -eu
d=$(mktemp -d /tmp/p80C-review.XXXXXXXX)
trap 'rm -rf -- "$d"' EXIT
cd "$d"
tar xf -
cd notes/phase80/Primes
sha256sum inputs.json check_prime_order.py expected_output.txt
wc -c inputs.json check_prime_order.py expected_output.txt
time python3 -I -B check_prime_order.py > run1
time python3 -I -B -O check_prime_order.py > run2
cmp expected_output.txt run1
cmp expected_output.txt run2
sha256sum inputs.json check_prime_order.py expected_output.txt run1 run2
```

Both runs and both comparisons exited 0, elapsed 24.438 s and 24.128 s respectively for the Python runs. Input hashes were unchanged. Separate read-only exact arithmetic in the same session checked the binary counterexample, fixed-offset span and small periods.

| Blob | LF bytes | SHA-256 |
| --- | ---: | --- |
| inputs.json | 1556 | `2caa60bcde8f1f9d9de2bdf1821863837e8132fbde484d16d62746f496c8ee5c` |
| check_prime_order.py | 46275 | `7e39043bcacda91e81d25bb1390ba9cf80c8b31d903614cd5a587a46f5be2dc0` |
| expected_output.txt, run1, run2 each | 2539 | `54ad9e9a1c2739895dc0902ea403f466951954f5d496d49945c8c9cc85938f08` |

**Next recheck.** Prioritize the external theorem and binary implication, then test the repaired tail signature and the adversarial span and empty-class cases. Keep the two random-law proofs independent of the prime-gap input.

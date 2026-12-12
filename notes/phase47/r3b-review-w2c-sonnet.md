# R3b review of W2-C-Gen (Euler cube generalization and Lane C audit)

Reviewer R3b (Claude Sonnet 5.5), Phase 47, branch `research/phase-47-cross-radix-digit-laws`, base `8842c2b`. Targets: [w2-c-euler-general-audit-sol.md](w2-c-euler-general-audit-sol.md) (cited below as "note", line numbers of that file) and [phase47_w2_c_euler_general_sol.py](../../scripts/phase47_w2_c_euler_general_sol.py) (cited as "script"). I edited no other file. **Cross-provider AI review is not independent human peer review.** It lowers the chance of an undetected slip but carries no peer-review standing.

## Verdict: Accept with minor fixes

I found no error that invalidates a theorem, table entry, constant, quantifier or evidence label. Every claim I could recompute by hand or by an independent run came out as stated. Findings are one proof-text inaccuracy (M1), one evidence-strength gap (M2), and wording or replay-hardening items (m1–m8). None changes a conclusion.

## What I attacked and what happened

| Item | Result |
|---|---|
| §1 tail bound `(2m+3)/(2m+1)<b^{m+1}`, `5/9` at b≥3,n=1, `7/8` at b=2,n=2 and why n=1 fails at b=2 (`5/4`) | holds. The b=2 partial sums `1/8 > X > 1/64` are valid because magnitudes decrease from term 2 on. |
| §1 `⌊-(2n+1)/q⌋ = -1-⌊2n/q⌋` | holds (`⌈(k+1)/q⌉=⌊k/q⌋+1`). |
| §2 `T_{n+2r}-T_n=r(2n+2r+1)`, `gcd(4r,b^{h+L})=G` for h≥h₀, the full-coset argument, the last index `n_*+2r(P-1)` | hold. I recomputed the example (b,r)=(2,3): G=4, h₀=2, `T_c mod 3 ∈{0,1}`, classes c=0 and 4, spans `6·2^L` and `12·2^L`. |
| §2 `C_{b,r}` (needs `L+H ≤ (H+1)b^L`, `T_idx ≤ (idx+1)²/2`) | holds. |
| §2 necessary bound, binary: `M-18 ≥ M/2+2` (M≥40) gives `T_{M-18}-2 ≥ M²/8+2`; L≤3 start count; L=4 (`1011` absent from the 31-digit prefix, equality `32=4⁴/8`); L=5 (`251`) | hold. I regenerated the 31-digit string and it matches line 48 exactly. |
| §2 necessary bound, b≥3: seam inequality `4L+9 ≤ 2^{L+4}`, count `(L-1)(2L+3)` vs `b^{L-2}` (`75<81`, successive ratio ≤ `133/75<3`), complement bound needs b≥3 (`1-1/b ≥ 2/b`), `m²/4 ≤ T_{m-1}+1`, `b³≥16` | hold. |
| §2 U-inequalities and grouped-radix identities and additive constants | hold algebraically. I also tested the identity `N_min^{(B)}(K)=⌈N_min^{(b,r,0)}(rK)/r⌉` against a direct base-B digit scan for (b,r,K)=(2,2,1..3),(2,3,1..2),(3,2,1..2): all equal. |
| §3 all 8 table rows, `h=0` wraps and `h=1,j=0` | all 16 wrap entries and 16 yes/no entries re-derived by hand, no discrepancy. |
| §3 covering costs per class for both parities: the sup of the minimal cost is `3/4` (even L, at x=1/2, classes 1 and 3) and `9/10` (odd L, class 1 at x=4/5, class 3 at x=1/5) | holds. Omitted-code argument (`p=3^h≥16(L+4)`, `h ≤ L+4`, `p<48(L+4)`, top half has ≥4 integers, `n ≥ p/4 ≥ L+h`, cost `O(L²)`) holds. |
| §3 necessary side (v≡7 mod 12 near M/2; v≡1 mod 12 near 4M/5), h=0,1,≥2, both parities | holds. At x=4/5 the h=2 odd hit gives `9w/2=0.9M`, matching the stated `n ≥ 9M/10`. |
| §3 numerics (my run of the script's `structured_threshold`) | `N_min^{(3)}(L)/9^L`: L=6 `0.27997`, L=7 `0.40467`, L=8 `0.28111`, L=9 `0.40499`, L=10 `0.28123`; targets `0.28125` and `0.405`. |
| §3 oscillation endpoints `½log₃(32/9)` and `-1+½log₃(200/81)` | recomputed (≈0.577, ≈-0.589), correct. |
| §4 permutation claim for `T_n mod r` | holds for r∈{1,2,4} only (needs `r` a power of 2 so that the second factors `2i+2i'+1`, `2i+2i'+3` are units). The note already restricts to r=2,4. |
| §4 omitted-residue table, every entry, via both eligible classes for all h<H | matches script `misses`; I re-evaluated the r=2 entries by hand. |
| §4 seams for residues 5, 6 and 11 | suffix logic correct, but see M1 for the s=2 wording. |
| §4 numerics (my run) | `N_min^{(2,r,a)}(L)/4^L` at L=12: r=2 gives `1.9954, 1.9963` (target 2); r=4 gives `7.977–7.989` (target 8). |
| §5 Prop 5(a) and (c) | hold at L≥6. At L=5, t=3, `v=7` also occurs at (n,h)=(28,3), as stated. |
| §5 Prop 5(b) repair and threshold L=6 | holds. I re-derived all three cases (k≥2 with n odd, k≥2 with n even, k=1), the multi-boundary reduction, the early prefix `000001100010101001100` (runs of ones at 6–7 and 18–19, both preceded by `00`) and the t=2 mismatch `1` vs `0` at positions 4 and 16. |
| §5 pure-rational `<18` | `√2>140/99` (19600<19602), `ln2>842/1215` (=2·421/1215, from `2·artanh(1/3)`), product `>44/45`; `(88/5)/(44/45)=18` exactly, so strictness comes from the two strict inequalities and `x-y<88/5`. `y²≥z²+z-4>(z+2/5)²` needs `z>20.8` (`z≥46`). All correct. |
| §5 type-A density | I enumerated type A for t=2 up to L≈2¹⁸: density at `L=2^k` is `0.12505` (k=17) and at `5·2^{k-2}` is `0.199994`, so limits `1/8` and `1/5` are right. The exceptional-L list in Lane C (30,32,34,36; 61,…,75; 124,…,154) is reproduced. |
| Prop 4 small-width table (L=8..14, g, maxima, `2^L-11`) | every entry recomputed from `τ=⌊(L+3)/2⌋`, `σ=⌊(L+2)/2⌋`, g least with `2^{g+1} ≥ L+g+4`; all correct. |
| Script replay | `python scripts/phase47_w2_c_euler_general_sol.py` and `python -O …` both exit 0, 13 output lines each, byte-identical (`cmp`), about 22 s each on Windows. AST scan: 0 `assert`, 0 float constants, 0 true divisions, no `float`/`round` calls. |
| Extra (base, stride) pairs not in the script | I ran the script's own `phase_hit`/`structured_threshold` on 18 further pairs, including (2,5,5), (2,6,5), (2,8,4), (3,3,4), (3,4,4), (3,5,3), (4,3,3), (6,2,3), (6,3,2), (6,4,2), (9,2,3), (12,2,2), (12,3,2), (7,2,2), (8,3,2), (10,3,2), (10,4,1), (15,2,2). For all phases and widths: every code is covered by the stated cap, `N_min ≤ T_cap ≤ (C b^L)²`, and `c_b N_min ≥ b^{2L}`. No failures. |

## Findings

### Critical
None.

### Moderate

**M1. Note line 133: "the only other possible seam has s=2 in an odd block" is false as written.** For an odd incoming block n≥2L+4, every s with 2≤s≤L-1 produces a window ending in `11`. The suffix is `0011` for s=2, `0111` for s=3 and `1111` for s≥4, because the even predecessor ends in `00`. None equals `1011`, so the conclusion survives, but the sentence says something false and a reader checking only s=2 would miss s≥3. *Fix:* replace by "an odd incoming block with s≥2 gives a suffix ending in `11`, namely `0011` (s=2), `0111` (s=3) or `1111` (s≥4), and none is `1011`."

**M2. The sharp constants of §3 and §4 are proved only "for all sufficiently large L" and the replay does not exercise the limits.** The statements at lines 104, 133 and 139 carry no effective L₀. The script validates `N_min^{(3)}` only through width 7 (script line 313, `(3, 1, 7)`) and binary strides only through width 9, where the observed ratios (e.g. `0.985` against `2`) are still far from the limits. The ternary check in `audit_sharp_constants` (script lines 365–382) tests only the interior cost of a hand-picked `v`, with an ad hoc tolerance `120·denominator`. It does not test seam-freeness or the minimum over all codes, so it does not certify the necessary side. My independent runs agree with the claims (table above, ternary through L=10, strides through L=12, each under a few seconds), so this is an evidence-strength issue, not a mathematical one. *Fix:* extend the `cases` tuple and the width caps to ternary stride 1 through width 10 and binary strides 2 and 4 through width 11, or state in the note that the finite checks only illustrate the limits and carry no weight in the proof. State in §3 and §4 that the O(·) terms are non-effective in the proof as written.

### Minor

**m1. Notation collisions.** `H` means `h₀+r-1` at line 42 and `log₂(4r)` at line 122. `p` means `3^h` at line 102 and `(a+L) mod r` at line 122. `t` is the terminal run length in §5 but an unrelated quotient in line 149. `M` also changes meaning in §3 versus §4 only by base, which is fine. *Fix:* rename the §2 constant (for example `H₀`) and `3^h` (for example `P`).

**m2. Line 56: "the ratio of successive polynomial counts is less than 3 for L≥6".** Correct, but state the ratio: `L(2L+5)/((L-1)(2L+3)) ≤ 133/75` for L≥6 and decreasing, so a reader need not recompute.

**m3. Line 42: "The fixed-word count in that theorem has an L-dependent error."** Vague, with no quantification. Either state the Phase 46 error term it refers to or delete the sentence. Also worth one line: `C_{b,r}=2r b^{h₀+r-1}/G+h₀+r` grows like `b^r`, so the grouped additive constants at lines 77 are valid but not small for large r.

**m4. Line 220: "identical passing output on Windows and on Hail."** I reproduced the Windows half (normal and `-O` runs identical, exit 0, 13 lines). I did not run on Hail, and the repo holds no receipt for it. *Fix:* cite a receipt (log or CI link) or scope the sentence to the runs actually recorded.

**m5. Script lines 402–405: AST guard is narrower than its message.** It rejects `ast.Assert` and float constants, but not `/`, `float()`, `round()`, `math`, or `**` with a negative or float exponent. I confirmed none occur now. *Fix:* also reject `ast.Div`, calls to `float`/`round`, and imports other than `ast`, `math.gcd` and `pathlib`.

**m6. Script gap: the odd-prime part of `G` is never exercised.** `cases` (script line 313) pairs strides 3 with base 2 only and base 3 only with strides 1 and 2, so G is always a power of 2 times 1 (for 4r=8 and b=3, `G=1`). The multi-prime or odd-prime branches of `supported_divisor` (script lines 276–282) are untested. I ran (3,3), (6,3), (12,3), (6,4) and (12,2) with `G=3,12,12,16,8`; all pass. *Fix:* add `(3,3,4)`, `(6,3,2)`, `(12,3,2)` to `cases`.

**m7. Script does not replay the grouped-radix identities (lines 73–74) or the U-inequalities (lines 65–68).** I checked the grouped identity on six `(b,r,K)` triples (above). *Fix:* add a short direct base-B digit-scan check for (2,2,K≤3), (2,3,K≤2), (3,2,K≤2).

**m8. Clarity items (no change in truth).**
- Line 212: say the density claim is for the t=2 word (Lane C's `r=2`). For t=3 the same dyadic count gives limits `1/16` and `1/9`; never simultaneous with t=2 by Prop 5(c).
- Line 100: the class-1 list for odd L omits the available even `h=1, j=0` hit (cost `3x/2`). It never beats the stated minimum at x=4/5 (1.2 vs 0.9), but say "minimum over all available hits" and list it for completeness.
- Line 118: the claim that `U₃(N)-½log₃N` decreases on each threshold interval holds because `U` is constant there for large L; one clause saying so would help.

## Evidence-label and scope check

The labels at line 3 are consistent with the repository conventions: **Paper proof**, **External input** (Jacobi), **Finite certificate** (replay). The note does not claim Lean verification, does not move any benchmark status, and keeps the cross-model-review disclaimer. The sharp constants are correctly confined to ternary stride 1 and binary strides 2 and 4. Nothing in the note relies on a finite digit statistic for a theorem.

## Disclaimer

This is cross-provider (Claude Sonnet 5.5) adversarial AI review of an OpenAI/Codex-authored note. It is **not independent human peer review**, and no result's status should change on its strength.

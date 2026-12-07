# R1-E review of W1-E (Euler dyadic floors and ternary successors)

Reviewer **R1-E-Opus**, a cross-provider AI adversarial review. Audited files:

- `notes/phase54/w1-e-euler-astra.md`
- `scripts/phase54_w1_e_astra.py` (SHA-256 `4b562bde7a5e6fccd4526834d9ff96b962aac95c5dcd397e9f46eb709887f8ee`)
- `notes/phase54/manifests/euler-moving-mod-batch.json` (SHA-256 `d8f5c2f2a6ff5758b813ff2c4e25a716ffd3028421dd767d54bc61b6790444b3`)

Base revision `7e0812e972c416fdc47b9e98d7b6292c8d66d113`. The W1-E files are untracked on `research/phase-54-arithmetic-certificate-search`. I did not edit them.

**This is a cross-provider AI review. It is not independent human peer review.** Nothing below upgrades an evidence label. Finite computations are finite measurements only.

## Verdict

**Accept with minor fixes.**

I found no Critical or Major defect. I re-derived every mathematical claim in the note by hand and checked each against independent computation. Both verifier runs reproduce the recorded hashes. A separate re-implementation, sharing only the literal `WITNESSES` data with the W1-E script, replays all 351 stages and returns the same two survivors. The six findings below are labeling, clarity and handoff-consistency issues.

## What I re-derived

### 1. Lattice setup, parity and sign conventions (§1)

- **Determinant.** I checked that \(E_kD_{k-1}-E_{k-1}D_k=2\sigma\) with \(\sigma=(-1)^{k-1}\): it holds at \(k=1\) (value \(3-1=2\)) and changes sign at each step. With \(\varepsilon_j=D_je-E_j\) this gives \(D_k\varepsilon_{k-1}-D_{k-1}\varepsilon_k=2\sigma\), where the second term vanishes in the limit. The cross terms of \((F/2)\cdot(a\varepsilon_k+b\varepsilon_{k-1})/2\) then tend to \(\sigma ab/2\). The identity \(E_kq-D_kp=\sigma b\) follows, so \(p\) is odd when \(q\) is even. ✔
- **Branch classes.** \(R_k\equiv-1\pmod 8\) on even \(k\) and \(R_k\equiv1\pmod{64}\) on odd \(k\). I checked this numerically for \(k<300\). It gives \(b\equiv a\pmod 8\) on even indices and \(a+b\equiv0\pmod{64}\) on odd ones. In both cases \(\sigma ab\equiv-1\pmod 8\). ✔
- **Sign convention.** A positive signed limit means \(2^ne-p_n>0\), i.e. rounding down. For even \(k\), \(\sigma=-1\):
  - \((31,-9)\) gives \(+279/2\), and \((7,-41)\) gives \(+287/2\). Both survivors therefore round down.
  - Negative values have magnitudes \(\equiv1\pmod 8\). Positive values are \(\equiv7\pmod 8\). With every magnitude \(\le289\) excluded except 279 and 287, the rounding-up floor is \(297/2\), and the next positive value is \(295/2\).
  - This is consistent with Phase 53. There the 73 branch was negative (rounding up), so rounding down had the higher floor \(79/2\). Here the survivors are positive, so rounding up has the higher floor. The conventions agree. ✔
- **Uniqueness of the root modulo 4096.** The cited Lean theorems `pade_ratio_distance_two_even` (\(c=2\), needs \(0<k,t\)) and `pade_ratio_distance_two_odd` (\(c=4\), same class mod 4) match the note. Two consequences follow:
  - On a branch, \(R\bmod 2^{c+12}\) is injective on index classes mod 4096.
  - Every admissible pair has exactly one root per class. On even indices, 2048 classes biject onto the 2048 residues \(\equiv-1\pmod 8\). On each odd class, 1024 classes biject onto the residues \(\equiv1\pmod{64}\).

  I confirmed root uniqueness for all 272 keys at precision \(2^{14}\) or \(2^{16}\). I also confirmed that each root lifts to \(k+4096\) and \(k+8192\). ✔

### 2. Completeness of the 272-branch roster

I generated the roster independently by enumerating the whole box: \(a\in[1,289]\), \(b\in[-289,289]\), both odd, \(\gcd=1\), \(9\le|ab|\le289\), plus the parity conditions.

- It matches the script's keys exactly: 272 members, 232 even-index pairs and 40 odd-index branches (20 per class).
- Cumulative counts: 56 through 73, 58 through 79, 238 through 255, 260 through 277, 264 through 279, 270 through 287, 272 through 289.

No admissible branch can be missing:

- \(a>0\) is forced because \(D_k/D_{k-1}\to\infty\) and \(F=2^N>0\).
- \(a\) and \(b\) are odd because \(p_n\) is odd.
- \(\gcd(a,b)=1\) because a common odd divisor would divide \(2^N\).
- Products \(\equiv3,5\pmod 8\) fail parity.
- Products below 9 are excluded by the Kernel-verified theorem `euler_dyadic_floor_nine_halves`.
- At 289, the only primitive pairs are \((1,289)\) and \((289,1)\), both even-index. The odd-index pairs \((1,-289)\) and \((289,-1)\) have \(a+b=\mp288\not\equiv0\pmod{64}\). \((17,17)\) is imprimitive.

**Even numerators.** \(C_n=4^vC_m\) with \(p_m=P\) odd and the same sign, and \(m\to\infty\) on bounded subsequences. This gives a floor of \(\ge558\) for either sign. ✔

**Translation into floors.**

- The global and rounding-down floor is \(279/2\). The rounding-up floor is \(297/2\).
- The floor is \(287/2\) off \(n\equiv4\pmod{110880}\), since \(N=n+1\equiv5\).
- It is \(295/2\) off both \(n\equiv4\) and \(n\equiv11\).
- \(5544\cdot20=110880\), and \(4,11\not\equiv8\pmod{5544}\). So the old class \(n\equiv8\pmod{5544}\) gets \(295/2\).
- Binary runs: \(279/2>2^7\) gives \(H\le n-8\) eventually.

All ✔.

### 3. Moving Jacobi lemma and the product-73 elimination (§2)

- **Reversed-sum congruence.** \(D_k\equiv(-1)^{k-r}D_r\pmod p\) for every odd prime \(p\mid k-r\). I checked 24,063 instances (\(1\le k\le400\), \(-20\le r\le20\)), including all reflected anchors. Only the modulus-\(p\) version is used. That is enough, because \((G/w)=\prod_{p\mid w}(G/p)^{e_p}\).
- **Symbol transfer.** \((G/w)=(F(k)/w)\) whenever \(\gcd(G,w)=1\). I checked 3,279 random forms with an independently written Jacobi routine. The condition \(\gcd(G,w)=1\) for actual solutions follows from \(2^N\not\equiv0\). ✔
- **Anchor \(r=-2\).** \(D_{-2}=-1\) and \(D_{-3}=-7\), so \(G=F(-2)=-80\) (\(k\) is even). \(t=v_2(388)=2\) and \(w\equiv97\pmod{1024}\), so \(w\equiv1\pmod 8\). The condition becomes \((-5/w)=(w/5)=1\), i.e. \(k\equiv2,4\pmod 5\). Intersected with the projection \(\{0,2\}\), this leaves \(k\equiv2\). ✔
- **Anchor \(r=3\).** \(G=-F(3)=-(73\cdot71+7)=-5190=-2\cdot3\cdot5\cdot173\). \(w=k-3\equiv383\equiv7\pmod 8\). Then \((-1/w)=-1\), \((2/w)=1\), \((3/w)=-(w/3)\), \((5/w)=(w/5)\) and \((173/w)=(w/173)\). Since \(N\) is odd, the requirement is \((w/3)(w/5)(w/173)=+1\). The actual values are:
  - \(w\equiv2\pmod 3\), giving \(-1\).
  - \(w\equiv-1\pmod 5\), giving \(+1\).
  - \(w\equiv-1\) or \(81\pmod{173}\), giving \(+1\) (\(173\equiv1\pmod 4\), and \(81=9^2\)).

  The product is \(-1\), a contradiction. ✔
- **Exponent lifts.** I independently recomputed the 43 lifts and their counts 32, 20, 16, 9, 1, ending at \(N\equiv9\pmod{238392}\), and the projections \(\{2\}\), \(\{0,2\}\), \(\{2,84\}\). ✔
- **Small \(k\) and the control.** Both anchors need \(k>3\), and \(F(k)\ge73D_{10}\gg2^{16}\) gives \(N\ge16\) for \(k\ge10\). The positive-index solutions with \(k\le60\) are exactly \(k=2\). The control \(k=2\), \(N=9\) is preserved, since the \(r=3\) modulus there would be \(-1\). ✔
- **Product-79 cover.** I recomputed the images mod 3, 7 and 13 for both pairs: \(N\) odd, \(3\mid N\), and \(N\bmod12\in\{0,1,5,8,11\}\). Together they exclude both pairs. ✔
- **Product-105 witness.** \(F_{7,15}(7)=78721546=2p\) with \(p=39360773\). \(p\) is prime (deterministic Miller–Rabin), and \(p-1=2^2\cdot11\cdot29\cdot109\cdot283\). \(2^{1289458890720}\equiv1\pmod p\). Streaming all \(2p\) steps independently gives the projection \(\{2,28584002\}\), and both have \(((k-7)/p)=-1\). With \(w\equiv2251\equiv3\pmod 8\), \(N\) even and \(p\equiv1\pmod 4\), reciprocity requires \(+1\). ✔

### 4. Valuation lower bound \(B\ge2\) (§3)

The pigeonhole argument checks out step by step:

- There are \((H+1)^2>2^{2s}\) pairs.
- A collision cannot give \(F=0\), since the primitive kernel vector \((D_{k-1},-D_k)\) has entries larger than \(H\).
- Neither coordinate vanishes, since \(2^{2s}>H\).
- \(t\le s\).
- After dividing out \(2^t\), the form is even with both coordinates odd. Removing the odd gcd keeps the valuation and lowers the height.
- \(2+2^{s-t+1}\le2^{s-t+2}\).
- This gives \((2-B')s+(B'-1)t\le Ak+2B'\), with \(s/k\to\infty\).

The result is necessity of \(B\ge2\) for every \(A\), including primitive odd pairs. ✔

Two further checks:

- **Adjacent-index identity.** \(cF_{a,b}(k)-bF_{c,d}(k+1)=\Delta D_k\) holds, and the bound \(\log_2((4k+4)HH')\) needs \(b,c\) odd. If \(\Delta=0\), then \(\gcd(u,c)=\gcd(d,c)=1\) forces \((a,b)=\pm(u,c)\). ✔
- **Index-density count.** For \(M\ge\lceil\log_2K\rceil+5\), each root class has period at least \(2^{M-4}\ge2K\). ✔

### 5. Ternary successor laws (§4)

- **Coordinates.** From the lattice, \(a=-\sigma(qE_{k-1}-pD_{k-1})\) and \(b=-\sigma(pD_k-qE_k)\). So \(a\equiv b\equiv p+q\pmod 2\). Same parity holds, and the coordinates are odd for \(q=2\cdot3^n\). ✔
- **Sign congruence.** \(2q\cdot\sigma a/u\equiv1+\sigma ab\pmod 8\). This gives \(\sigma ab\equiv1\pmod 4\) for \(q=3^n\) and \(\sigma ab\equiv3\pmod 8\) for \(q=2\cdot3^n\). Even–even coordinates give magnitudes \(2|a'b'|\ge4\), using the Kernel-verified `euler_smooth23_floor_five_halves`. The negative floor for \(q=3^n\) is therefore \(7/2\). ✔
- **Twos: \(H\le n-2\).** With \(H=n-1\), \(q=3^n\) rounds up with scaled error \(<3^{n-H}=3<7/2\). ✔
- **Zeros: \(21\).** The scaled error is \(3t\in[1,3)\). The only admissible limit is \(+5/2\), with odd coordinates and \(5\equiv1\pmod 4\). So \(t\to5/6=0.2111\ldots_3\), which lies inside \([7/9,8/9)\). ✔
- **Ones: \(02\) or \(22\).** \(x_n=\tfrac12+3^{-H}(t-\tfrac12)\) and the scaled error is \(4\cdot3^{n-H}(t-\tfrac12)=12(t-\tfrac12)\). The doubled values \(\equiv3\pmod 8\) with \(5\le|v|\le12\) are exactly \(-5\) and \(11\). So \(t\in\{7/24,23/24\}\), inside \([2/9,1/3)\) and \([8/9,1)\). ✔
- **Open control.** The missing-digit word gives \(\min(\|3^nx\|,\|2\cdot3^nx\|)\ge1/27\). For example, \(\tfrac12-\tfrac{13}{27}=\tfrac1{54}\). ✔

### 6. Manifest

- `closed_through_product: 277`, `enumerated_through_product: 289`, 272 branches and 351 stages all match the note and the script.
- Survivor residues, seeds (\(F_{31,-9}(-2)=32\), \(F_{7,-41}(4)=4096\)), the 73 control, the 105 control and the BA-242 examples match.
- `verifier_sha256` matches.
- Scope is correctly stated as "prepared, no Hail execution represented."
- Priority factors are the large prime factors of \(G\) at the listed anchors, as recomputed. One exception is Finding M3.

## Findings

### Critical

None.

### Major

None.

### Minor

- **M1. The ternary laws have no explicit threshold, and the note does not say so.** The checklist asked for an explicit \(N_0\). The note proves the twos, zeros and ones statements by compactness, together with a liminf floor, which is itself an "for every \(\varepsilon\), eventually" statement. The threshold is therefore ineffective. The note should say "eventually (ineffective threshold)" in §4 and in success item 6. That would keep a reader from expecting a computable \(N_0\). The same applies to the binary bound \(H\le n-8\).
- **M2. The §3 "Conditional, exact missing average" label is misapplied.** The equivalence it states is that a leading lower coefficient above 1 holds exactly when \(\liminf\frac1j\sum\ell_i>0\). That equivalence is proved outright by telescoping, so it is a **Paper proof**. The *hypothesis* (a positive average) is what is **Open**. Suggested fix: "**Paper proof** (equivalence); the positive-average hypothesis is **Open**."
- **M3. The manifest's refinement primes for \((31,-9)\) do not match its anchor list.** For \((31,-9)\), `prime_power_refinements` contains 211 and 1069. Neither divides \(G\) at any listed `anchor_indices` \([-8,-7,7,8,9,11]\). They occur at \(r=-3\) (211) and \(r=3\) (1069). Wave II would either miss the refinement or have to rediscover these anchors. Fix: add \(-3\) and \(3\) to the anchor list, or annotate each refinement with its anchor. All refinements and priority factors for \((7,-41)\) are consistent.

### Nit

- **N1. The residue-zero class relies on an extension the Lean theorem does not state.** `root_columns` scans \(k=0\) with \(D_{-1}=-1\), but the Lean even-distance theorem requires \(t>0\). The note mentions the substitution of 4096. No witness root equals 0. I checked \(v_2(D_{4096}+D_{4095})=14=2+12\), so \(R_0\equiv R_{4096}\pmod{2^{14}}\) and the scan is equivalent. A one-line comment in the script would document this.
- **N2. The BA-242 control does not use the construction it illustrates.** The script picks \(k\equiv2\pmod m\) alone, not modulo \(m\cdot\mathrm{oddpart}((m-1)!)\) as the text describes. The three examples still pass. In my tests the congruence held modulo \(p^2\) whenever \(p^2\mid k-r\), which explains this, but nothing depends on it.
- **N3. A second small solution of \((7,-41)\) goes unmentioned.** That branch also has \(F(2)=8\) (\(k=2\), \(N=3\)), besides the stated seed \(F(4)=4096\). This is harmless because \(N<14\). Listing it would complete the seed record.

## Script audit

- **AST audit.** I ran my own AST walk. It found no `ast.Div` and no `ast.Assert`. Constants are only `int`, `str`, `bool` and `None`. No `float`, `complex`, `eval`, `exec`, `random`, `time`, `Fraction` or `Decimal` names appear. The imports are `ast`, `sys`, `functools.cache`, `itertools.product`, `math.gcd`/`isqrt` and `pathlib.Path`. Every `**` has a nonnegative integer exponent, and `pow(m,-1,q)` is a modular inverse. Checks use `raise`, so `-O` cannot strip them.
- **Search-order independence.**
  - Each stage rebuilds every candidate from its declared (base, seeds, period) and filters by complete residue images, which is an order-free intersection.
  - Anchor relations come from positive CRT lifts and a direct Euclidean Jacobi evaluation.
  - The join is existential, so its result does not depend on the backtracking order.
  - `compose` is run in both record orders and must agree.
  - My re-implementation used a different composition method and also confirmed the stage tree: each class is produced once and consumed once, and the only unconsumed classes are the two survivors.

  No unrecorded search state enters the proof.

## Verification replay receipt

Windows 11 AMD64, CPython 3.13.13, repository root, 2026-12-06.

| Item | Result |
|---|---|
| `python -I -B scripts/phase54_w1_e_astra.py` | exit 0, 18.1 s |
| `python -I -B -O scripts/phase54_w1_e_astra.py` | exit 0, 16.6 s |
| stdout (both) | 353 bytes, ASCII, 6 LF, 0 CR, byte-identical (`cmp`) |
| stdout SHA-256 (both) | `785fcc1f91821042915d923a1363a23ded5b93003c69ac8766f611ce695f8131` |
| stderr SHA-256 (both) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty) |
| script SHA-256 before and after | `4b562bde7a5e6fccd4526834d9ff96b962aac95c5dcd397e9f46eb709887f8ee` |
| manifest SHA-256 | `d8f5c2f2a6ff5758b813ff2c4e25a716ffd3028421dd767d54bc61b6790444b3` |

**Independent re-implementation.** This is a reviewer scratch script, not committed. It reads only the `WITNESSES` literal, via `ast.literal_eval`. It shares none of the W1-E code: it uses single-step images, Euler-criterion Legendre symbols with explicit reciprocity and supplementary laws, a brute-force product join and a produce/consume tree check. Results:

- Roster: 272, an exact match.
- Root failures: 0.
- Stages replayed: 351.
- Survivors: \((31,-9,0,1382)\mapsto\{(110880,5)\}\) and \((7,-41,0,3076)\mapsto\{(110880,12)\}\), identical to the script.
- The 105 projection, streamed separately in 31 s: \(\{2,28584002\}\), and the period closes.

**Finite measurements only.** These do not bear on the asymptotic claims. For \(20\le n<3000\), the binary maximum of \(H-n\) is \(-17\). For \(10\le n<4000\), the ternary maxima of \(H-n\) are \(-12\), \(-9\) and \(-9\) for the digits 0, 1 and 2. No extremal runs occur in this range.

**Not performed.** Per my brief, I ran no Hail run, no `lake build` and no Lean checking. Lean inputs were checked only by reading the statements of `pade_ratio_distance_two_even`, `pade_ratio_distance_two_odd`, `euler_dyadic_floor_nine_halves` and `euler_smooth23_floor_five_halves`.

## Evidence labels

| Item | Label | Review |
|---|---|---|
| Product-73 uniqueness, survivor list, floors \(279/2\), \(287/2\), \(295/2\), \(297/2\) | Paper proof + Finite certificate | Labels correct. Reciprocity is correctly marked External input. |
| 9/2 floor, ratio distance, 5/2 smooth floor | Kernel-verified | Correct. |
| Infinitude of either surviving branch | Open | Correct. |
| Ternary successors, \(B\ge2\), adjacent and density bounds | Paper proof | Correct, apart from M1. |
| §3 average equivalence | marked Conditional | Should read Paper proof, with the hypothesis Open (M2). |

No benchmark status change is warranted by this review. The cross-provider AI review recorded here is **not** independent human peer review.

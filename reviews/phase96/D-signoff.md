# Phase 96 · Package D · Pass 2 sign-off

**PASS · 0 Blockers / 0 Majors / 0 Minors.** The smoothing-cost claim for the two Fejér majorants is proved as written under the stated near-minimizer and mean hypotheses. The ceiling diagnostic now checks the stated endpoint. Both outstanding findings in the Pass 1 recheck close.

Codex GPT-6.3 Astra independently reviewed the Gemini Carbon repair at clean HEAD `371a7b07b491bb5654ac6db9536cce97d4fd46ff` (Saturation tree `0924cc6413b60db3bd8cf90748859a501b240cd3`). D and V refer to the note and verifier at that revision. Cross-model review is not independent human peer review. Finite certificates cover only the tested inputs.

## M2 closed · Paper proof · D315–318, D381, D546

The Fejér kernel has only finitely many zeros. Integrating over either the enlarged arc or its complement gives positive mass, so $0<f<1$. Only the comparison vector has zero entries. Selecting any $k_0$ hits gives success probability at least $(1-\eta_1)^{k_0}$ for all selected coins together. For the lowered threshold, the first failing count of failures is $\lfloor2\eta_1k_0\rfloor+1>2\eta_1k_0$, giving failure probability strictly below $1/2$ by Markov. Both arguments include exactly $k_0$ hits and all hits. Product integration gives the binomial mean with parameter $r=p+2v$. The alternating sum over successful subsets at full support has magnitude $\binom{M-1}{k-1}$, confirming both top layers after multiplication by the respective scale factors.

**Away from the minimizer.** At $p=1/8$, $v=1/1024$, $K+1=2^{19}$, I get $\eta_1=1/1024$, $r=65/512$ and limiting thresholds $5/8$ and $2555/4096$. Including the rescaling penalty, I checked the following comparisons by exact rational arithmetic in threshold order.

~~~math
(1023/208)^{25}(64/149)^{15}>2^{36},
\qquad
(511/104)^{12775}(1541/3576)^{7705}>2^{18432}.
~~~

Taking logs and dividing by 40 and 20,480 gives $0.6786992204\ldots$ and $0.6763357565\ldots$. Both exceed $0.9\log 2$, which exceeds $I(1/2)$ already by testing $p=1/4$ and using $3^5<2^9$. The strict margins persist for small fixed slack. Rounding and the factor two vanish in the large-$M$ rate. Thus Chernoff suffices with constant degree in this example.

**Near the minimizer.** Fix smoothing per slack, take $p=p_*+O(\eta)$ and use Theorem 1.3(2)'s $d$ and $\rho$. The atom at $j$ under parameter $j/M$ is a mode and has mass at least $1/(M+1)$. Changing parameter to $r$ multiplies it by $\exp(-M D(j/M\Vert r))$. For limiting threshold $x\le r$, choosing $j=\max(k,\lceil Mr\rceil)$ gives rate zero, including equality. Otherwise $j=k$ shows that the respective eventual mean bounds require

~~~math
D(q\Vert r)+q\log(1-\eta_1)\ge\rho,
\qquad D((1-2\eta_1)q\Vert r)\ge\rho.
~~~

Stationarity in $p$ gives $D(q\Vert p)-\rho=\eta/8+O(\eta^2)$. For $r<x$, the derivatives in $r$ and $x$ are $(r-x)/(r(1-r))<0$ and $\log(x(1-r)/(r(1-x)))>0$. The losses from increasing $r$ and lowering $x$ cannot cancel. Any fixed displacement would consume a positive limiting margin by strict monotonicity. Near the limiting pair the derivatives stay bounded away from zero, and rescaling alone costs at least $q\eta_1$. Thus either construction loses at least a constant times $v+\eta_1$, forcing both terms to be $O(\eta)$ and $K+1=(2v\eta_1)^{-1}=\Omega(\eta^{-2})$.

The Fejér tail estimate in GF-674 Lemma 3 and the interior sine sum in GF-689 Proposition 3.5(1) apply. On the first half of the spectrum the weights exceed $1/2$ and the squared-sine harmonic sum is $\tfrac12\log K+O(1)$. The harmonic upper bound gives $\Theta(\log K)$. This yields $\Omega(\log(1/\eta))$ and, with a polynomial degree budget, $\Theta(\log(1/\eta))$. At $p=p_*$, $v=\eta^2$ and $K=\lceil e^{1/\eta}\rceil$ cost only $O(\eta^2)$ in rate while the norm grows as $\Theta(1/\eta)$. Both summaries preserve the restrictions.

## Minor closed · Finite certificate · V809–822

At $M=760$, $p_+=1/2$, $\delta_1=1/20$, the index interval is $[342,418]$. The ceiling step is $\lceil38/20\rceil=2$, so the last node is $342+20\cdot2=382$. The comment and executable comparison agree.

Each of six Python 3.13.13 runs used a fresh external directory containing only the two inputs. Both original files matched their Git blobs. The verifier had 60,210 bytes and SHA-256 `00b07847634fae1eecfdd50b7bc254fef4c188b1559e37654719dc00e4142284`. Directory contents were unchanged by each execution.

~~~sh
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

Both clean runs exited 0 with empty stderr and 21 internal rejections. Stdout exactly matched the unchanged reference, 815 bytes, LF only, zero CR bytes, SHA-256 `8ffa47631f7c36f90fe3d3d077d33a171bbaa5842b058b1daec88618c3205f80`.

In separate scratch copies I lowered the executable cap from 418 to 381 and, independently, changed the normal step from 2 to 1. In both modes the first mutation raised the M3 span error and the second passed the span check but raised the Lagrange floor-step factor-of-two error. All four exited 1 with empty stdout and the targeted ValueError on stderr.

## Regression checks

The note through §2 is byte-identical to the recheck base `217b96d34d31684f550a513c7fd88ff8462a5296`. Independently convolving the triangular coefficients recovered degrees 254 and 1022, mean $77442867631060319/80294198096097280>241/250$ and star excess $1000431/2000000>1/2$. The shell comparison at 16,000 retains $8479^2>71790130$. Proposition 2.1's global $c=1$ singular witness and all four almost-sure liminf bounds $\le0.532<I(1/2)$ stand.

**Expanded BaseRange retains zero release holds.** The recorded Fourier dependencies, R1–R7, Critical sign-off, Figure 14 generator and both SVGs are unchanged. Both descriptions retain the universal quantifier at $\beta=1/2$. This carries forward the recorded editorial clearance. Separate manuscript and PDF deliveries were outside this review.

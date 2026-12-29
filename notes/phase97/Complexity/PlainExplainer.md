# Finding Clumped Bases and P versus NP: A One-Page Guide

**Status.** The computational reductions below are proved unconditionally on paper (with the permutation scheduler machine-checked in Lean 4). Whether they yield a separation between $\mathrm{P}$ and $\mathrm{NP}$ remains **open**: the conditional bridge requires statistical and resistance properties of a single fast-computable real number that have not been proved for any named constant.

## 1. A Concrete Picture at Horizon $N = 100$

Fix a real number $x$ whose binary digits can be computed quickly—for example $\sqrt{2}$ or $\pi$, where $p$ bits take time polynomial in $p$. Fix observation length $N = 100$ and consider every integer base $b$ from $2$ up to $2^{100} \approx 1.27 \times 10^{30}$ (a $101$-bit integer). For a chosen base $b$, place the $100$ fractional parts

$$
\{x\},\ \{bx\},\ \{b^2 x\},\ \dots,\ \{b^{99} x\}
$$

around the unit circle $[0, 1)$. A base **bunches above $1/2$** (instantaneous extreme discrepancy $> 1/2$) if some arc of the circle captures strictly more than its length share of those $100$ points by over $50$ percentage points—for instance, an arc of length $1/4$ holding at least $76$ of the $100$ points. For a random real number, bases below $2^{100}$ that bunch above $1/2$ exist in abundance, because the natural entropy threshold $\tfrac{1}{2}\ln 3 \approx 0.549$ sits strictly below $\ln 2 \approx 0.693$.

## 2. What Is Computable vs. What Can Be Checked Quickly

* **What is computable (unlimited time):** Computing $x$ to $N(N - 1) + 5 = 9{,}905$ binary digits at $N = 100$ is routine. Testing every base $2 \le b \le 2^{100}$ one by one is also completely computable in finite time: an unclocked machine always halts with every bunching base. Exhaustive scan over $2^{100}$ bases is simply far too slow for a polynomial-time clock in $N$.
* **What can be checked quickly (the $\mathrm{NP}$ side):** Suppose someone hands us **one** $101$-bit candidate base $b \le 2^{100}$. We do not scan $2^{100}$ bases. We compute $x$ once to $9{,}905$ bits, form the $100$ approximate fractional parts, sort those $100$ rationals, and check whether their circular bunching score strictly exceeds $3/8$ ($37.5\%$). Because $9{,}905$ bits keep every point within $1/32$ of its true position on the circle, the bunching score moves by at most $1/16$:
  * every true $> 1/2$ bunching base scores above $7/16 > 3/8$ and is **accepted**;
  * every accepted base genuinely bunches above $3/8 - 1/16 = 5/16 > 1/4$.

  No delicate avoidance of grid lines or rational multiples is needed. When the horizon is written in unary ($1^N$, length $N$), checking a proposed base takes deterministic time polynomial in $N$.

## 3. What Might Be Hard to Find—and the Conditional Arrows

Checking one proposed base quickly does not tell an algorithm *which* $101$-bit prefix leads to a winner. Ask the yes/no prefix question: *"On $1^N$, does some accepted $(N + 1)$-bit base begin with binary prefix $z$?"* Because a winning completion can be guessed and checked in time polynomial in $N$, this prefix language lies in $\mathrm{NP}$.

* **If $\mathrm{P} = \mathrm{NP}$ (fast verification implies fast search):** One polynomial-time algorithm answers the prefix question directly. At horizon $N$, $1$ nonemptiness query plus $N + 1$ bit-extension queries ($102$ queries at $N = 100$) pin down the smallest accepted base in time polynomial in $N$. Phase 96's stateless permutation compiler (`GF-697` §4) weaves those answers into **one** fast, reversible ordering of all bases (polynomial time in the binary bit-length of the trial index, inverse at most $2(b - 1)$) that hits $> 1/4$ bunching within $2^{\lceil\sqrt{N}\rceil} N^{O(1)}$ trials on every horizon where a $> 1/2$ base exists.
* **Contrapositive sufficient condition for $\mathrm{P} \ne \mathrm{NP}$:** If a single polynomial-time approximable real $x$ (1) has at least one $> 1/2$ bunching base in $[2, 2^N]$ for infinitely many $N$, and (2) forces the first $> 1/4$ bunching trial under **every** fast reversible base ordering to grow at least exponentially ($J \ge e^{c N}$ with $c > 0$), then $\mathrm{P} \ne \mathrm{NP}$.

## 4. What Remains Unknown and What Does Not Follow

* **Why P vs. NP remains open here:** Lebesgue-typical numbers satisfy both (1) and (2), and slow diagonal constructions can build computable numbers resisting fast orders, but no fast-computable number ($\sqrt{2}, \pi, e, \ln 2$, or any synthetic polynomial-time real) has been proved to satisfy (2). Conversely, no general polynomial-time base finder without $\mathrm{P} = \mathrm{NP}$ is known.
* **No reverse arrow from $\mathrm{P} \ne \mathrm{NP}$:** Even if $\mathrm{P} \ne \mathrm{NP}$, specific constants could still admit fast arithmetic shortcuts that find clumped bases without solving general $\mathrm{NP}$ problems.
* **$\mathrm{P} \ne \mathrm{NP}$ does not mean "exponential time forever":** A problem outside $\mathrm{P}$ need only exceed every fixed polynomial $N^c$. An algorithm could still solve infinitely many easy horizons instantly (such as $b = 2$ on planted horizons $N = 4^k$ while harder horizons push the upper rate above zero), or run in intermediate subexponential time such as $N^{\log_2 N}$ ($10^{30}$ steps at $N = 1{,}000$, versus $2^{1000} \approx 10^{301}$ for brute force).
* **Advice, randomness, and fixed-base normality are separate:** A precomputed $(N + 1)$-bit hint per length $N$ solves the unary search trivially without giving a uniform algorithm; unverified randomized guesses do not compile into one deterministic reversible order; and finding a changing bad base $b_N$ at finite $N$ says nothing about whether $x$ is normal in a fixed base like base $10$.

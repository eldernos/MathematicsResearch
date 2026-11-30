# What two frontiers can certify together

## Finite common information

Sample a start from one finite set. Write $D$ for its true word, $A,B$ for the words from two frontiers of the same value, and $Z$ for any common clock mark. All entropy and information below use this same empirical distribution. The finite bounds are

~~~math
\begin{aligned}
H(D\mid Z)-H(D\mid A,Z)-H(D\mid B,Z)
&\le I(A;B\mid Z),\\
I(A;B\mid Z)&\le H(D\mid Z)+\min(H(A\mid D,Z),H(B\mid D,Z)).
\end{aligned}
~~~

For the lower bound expand

~~~math
I(A;B\mid Z)=H(D\mid Z)-H(D\mid A,Z)-H(D\mid B,Z)
 +H(D\mid A,B,Z)+I(A;B\mid D,Z).
~~~

For the upper bound, adjoining $D$ to either argument can only increase mutual information. For instance $I(A;B\mid Z)\le I(D;B\mid Z)+I(A;B\mid D,Z)\le H(D\mid Z)+H(A\mid D,Z)$. Also
$H(D\mid Z)-H(D\mid A,B,Z)\le H(A,B\mid Z)\le H(D\mid Z)+H(A\mid D,Z)+H(B\mid D,Z)$.
These are written finite identities from the Shannon chain rule. Conditioning on a known clock costs no clock entropy in these comparisons.

If at all but a fraction $\epsilon$ of starts the possible output words per input and mark lie in a list of size $K$, and there are at most $J$ outputs on any exceptional row, the corresponding conditional entropy is at most $H_2(\epsilon)+(1-\epsilon)\log K+\epsilon\log J$. First reveal the good/bad bit, then count each support inside its own row. Conditioning on $Z$ or on other already revealed observations can reduce this bound, provided the lists are defined for the same conditional inputs. For two output histories, lists of sizes $K_A,K_B$ multiply on the common good set, and its exceptional mass is at most the sum of the two individual exceptional masses. This does not use independence. The directed finite Shannon inequality was already formalized in GF-95–96. [Finite Shannon transfer](../../NormalityChecker/InnovationInformation.lean)

Thus if each history decodes and is decoded by the true word with conditional entropy loss $o(L)$, then each single-history entropy, the joint entropy, and the mutual information are all $H(D\mid Z)+o(L)$ in the ordered limits. This holds for unmarked words with $Z$ constant. For clocks varying with length, one can remove the mark at an extra cost at most $H(Z)$ for each conditional entropy when $H(Z)=o(L)$, but sublinear mark entropy alone supplies no arithmetic estimate. Case–Lutz already characterize lower and upper finite-state mutual dimensions for aligned block statistics. The comparison here controls empirical histories directly, including exceptional correction windows. It does not require a fixed transducer or an identification of the history pair's overlapping mutual information with an aligned finite-state mutual dimension. [Case–Lutz, Theorem 4.11](https://arxiv.org/html/2109.14574v1#S4)

For one-way decoding from the pair only, the lower bound on $H(A,B\mid Z)$ still applies. It is sharp even when the two histories have zero mutual information. Let $D$ consist of $2m$ independent fair bits and each observation retain a different half. Joint reconstruction is exact, each observation loses $m\log2$, and their mutual information is zero. In contrast, observe $D$ twice, with the second reading a bijective relabeling. The second history contributes no new entropy or decoding power. Distinct calibrated histories can still supply separate arithmetic constraints. The marked `010` lower-frequency law in GF-100 needs both clock-labelled inputs and retains a sharp $1/16$ all-prefix bound that either input alone fails to force. This is an actual improvement in what the joint hypotheses imply. No independence of the two rational approximants follows from the theorem. [Marked controls and sharp bound](../phase31/marked-coupling.md)

## Sharp two-letter collision certificate

Use $1$ to denote a nonneutral site of a binary innovation label. Let $p$ be the ordinary lower limiting frequency of $1$, and let $q$ upper bound the upper limiting collision probability of the two-letter label words at ordinary starts. For a stationary empirical limit along a subsequence realizing $p$, the four probabilities have the form

~~~math
(1-2p+u, p-u, p-u, u).
~~~

Indeed the left and right marginals differ by only one endpoint in finite samples. For a finite law replace the two off-diagonal probabilities by their average, which is a law with the pooled one-marginal and no larger collision sum. When the sample consists of $N$ consecutive starts, the pooled marginal differs from the ordinary one-marginal by at most $1/(2N)$. For $0\le p\le1/2$, minimize the sum of squares over $0\le u\le p$. Its minimizer is $u=\max(0,p-1/4)$. The two resulting curves are $1-4p+6p^2$ for $p\le1/4$ and $1/4+2(p-1/2)^2$ for $p\ge1/4$. Hence

~~~math
p\ge
\begin{cases}
(2-\sqrt{6q-2})/6,&3/8\le q\le1,\\
1/2-\sqrt{(q-1/4)/2},&1/4\le q\le3/8.
\end{cases}
~~~

If $p>1/2$ the lower bound already holds. A collision probability below $1/4$ is impossible. Both lower curves are sharp among stationary binary laws. The minimizing table is realized by the stationary Markov chain with those two-letter probabilities, using the deterministic all-zero law at $p=0$. At boundary tables with a missing pair the valid zero conditional entries require no extra symbol. The quadratic lower bounds and off-diagonal symmetrization are kernel-verified. [Finite quadratic inequalities](../../NormalityChecker/InnovationInformation.lean)

GF-99's arbitrary fixed-length atom bound ignores the two-letter endpoint balance. For example $q\le3/8$ already gives $p\ge1/4$ from the sharp stationary bound. The arbitrary-word atom bound in GF-99 gives only $(3-\sqrt{3/2})/8$ at length two. In the offset-two Taylor clock for $\ln2$, the neutral symbol is raw $1$ and the two nonneutral symbols $0,2$ both have binary residue $0$, so this certificate applies by complementing the residue bit. If its arithmetic premise holds, GF-88 bounds true binary discrepancy by the resulting nonneutral frequency. A bound $q<1$ for the actual Taylor path remains open. The finite rational certificate computes the pair law from the prescribed Taylor recurrence, distinguishes its two marginals, and records exact counts. It supplies no asymptotic bound on $q$. [GF-99](../phase31/log-two-arithmetic.md#6-what-collisions-of-binary-words-would-buy) · [Exact computation](../../scripts/phase32_certificates.py)

For larger $L$, a finite generalization uses the cost $c(v)$ equal to the number of nonneutral positions of the word $v$. For every real $t\ge0$,

~~~math
\mathbb E c(V)\ge
t-\sqrt{Q_L\sum_v(t-c(v))_+^2}.
~~~

This follows by $t-c\le(t-c)_+$ and Cauchy–Schwarz. On a stationary law $\mathbb E c=Lp$. On a finite prefix, replacing the pooled marginal by the ordinary prefix marginal uses the normalized endpoint loss from GF-95. Taking $t=1$ gives the neutral atom test and other $t$ exploit more of the cost distribution. Sharp optimization for $L>2$ requires the longer stationarity constraints linking adjacent words.

# The Taylor–atanh clocks allow zero disagreements at positive entropy

GF-100 identifies the marked limiting comparison for the original Taylor and atanh approximations to $\ln2$. At a fixed dyadic clock coordinate $1<u<2$, set $a=1/u$, $\rho=1/\log_2 9$, and $H(z)=9^{z-1}$ for $0\le z<1$. A marked comparison has the circle phase $y$ of the completed value, the atanh mark $z$, and updates $(z,y)$ to $(z+\rho,2y)\pmod1$. The two integer floors disagree precisely when $y$ lies between the smaller of $a,H(z)$ inclusive and the larger exclusive. The update only describes one limiting clock slice. [Actual clock laws and their arithmetic scope](../phase31/marked-coupling.md#the-natural-pair-has-two-clocks)

## A stationary positive-entropy control

For each fixed $1/2<a<1$ there is an invariant joining of this rotation with a binary digit law of positive entropy rate, for which the displayed comparison has disagreement probability zero. Thus a positive entropy lower bound alone would not force disagreements from the two natural clock laws and the invariant-joining constraint.

Choose $\sigma$ with $0<2\sigma<\rho$ and fix the mark window $J=[1-\rho+\sigma,1-\sigma]$. Choose an integer $M$ sufficiently large that $2^{-M}$ is smaller than all of $a-1/2$, $(9^\sigma-1)/8$, and $1/9-1/16$. Take $z$ uniform and $U$ uniform modulo $M$, independently. At a digit position $t\in\mathbb Z$, permit a one only when $t\equiv U\pmod M$ and $z_t=\{z+t\rho\}\in J$. At each permitted position independently, use a fair binary digit. At every other position put zero. Shifting the sequence updates the uniform pair to $(z+\rho,U-1)$ and shifts the independent noise, so the coupling is invariant. Conditioning on $(z,U)$ shows the length-$L$ block entropy is at least $L|J|\log 2/M$ after averaging. The marginal entropy rate is therefore positive.

At a time $n$, let $n+j$ be the first subsequent one, if there is one, permitting $j=0$. Its associated phase obeys $2^{-j-1}\le y_n\le 2^{-j-1}+2^{-M}$. For $j\ge3$, $y_n<1/9$, below both thresholds. For $j=0,1,2$, the mark at the one belongs to $J$. There is no rotation wrap in going back $j$ steps, since $1-3\rho>0$. Hence $z_n\ge1-(j+1)\rho+\sigma$, and $H(z_n)\ge 2^{-j-1}9^\sigma>y_n$. Also $y_n<a$. If there is no subsequent one, $y_n=0$ works. Both comparisons are strict. The control keeps the true doubling update and the actual rotation rate. Its initial state is a synthetic choice and makes no claim about the true $\ln2$ orbit.

## An entropy ceiling for low disagreement probability

Let an arbitrary invariant joining have uniform rotation marginal and canonical binary digits. Let $e$ be its disagreement probability and take the mark event $J_0=\{H(z)\le1/4\}$ of measure $q=1-2\rho>0$. At a marked time every `01` pair forces a disagreement, since its phase is in $[1/4,1/2)$. If $e\le q/4$, its marginal binary entropy rate $h$ therefore satisfies

~~~math
h\le \log 2-
\frac q2\left[\log4-H_2(e/q)-(1-e/q)\log3\right].
~~~

To prove it, partition a length-$2L$ digit word into aligned pairs and reveal the corresponding $L$ indicators of the mark event. As a function of one rotation phase their joint pattern has at most $2L+1$ possible values up to a null set, by the endpoints of the rotated interval. The cost of revealing it is at most $\log(2L+1)$. Conditional subadditivity gives a sum of pair entropies, and removing all marks except each pair's own can only increase them. An unmarked pair costs at most $\log 4$. A marked pair with `01` probability $p$ costs at most $H_2(p)+(1-p)\log3$, by splitting out that single label. Stationarity gives $p\le e/q$. The right-hand side is increasing on $0\le p\le1/4$. Divide by $2L$ and let $L\to\infty$ to get the inequality.

At $e=0$ this gives an explicit strict entropy ceiling below $\log2$. The first construction shows that this ceiling cannot be replaced by zero using the abstract clock law. A high-entropy input for the actual completed orbit would force disagreement, while mere positivity of the entropy rate leaves a genuine obstruction. Neither sufficient arithmetic entropy input is established for $\ln2$. The finite entropy estimate is a consequence of conditioning and word counting in the precise rotation joining, without an independence hypothesis.

# A set of positive dimension for each prescribed pattern

**Paper proof using the external complete Kloosterman bound in [§§3–5](proof.md).** The separated-window obstruction in §7 is robust even after the trits on all selected blocks are fixed. In fact there is a compact set of possible real numbers of Hausdorff dimension at least **0.197** for each such prescription. The parameters below refer to a strengthened construction and leave the original existence proof intact.

Fix the same modulus 6 and indices $k$ with successive ratios between 18 and 19. Use the good indices from §5 for $\alpha=.05,\ \beta=.20,\ \delta=.19,\ \gamma=0$. The two left sides are $.49<1/2$ and $.79<1$. The exceptional set for the dual estimate is independent of the words. At each stage write $q=Q_k$, $D=\lfloor .19\log_3 q\rfloor$, $L=\lfloor .20\log_3 q\rfloor$. Prescribe all $L$ later trits of $2y$ at the cut of §7 in advance, independently at every stage. The first $D$ trits will be used for positioning. The initial open interval can encode any of the finite strict initial tests in §7.

For every complete early cylinder of $y$, of length $h=3^{-D}/2$, the weighted count of §5 has size $q^{.90+o(1)}$. Indeed the first interval has $q^{.90+o(1)}$ entries and the zero-frequency multiplier is $\varphi(q)/q$ up to a relative error tending to zero. The nonzero-frequency contribution is at most $q^{.89+o(1)}$. Each product of the two normalized bump functions is at most $O(3^{D+L})$. Consequently there are at least $q^{.51-o(1)}$ centers in that early cylinder. These bounds are uniform over cylinders. The centers are distinct because $p\bmod q$ determines $r$ and the early lift is unique. Distinct numerators in the same congruence class differ by at least six. The approximation error $O(1/(kq^2))$ then gives center separation at least $5/q$ eventually. We use this weaker bound to allow the signed displacements of the centers from the rationals.

Place closed intervals of radius $q^{-9/4}$ about the centers. This is smaller than the signed-error slack $q^{-11/5+o(1)}$ and than both trit margins in §7. Every child interval therefore satisfies all its stage's constraints. Every parent at the previous denominator $q_-$ has radius $R=q_-^{-9/4}$, with $\log q/\log q_-\in[18-o(1),19+o(1)]$ from $\log Q_k=k\log k+O(k)$. Inside each parent take the same number of complete alternating grid cells, comparable to $R/h$, at least $q^{.065-o(1)}$. In each cell take the same number of centers, at least $q^{.51-o(1)}$, using the minimum count over the finite set of selected cells. Start sufficiently late that each stage branches. This defines nested compact sets with uniform mass splitting. A probability with these cylinder masses is obtained by choosing one child uniformly at every step and taking the unique point in the nested intervals.

Let $B$ be an interval of length $s$ between the current radius and the previous radius. Up to a constant it meets only one parent, by the preceding separation. A parent has mass at most $q_-^{-.575+o(1)}$, and the two preceding branch counts together give the sharper bound

$$
\mu(\mathrm{parent})\le q^{-.575(1/19+1/19^2)+o(1)}.
$$

For $h\le s\le R$, the interval meets $O(s/h)$ cells. Its mass is at most $O(\mu(\mathrm{parent})s/R)$, which is $O(s^{.197})$ since $.575/2.25>.197$. For $q^{-9/4}\le s<h$ it meets at most a constant number of cells and $O(1+sq)$ child intervals. With $c=.065+.575(1/19+1/19^2)>.0968$ we get

$$
\mu(B)\le q^{o(1)}\min(q^{-c},(1+sq)q^{-c-.51}).
$$

Writing $s=q^{-u}$, it suffices to check the endpoints and corners $u=.19,.49,1,2.25$ of the piecewise linear exponent. The tightest comparison is $c>.197\cdot .49$. At $u=2.25$ we have $c+.51>.197\cdot 2.25$. The strict margins absorb all uniform $o(1)$ terms. Summing the mass estimate over any interval cover proves the dimension bound. Removing the single point $e$ leaves the bound unchanged.

This strengthens the lower example for the logarithmic anchor count. It neither places the actual $e$ in this construction nor forces an omitted digit on a whole infinite tail. The free digits between the blocks are essential. The coordinator proposed the dimension argument and Sonnet audited it. This version uses two preceding branch counts and the conservative separation $5/q$ to avoid dependence on sharper numerical approximations.

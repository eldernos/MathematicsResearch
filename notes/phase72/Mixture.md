# Measuring variation after one displacement

**Kernel-verified finite inequalities** in [Phase72Mixture](../../NormalityChecker/Phase72Mixture.lean). Let $P,J,R$ be probability laws on a finite additive group, $U$ its uniform law, and write $\|f\|$ for half the sum of absolute values. Convolution by $J$ averages translates. It fixes $U$ and contracts this norm by the triangle inequality and permutation of the summands.

Take weights $p_0,p_1,p_2\ge0$ summing to one. Let $Q=P*J$, $M=p_0P+p_1 Q+p_2 Q*R$, $E=p_0(P-U)+p_1(Q-U)$. Then
$$
 \big|\|M-U\|-\|E\|\big|\le p_2\|Q-U\|.
$$
Subtract $E$ and use contraction on the remaining term. The two directions are `tv_mixture_le` and `partial_le_tv_mixture_add`. The event lower bound keeps the first two uncentered masses on any test set and subtracts its uniform mass. The upper bound `tv_mixture_le_submass` also handles retaining a certified submeasure of the first displacement. Its missing part costs at most its mass times the variation of $P$.

For a cyclic grid, constant-height runs can be summed by their lengths. The declarations `gridNorm_segments` and `gridNorm_positive` express this accounting and the positive-part identity at zero mean. Equal shifts count with multiplicity. The construction of a particular grid from a continuous circle measure and the Poisson splitting argument in the [word comparison](Crossing.md) are paper deductions. The Lean module does not evaluate the numerical certificate or assume an arithmetic transfer.

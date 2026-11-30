# Finite bounds for heterogeneous lists

**Kernel-verified.** Fix a mark of positive mass and write its conditional joint law
as two nonnegative tables *g* and *e* for the good and exceptional mass. For each
selected true row *r*, suppose its good mass is supported on at most *k*(*r*)
arithmetic columns. Let *K* be the sum of these capacities over the selected
rows, *a* the full arithmetic marginal, and *ε* the total exceptional mass.
The mass of the selected rows is at most

```math
\epsilon + \min\left(1-\epsilon, A(K)\right),
```

where *A*(*K*) is the maximum sum of *a* over a subset of at most *K* columns.
The union of the good lists for the selected rows has at most *K* columns, so
their good mass is at most *A*(*K*). It is also at most the total good mass
1 − *ε*. The more general Lean theorem uses the exceptional mass within the
selected rows and works for any common normalization of the tables.
[Lean statements](../../NormalityChecker/MarkedListCapacity.lean)

**Paper proof.** Section E3, “An exact envelope for heterogeneous lists,” in
`notes/phase34/information-transfer.md` at commit
`3fdaef72f7a9cd7597258baa368968cf89a0728c` expresses the column envelope as a
decreasing prefix sum. It gives the simultaneous attainment construction and
the resulting majorization and collision conclusions.

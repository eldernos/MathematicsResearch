# Kernel-verified affine word certificates

Fix an integer base *b* ≥ 2 and an affine relation *qy* = *px* + *t*, with *p* an integer and *q* a positive integer. Suppose *P* rational phases cover the fractional parts of *b*ⁿ*t* for all shifts *n*. For a rational *t*, its denominator grid always gives such a cover, including when the denominator shares a factor with the base. One can also supply a smaller table of attained phases with a proof of coverage. [Lean phase coverage](../../NormalityChecker/Phase35AffineCertificate.lean)

For each phase *c* and each branch 0 ≤ *j* < *q*, a row supplies a nonnegative delay *h* and an integer turn *z*. The certificate checks that *h* + *k* ≤ *L* and that the affine map

```math
u \mapsto b^h\frac{pu+c+j}{q}-z
```

sends both endpoints of the closed length-*L* source cell of index *v* into the interior of the length-*k* target cell of index *w*. Both comparisons use exact rational arithmetic. Between the two endpoints the map is monotone or antitone, so the same conclusion holds throughout the source cell. The canonical source word is read using the half-open cell, including its left endpoint. [Lean endpoint soundness](../../NormalityChecker/Phase35AffineCertificate.lean)

Let *C*(*L*, *v*; *x*, *N*, *H*) count complete occurrences of the source word in digit positions *N* + 1 through *N* + *H*. Each such occurrence at shift *n* has a phase and division branch supplied by the affine relation. Its row gives a target occurrence at shift *n* + *h*, and the length check makes that occurrence complete in the same window. The target shift and row determine *n*, which gives

```math
C(L,v;x,N,H) \le Pq\, C(k,w;y,N,H).
```

For *y* = *x*/3 in base two, the length-17 source word of index 8968 forces `001`. Lean checks the three rows with delays 3, 8, and 13 and turns 0, 91, and 5648. The resulting inequality holds for every real *x* and every window with charge at most three. [Lean count transfer and worked certificate](../../NormalityChecker/Phase35AffineCertificate.lean)

The general construction of a certificate for each nonzero rational slope and target word, and the resulting asymptotic frequency equivalence, are established in the paper proof. [Affine-transfer proof](affine-transfer.md)

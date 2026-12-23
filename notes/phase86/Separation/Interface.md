# Phase 86 C · Separation interface

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. Freeze the **zero-background LS-44** algorithm of
[Efficient §§1–3](../../phase85/Efficient/README.md), including its template enumeration, minimizer and ties. Index odd positive slots by their actual integer $m$. Put
$W_i=\sum_{\lambda(m)=i}2/(m3^m)$ and $L=\ln 2=\sum_i W_i$.

Target a precision exponent $B(d,D,H,I)$ for nonzero integer polynomials
in $d$ distinct leaves, labels in $[0,I]$, total degree at most $D$,
maximum absolute coefficient at most $H\ge1$. Choose any labels **after**
selection. Use unit columns and spare zero column $I+1$, including when a
leaf has label zero. Test the polynomial template with denominator one,
cutoff one, frequency one and base two. Starts are $0\le n<M$.
Use [Efficient §§5–6](../../phase85/Efficient/README.md) for the full average
after bounding one directional derivative at the preceding degree.
The coefficient extension uses a formal variable for $L$ with its own
separation cost. The all-label row gives $L$ and no derivative gap.

The proposed output is an a priori precision budget, separate from
the [LS-49](../../phase85/Field/README.md) symbolic decisions and from
searching enclosures until they exclude zero. No identity with a new
selector is assumed. A finite rational translation requires substitution
and denominator clearing before applying any bound. No result is claimed
in this interface.

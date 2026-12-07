# Phase 55 Wave I Hail search

1. **Desired theorem and targets.** Strengthen the quadratic convolution threshold β₂. Test the open Euler branches \(D_k+13D_{k-1}=2\cdot3^n\) and \(7D_k-41D_{k-1}=2^N\) on their inherited index and exponent classes.
2. **Previous best result.** Phase 54 obtained β₂ > 117/100 by a paper proof with an exact 406-row certificate. Its Euler analysis leaves the signed ternary leaf \(k\equiv3\pmod{1728}\) and the late dyadic leaf \(k\equiv3076\pmod{4096}\), \(N\equiv12\pmod{591988320}\). [Quadratic proof](../phase54/w2-ex-q-conv-astra.md) · [Euler input](../phase54/manifests/euler-w2-hail-batch.json)
3. **First missing implication.** For a larger quadratic excess *d*, every angular leaf needs a strictly negative certified bound. For Euler, the corresponding residue tests must cover the complete compatible exponent domain and join their index classes where moduli overlap.
4. **New arithmetic and search input.** Reweight the old quadratic leaves with HiGHS, replay integer weights with the Phase 54 Jensen-shell checker, and refine angular cells where needed. Join the ternary anchors \(4,-9\) at the common index residue modulo 13. Test the dyadic \(r=9\) seed before its exponent lifts.
5. **Strongest counterexample and controls.** At the old mesh, three quadratic rows fail at \(d=341/2000\). The ternary search must preserve \(D_3+13D_2=162\). The dyadic search must preserve \(7D_2-41D_1=8\) and \(7D_4-41D_3=4096\).
6. **Smallest useful success.** A complete exact replay at \(d=341/2000\), an exhaustive finite two-anchor relation for the selected ternary leaf, a dyadic projection with explicit covered and unvisited classes, and matching replay hashes for all six phase controls.

## Quadratic convolution

**Finite certificate.** For \(d=341/2000\), the Phase 54 integer weights and
H = 16 give a strictly negative bound on each of 406 leaves at mesh 1536.
The largest bound rounds up to −103 millionths. The angular cover has depth
7 and \(64^7\) cells, or 4,398,046,511,104. At mesh 1024 the same
weights give three nonnegative bounds, in the sectors indexed 103, 333 and
341. The finer-mesh certificate uses the original weights in all three
sectors. [Exact certificate](manifests/q-11705.json)

**Paper proof with finite certificate.** In the Phase 54 notation, β₂ is the
infimum of the squared total mass of a nonnegative measure on [0,1]
whose convolution square dominates Lebesgue measure on [0,1]. The
Jensen-shell inequality and attainment argument give the strongest bound
\(\beta_2>23413/20000=1.17065\). The new certificate uses 410 leaves,
H = 32 and mesh 3072, with worst ceiling −19 millionths. It reuses
the repair run's weights at \(d=3413/20000\) and checks the entire
\(64^7\)-cell partition. At \(d=171/1000\) the same repair run leaves
one nonnegative bound of +493 millionths. Wave II can reuse the
pointwise Jensen and interpolation lemmas from Phase 54 with the new
rational bound and mesh. [Exact improved certificate](manifests/q-near-frontier.json) · [Phase 54 reduction and attainment](../phase54/w2-ex-q-conv-astra.md)

## Euler branches

Write \(D_{-1}=-1\), \(D_0=1\) and
\(D_{k+1}=(4k+2)D_k+D_{k-1}\) for the Padé denominators.

**Finite certificate.** For the \((1,13)\) leaf the exponent starts at
\(n\equiv4\bmod8\). The local reproduction checks the prime orders
3, 18, 16, 204, 255208 at 13, 37, 17, 409, 255209 respectively. The small-prime period
2448 and the remaining period 255208 have gcd 8. Thus combining the 306
small-period classes and the 31,901 large-period classes covers all
9,761,706 compatible classes modulo 78,093,648.

For each small-period class the worker evaluates the \(r=4\) relation and
the small-prime factors of the \(r=-9\) relation at the same \(k\bmod13\).
The fixed 2- and 3-adic parts give a fixed sign on each anchor, because the
stripped positive denominator is fixed modulo 24. Quadratic reciprocity
then makes the remaining Jacobi factors depend on one prime's
index residue at a time. The output encodes the possible positive and
negative signs at 255209 as bit masks 1 and 2. It joins these masks with the
required signs attached to each common residue modulo 13. Literal Jacobi
joins check representatives of the four large-prime masks. A second check
compared 1,224 such literal joins across all 306 small-period classes
with the packet's predicted index residues. [Phase 54 reciprocity reduction](../phase54/w2-ex-e-recip-sol.md) · [Exact survivor packet](manifests/euler-open-branches-final.json) · [Cross-check output](manifests/euler-ternary-orthogonal-check.json)

For \(k\ge1731\) the two anchors allow 307,122 exponent classes. At
\(n\equiv4\bmod78093648\), both anchors share the column {2, 3, 5, 7, 9, 10}
modulo 13 with identical local signs (−1 on {2, 9, 10} and +1 on {3, 5, 7});
the small-class factored survivor row retains {2, 9, 10} (each requiring sign
−1), and the literal join of the full class \(n\equiv4\bmod78093648\) is empty.
The true solution \(k=3,n=4\) is checked on its own, with positive unit denominator
1 for both anchors. **Open.** The remaining classes and the other signed
leaves require additional constraints.

**Finite certificate.** The dyadic \(r=9\) column at \(p=59308553\) has
index period 118,617,106 on the even indices. For residue \(2^{12}=4096\),
its complete projection is \(k\equiv4\bmod p\). The companion projections
are \(k\equiv1\bmod3\) and \(k\equiv4\bmod173\). Joining with
\(k\equiv3076\bmod4096\) gives positive moving denominator
157,599,431,715,835 at the recorded representative. For this denominator
the signed anchor kernel gives Jacobi symbol −1 and the even power of 2
gives +1. This excludes \(N\equiv12\bmod188716089073105440\)
on the late index leaf. The positive solutions \((k,N)=(2,3),(4,12)\)
pass with unit denominators 7 and 5. [Literal symbol receipt](manifests/euler-r9-literal-symbol.json) · [Exact Euler packet](manifests/euler-open-branches-final.json)

Writing \(t=(N-12)/591988320\), the lift checked \(t\equiv0,1\bmod173\)
through all 42,853 large-prime lifts and all 43 small-prime multiplier
classes. It covers 3,685,358 exponent classes modulo 188,716,089,073,105,440
and leaves 968,735 Jacobi-compatible classes. The large and small mask
groups in the packet encode these survivors by CRT. **Open.** The
remaining 171 slices and the survivors in the two visited slices are
available for another anchor. The (r=7) fallback for the seed projection
was deferred after \(r=9\) excluded that class.

## Wave II handoff

- **W2-Ex-Q** can apply the 410-leaf certificate at \(B=1.17065\) in the
  quadratic transfer and use the ranked nonnegative leaves to refine the
  higher targets.
- **W2-Ex-E** can feed the ternary common residues and dyadic multiplier
  groups into subsequent anchor joins. Preserve the early solutions as
  separate exact recurrence witnesses.
- All six existing paired-log decisions replay byte for byte. The pinned
  Phase 54 scorer is ready for the C/B hooks. [Paired-log output](manifests/paired-log-replay.json) · [Run ledger](search-runs.md)

The checks here are computational replays and in-lane review.
Cross-provider AI review is a form of AI review. Independent human peer
review is pending.

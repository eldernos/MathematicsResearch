# Pair periods, splits and initialized readers

Use the existing proof command on a local companion index in a new scratch directory. These procedures require the Python standard library only. No network, model, credentials, service configuration or database daemon is required.

~~~sh
d=$(mktemp -d)
search75() { python3 -S -B scripts/arithmetic_research_engine.py proof "$@"; }
search75 build "$d/job.db"
for adapter in pairs readers split; do
  search75 search "$d/job.db" "$adapter" "docs/engine/proof/$adapter.json" --max-tasks 1
  search75 search "$d/job.db" "$adapter" "docs/engine/proof/$adapter.json" --workers 3
done
search75 jobs "$d/job.db"
~~~

Repeat with the corresponding `_holdout.json`. Commands default to JSON. For an accepted frontier ID, run `search75 export "$d/job.db" ID "$d/witness.json"` and `search75 verify "$d/witness.json"`. Each verifier checks a particular input and witness. Its version and source hash are part of the result. A finite failure of a sufficient condition leaves the infinite claim undecided. Keep old certificates with their exact checkers.

* **pairs**. Fix R, prime p, digit base b, frequency h, dyadic index k, two unit cofactors u and v and period scope pair. One active term uses Taylor index p^(8R)u and value 2/(m·3^m). The stage counts one actual deletion. For b divisible by 3 the common interval starts after the powers of three in both denominators have cleared. The p exponent of the difference loses v_p(v−u) and v_p(h). An orbit period of the reduced cofactor divides the full pair period even after the latter is divided by p. Its shift groups the phases into p-th roots. A partial period costs at most its length, normalized by the original interval. Each pair may use a different period. The stage estimate is uniform for each fixed next choice. A simultaneous union over all next choices is unsupported. Large instances retain only bounds. Small instances also store the reduced numerator and actual unfinished length. No tower enumeration is required.
* **readers**. Submit explicit indices. The two Pell floors share the same absolute power update. A negative product reads a specific middle trit of twice the square root of two. An Euler success gives the signed centered residue, determinant and exact digit windows from the initialized approximants. Neither check quantifies over late indices. Large rows use canonical hexadecimal strings for exact integers.
* **split**. For integers c,d and nonzero h, substitute V=X−U into h(cU+dV). The remaining coefficients on U and X are h(c−d), hd. If c differs from d, a common selection on all rational multiples of X supplies the appropriate rational background, conditionally on that selection theorem. A diagonal character instead depends only on X. The zero mode is constant. Rejected joins include a single choice asserted for all backgrounds and a deduction of joint uniformity from the marginal laws. Use V=−U or V=1/(b−1)−U to test this claim.

For all procedures the quantifier and clock are mathematical data. Keep a fixed next choice distinct from success for every continuation at once. Keep a finite hit distinct from unboundedly many hits. Version lineage records priority and dependencies only within the indexed source history.

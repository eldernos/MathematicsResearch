# Exact representation synthesis and its controlled corpus

The Phase 38 toolbox applies registered criteria to structured arithmetic
representations, replays symbolic identities, and searches finite rational
groupings. Its graph vocabulary comes from the
[Wave I representation graph](representation-graph.json). Every proof-relevant
calculation uses integers, rational numbers, congruences, or rational
polynomials.

## Running the toolbox

Run from the repository root with Python 3.11 or newer.

```sh
python -B scripts/research_tools.py synthesis templates
python -B scripts/research_tools.py synthesis templates --id T-N-CYCLOTOMIC-FINITE
python -B scripts/research_tools.py synthesis explain K-LN2 --to T-N-CYCLOTOMIC-FINITE
python -B scripts/research_tools.py synthesis match INPUT.json
```

The other file-based actions are `rewrite`, `cancel`, `group`, `partition`
and `residual`. Use JSON integers and rational strings such as `"1/2"`.
An invalid mathematical claim can produce a JSON certificate with
`status: "rejected"` and exit code zero; an out-of-scope or fail-closed
request produces `status: "unsupported"` (with `reason_kind` set to
`policy_refusal` or `no_checker`, distinct from `hypothesis_failed`).
Malformed input and exhausted search bounds produce a command-line error.

- **`templates` and `explain`**. The catalogue preserves the graph's quantifier
  and lists registry statements, scopes, and evidence. Use graph node IDs for
  `explain`. It follows directed edges and gives a shortest route per
  destination with and without missing hypotheses where both are available.
  Edge properties, structural hypotheses, open obligations, and incoming
  barriers remain visible. A route through the graph is a research lead.
- **`match`**. A minimal Stoneham input is
  `{"family":"stoneham","radix":2,"b":2,"c":3}`. Optional
  `polynomial` coefficients are in ascending degree. Other normal criterion
  inputs include `stoneham_component` with `b,c,m`, `stoneham_product` with
  `b,p,factors` (pairs of radix dilation and stride), `cyclotomic` with
  `b,p,components` (index and coefficient pairs), `localized` with
  `b,order,primes`, `fixed_width_log` with `primes,width`, and
  `power_interval` with `b,c,order,polynomial`. The classifier also handles
  `lambert` with `kind,k` (`ordinary`, `signed`, or `signed_squarefree`),
  `mahler_reciprocal` with `b,m`, and `named_constant` for supported graph
  targets. The deterministic controls are `squarefree_indicator`,
  `sparse_radix` (a fixed coefficient at powers of two), `dense_gauge`
  (the same lacunary digits plus constant gauge $g_n = 1$, i.e. coefficients
  $d_n + (b - 1)$), and
  `stoneham_poles_removed`. All take `radix`. A supplied `target` requires a
  supported exact identity. Unsupported catalogue instances return
  `status: "unsupported"` with the unverified hypothesis or scope restriction
  and its `reason_kind`. [CR-01](../../docs/registry/CR.toml)
- **`rewrite`**. Set `rule` to `product_log` (`r,at`),
  `mobius_log` or `mobius_polylog` (`at,order,degree`),
  `log_relation` (`logs` as argument and weight pairs, plus `target` as a
  logarithm argument), `bbp_slots` (`left,right,order`),
  `telescoping` (`start,degree`), or `signed_lambert` or
  `disjoint_lambert` (`q,degree,squarefree`). For example,
  `{"rule":"mobius_polylog","at":"1/2","order":1}` certifies value `"1/2"`.
  Set `require_formal` to `true` when a proof relies on coefficient equality.
  The certificate records formal equality, special-value equality,
  convergence, the exponent clock, and applicable prefix barriers. A null
  equality field means the equality was outside the rule's domain.
  [Rewrite grammar](w1-rewrite-log2-sonnet.md) · [BBP fibers](w1-search-log-pi-sol.md)
- **`cancel`, `group` and `partition`**. A finite pool takes `terms`
  as distinct index and weight pairs, or `family` set to `ln2` or
  `factorial` with `indices`. The support defaults to the primes of
  `radix` (default 2). Add primes with `keep_primes` or prescribe exact
  depths with `retain`, for example `{"5":1}`. Use `select` to check one
  subset or `required` to anchor the search. Cancellation methods are
  `prime_local`, `crt`, `modular` (`moduli,vectors,target`),
  `log_relation` (same inputs as the rewrite), `rank_two`
  (`coefficients` keyed by $k$ in $\ell_k = \ln(1 - 2^{-k})$), and `mobius`
  (`degree,order`). The grouping methods `ray` (`odd,cutoff`) and
  `factorial` (`coefficients` as index and integer weight pairs) check the
  signed constructions and obstructions. A partition compares global and
  earliest-completion greedy results. Its `objective` is `cover`, `delay`
  (minimize maximum index span), or `mass` (minimize uncovered absolute
  weight). Optional `cutoff,max_delay,max_width` restrict the search.
  The certificates report reduced fractions, prime depths, CRT residues,
  completion indices, numerator bit widths, and the unfinished aggregate.
  [Partitions](w1-partitions-sol.md) · [Signed ray blocks](w1-shell-regrouping-sonnet.md)
- **`residual`**. The `discrepancy` method takes `radix` and
  `samples`, each with `n,y` and optional `start,components,cutoff,remainder`.
  Supplying `tail_bound` and `near_shifts` adds the real-tail bound.
  Use the same sample for the head and the tail at each moving cutoff.
  The `entropy` method applies E5 to supplied `dim_y_lower` and `Dim_z_upper`
  and gives a word-frequency floor and upper TV and discrepancy bounds.
  The `packing` method tests the E7 necessary condition given a pairwise
  separation lower bound `gamma` and a map `tails` of upper dimension bounds.
  List any strict upper bounds by tail name in `strict`.
  The `window` method takes `start,n,width,remainder,dictionary`
  (words as integers) and measures the local word law and missing mass.
  [Discrepancy and moving cutoffs](w1-discrepancy-remainder-sol.md) · [Entropy](w1-collective-remainder-sonnet.md)

## Certificates, controls, and scope

Every response echoes the input and carries `schema: 1` and `operation`.
Match results expose `matched_templates`, `applicable_theorems`,
`rejected_templates`, and the arithmetic `witness`. Findings inherit the
evidence of the cited result. Finite searches report their horizon and
certify their arithmetic, and E5 and E7 evaluate conditional consequences
of supplied dimension bounds. Pools are limited to 30 terms, with a bounded
number of subset candidates and search states.

The [controlled corpus](../../scripts/test_representation_synthesis.py)
checks ten categories, including known normal and nonnormal instances,
exact rational collapses, deterministic controls, invalid countable
transfers, false template matches, CRT groupings, unfinished costs, moving
windows, and pole removal. The BBP zero-vector relation explicitly passes
the value check and fails a formal-series claim. The moving-cutoff and
dense-cluster samples replay finite rational instances of the mechanisms
in the Wave I proofs.

The matcher proves instances of its canonical schemas. An arbitrary
expansion of a fixed real requires its own identity and hypothesis proof.
Selection results apply to the witnesses constructed by their theorem.
In particular, `countable_sum`, `cap_two`/`protected_poles`, non-canonical
`encoding`, and unbound `target` requests are fail-closed policies or
unsupported-checker reports (`status: "unsupported"`, `reason_kind` in
`{"policy_refusal", "no_checker"}`), not mathematical refutations.
Finite searches and finite orbit measurements have finite scope, and
general equality of computable real values is undecidable. The supported
identities and criteria supply no decision procedure for fixed-constant
normality. Cross-model review is not independent human peer review.

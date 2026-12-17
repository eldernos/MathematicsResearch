# Clock and choice certificates

The offline proof command supports two more bounded domains. In a patched export, use a new directory outside the source tree and Python 3.11 or newer.

~~~sh
d=$(mktemp -d)
proof_cli() { python3 -B -S scripts/arithmetic_research_engine.py proof "$@"; }
proof_cli build "$d/index.db"
proof_cli lineage "$d/index.db" GF-548
proof_cli search "$d/index.db" pell docs/engine/proof/pell.json --max-tasks 1
proof_cli search "$d/index.db" pell docs/engine/proof/pell.json --workers 3
proof_cli search "$d/index.db" primepower docs/engine/proof/primepower_holdout.json
~~~

Use a returned frontier ID with `proof export INDEX ID FILE` and replay with `proof verify FILE`. A job resumes only when the sorted tasks and code versions match. The independent checker imports no optimizer. Keep the exact checker for future replay. Refusal of a task can mean the chosen proof conditions fail. It does not prove the negation of the target.

For Pell, select residue classes modulo 12, row multiples, earlier cut offsets and intervals in eighths. The certificate reconstructs both algebraic rows, exponent increment, reduced lifts, floor parity and a finite collection of forbidden-bin tests with a common index. No extrapolation to late rows is licensed. For prime powers, the input fixes the radix, prime, multiplier, menu exponents, frequency and quantifier. The replay establishes cancellation and valuation accounting on the stated domain. The infinite normality step requires additional arguments. Every background with its own null set, one countable list of backgrounds, every path and the specified empty path have distinct meanings.

Chronology lists the strongest statement first. Relationships such as formalization, improvement, dependency and related subject are separate from the rule graph. Registry dates denote first entry at the cited revision. Deployment and benchmark decision dates require separate evidence.

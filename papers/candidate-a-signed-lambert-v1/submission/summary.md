# Summary

Unreleased candidate. AI-assisted; not peer reviewed.

The signed Lambert series E_+(2^k) = sum 1/(2^(kn)+1) has expansion coefficients that are positive on odd indices, zero on indices 2 mod 4 and negative on multiples of 4. This sign pattern forces a one-third law for binary word frequencies (iterated limit N then k), explicit simple nonnormality for k >= 16 (k >= 15 squarefree), a classification of E_+(8) in bases 2^l for l >= 4, and barrier theorems for base eight.

| Result | Evidence |
|---|---|
| One-third law (Theorem A) | Paper proof; coefficient identities and cubic minorant kernel-verified |
| Binary thresholds k >= 16 / 15 (Theorem B) | Lean-supported paper proof; Finite certificate |
| Radices (Theorem C a-c) | Lean-supported paper proof; Finite certificate |
| Base 256 and disjunctivity (Theorem C d) | Kernel-verified |
| Barriers (Theorem D) | Paper proof; Finite certificate; Theorem D(d) source-displacement flux and matching lemmas kernel-verified (no Lean formalization of the Theorem D(c) Euler tour) |

Not claimed: exact one-frequency 1/3 for any fixed k; any digit law from the conditional fixed-stretch Poisson model. Open: binary k <= 15 (ordinary), k <= 14 (squarefree), E_+(8) in bases 2, 4, 8.

Cross-model review is not independent human peer review. See `../PRIORITY_AND_READINESS.md`.

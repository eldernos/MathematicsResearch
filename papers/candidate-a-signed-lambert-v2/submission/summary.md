# Summary (draft; not published)

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.** Unreleased candidate, version 2.0. AI-assisted; not peer reviewed.

The signed Lambert series `E_+(2^k) = sum 1/(2^(kn)+1)` has expansion coefficients that are positive on odd indices, zero on indices 2 mod 4 and negative on multiples of 4. This sign pattern forces a one-third law for binary word frequencies (iterated limit N then k), explicit simple nonnormality for k >= 16 (k >= 15 squarefree), a classification of E_+(8) in bases 2^l for l >= 4, and barrier theorems for base eight. Version 2.0 adds sharper certified ceilings at the two first open stretches (0.502541799 at k = 15; 0.506904887 for squarefree k = 14; both above 1/2, so neither is decided), a kernel-verified clamping lemma, a coupled source-disjoint recoding that saves more than 9.1243e-26 per octal digit (structural, about 24 orders of magnitude too small for base eight), a multi-block minimality theorem for single-unit prices, and a use-by-use account of the Granville-Soundararajan input, whose journal text has not been read.

| Result | Evidence |
|---|---|
| One-third law (Theorem A) | Paper proof; coefficient identities and cubic minorant kernel-verified |
| Binary thresholds k >= 16 / 15 (Theorem B a,b) | Lean-supported paper proof; Finite certificate |
| Open-stretch ceilings (Theorem B c) | Paper proof; Finite certificate; clamping lemma kernel-verified |
| Radices (Theorem C a-c) | Lean-supported paper proof; Finite certificate |
| Base 256 and disjunctivity (Theorem C d) | Kernel-verified |
| Barriers, coupled recoding, minimality (Theorem D) | Paper proof; Finite certificate; parts kernel-verified (no Lean formalization of the Theorem D(c) Euler tour) |

Not claimed: exact one-frequency 1/3 for any fixed k; any digit law from the conditional fixed-stretch Poisson model; that the coupled saving closes the octal gap. Open: binary k <= 15 (ordinary), k <= 14 (squarefree), E_+(8) in bases 2, 4, 8.

Cross-model review is not independent human peer review. See `../PRIORITY_AND_READINESS.md`.

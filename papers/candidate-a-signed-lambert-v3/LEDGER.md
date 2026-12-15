# Claim ledger · version 3.0

Evidence labels follow the project schema. "External replay" means the isolated Lean 4.34.1 build against Ringer's source at `c71cbfc0124c4b0a50bb669d94f092af56ac11f6`. Its declarations count as **External input** here, not as local kernel-verified results.

| Paper location | Claim | Proposed ID | Evidence | External input | Audit source |
|---|---|---|---|---|---|
| Thm A(a) | For each of the five rows and every *k* ≥ 1, every finite binary word has a positive natural limiting frequency | CC-51 | Lean-supported paper proof (local `Expansion`, `Rearrangement`; external `Five.named_positiveLaw`); offset argument on paper | Rin26 Def 3.1, Lem 3.2, (3.12), Thm 3.6 | Mathematics.md §§2–5 |
| Thm A(b,c) | *p*<sub>0</sub> > 1/2 for every *k* ≥ 1, so the value is not simply normal in any base 2<sup>ℓ</sup> | CC-52 | Paper proof. Finite certificate for 1 ≤ *k* ≤ 19 (95 pairs from two implementations, full containment). Analytic bound for *k* ≥ 20 and an overlapping parity proof for *k* ≥ 14 | Rin26 Thm 3.6 | Mathematics.md §§4–6, Computations.md |
| Thm A(d), Table 1, rows *E*, *E*\* | Intervals at *B* = 2 | (CC-52) | External input: `Five.ordinary_endpoint`, `Five.squarefree_endpoint` in the external replay | Rin26 Thm A, Cor 3.9, 3.14, App D.1 | Formal-map.md |
| Thm A(d), rows *E*<sub>odd</sub>, *E*<sub>+</sub>, *E*<sub>+</sub>\* | Intervals at *B* = 2 | (CC-52) | Paper proof; Finite certificate | Rin26 Thm 3.6, Cor 3.15 | Computations.md |
| §2.6 | Sign of the *E*<sub>+</sub>(2) bias from a 49-state dual witness | (CC-52) | Finite inequality kernel-checked (`SignedWitness.rows`, `even_lower`, `bias`). The hypotheses are discharged on paper, so this is **not** a kernel-verified endpoint | Rin26 Thm 3.6 | Signed.md |
| Prop 1.1 | Limiting binary extreme interval discrepancy exists, 0 < *D* < 1, with the *E*(4), *E*(8), *E*\*(2) enclosures | CC-53 | Paper proof; Finite certificate (depth-10 grid, two implementations) | Rin26 Thm 3.6 | Mathematics.md §7, Computations.md |
| Prop 1.2 | Large-stretch limits: zero frequency → 1 or 2/3 and *D* → 1, with *N* → ∞ first | CC-54 | Paper proof | Rin26 Thm 3.6 | Stretch-limit.md |
| §1 "earlier model prediction" | The Phase 17 model is the same law at *B* = 2. Ringer's one-interval lies inside [0.492450290, 0.492460864] | CC-49 (context) | Paper proof (identification); interval containment checked exactly | Rin26 Thm A | Mathematics.md §3 |
| Part II (Thms B–E, Props) | Unchanged v2 claims. The thresholds are relabelled as limits of the method | GF-66 … GF-274, BA-108 … BA-132 | As in v2 | As in v2 | v2 LEDGER.md |

**Not claimed:**
- an exact maximizing interval or an effective onset for any discrepancy;
- any rate in *N*;
- normality in radices multiplicatively independent of 2;
- simultaneous growth of *N* and *k*;
- the separate entropy companion (CC-56).

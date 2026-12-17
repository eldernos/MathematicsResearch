# T1 checkpoint (Phase 67, Candidate A)

- Base: repository 5a7a92ca (Phase 65 receipt, math 3d6cdd17), read only; Phase 66 loose files verified against SHA256SUMS (SHA256SUMS hash 6f5f7e44…8a5d).
- Proposition: Candidate A (doubled-scale floors A_k) for s = 1, 2.
- Proof location: [proof.md](proof.md). Exact check: [candidate_a_check.py](candidate_a_check.py), output [hail.txt](hail.txt) (Linux, -O byte-identical, exit 0, 0 failures).
- Result: Candidate A repaired and accepted as an exact reformulation (Thm 6.1: equivalent to fixed-cut avoidance on every infinite set of rows); numerator data reduces to the denominator pair (Q_{k-1}, Q_k) (Cor. 5.1); no arithmetic constraint found. Benchmark delta zero. OB-16 Open.
- Strongest obstruction: Thm 6.1 + Cor. 5.1 + scale ceiling Prop. 8.1 (row k sees e only up to 3^m ≍ Q_kQ_{k+1}).
- Next executable step: decide whether a point of the middle-thirds Cantor set can have convergent denominators with partial-quotient pattern of e (1,1,2n) — a construction kills every continued-fraction-shape approach; an impossibility theorem would settle OB-16 for that multiplier.
- Owner: T1 sub-agent. Not cross-reviewed.

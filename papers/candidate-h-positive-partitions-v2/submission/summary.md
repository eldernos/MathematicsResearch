# Specialist summary: Candidate H, version 2.0

**NOT SUBMITTED / NOT SENT.** Draft for the owner. Cross-provider AI review is not independent human peer review.

**Setting.** a_n = 1/(n 2^n), sum a_n = log 2. A positive dyadic partition groups the positive integers into finite blocks with dyadic sums; M_N is the largest index of a block meeting [1, N].

**Results.**
1. A positive dyadic partition with M_N << N (log N)^4 (log log N)^20 (Paper proof; External input: Breuillard–Varjú Prop. 24, Dobrowolski, Kronecker, PNT; primary texts verified by AI audit only), and one with M_N << N (log N)^7 (log log N)^2 using no analytic input at all (Paper proof). Earlier: 16 N^2 (**Kernel-verified**), N^(1+o(1)) (v1).
2. Scalar bank: for large primes p, every B != 0 and H = ceil((log p)^4 (log log p)^20), subset sums of B^m/m, H <= m < 2H, fill F_p. Elementary joint bank, proved for all fixed (S, A): vectors (B^m/m, ..., B^m/m^S) mod p^A with width C_{S,A} (log p)^(4S+3) (log log p)^2.
3. Every positive dyadic partition has M_N >= N (log_2 N - 2 log_2 log_2 N - O(1)); M_N = O(N log N) is **Open** (and would follow from scalar widths O(log p): Conditional).
4. Cited extensions (outline-only proofs here; Paper proofs in the Phase 42 note): native radix-six partitions of log 3 and L(1, chi_8); standalone octal and radix-thirty BBP slots; Li_3(2/3), Li_4(3/4) rescued by localization at {2, 3} (exponents 15, 19).
5. No positive partition of sum 1/(n! b^n) in any radix (top-pair lemma and Størmer; three kernel-verified prime-support lemmas); the odd part of the denominator of the unfinished aggregate is partition-independent.

**Not claimed.** Anything about the digits of log 2; optimality of the power of log N; the GF-270 packet-overlap results (deferred to a sequel); full proofs of the several-row, slot and localization extensions and of the doubled-logarithm floor (cited only).

**Where to check first.** The Breuillard–Varjú single-coordinate specialization and the Dobrowolski/Kronecker step (large versus small order of B), then the small-order counting steps and the elementary random-sign two-recurrence argument. A separately written exact script reproduces the finite instances (widths for p <= 251, descent replays, factorial subsets, pole valuations), which are finite measurements only.

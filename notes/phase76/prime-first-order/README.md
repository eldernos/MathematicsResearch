# Exact certificates for the first-order prime-decimal discrepancy

These four programs are the finite exact-arithmetic certificates that accompany the preprint

> Christopher Anderson, *First-order discrepancy of the Copeland–Erdős decimal*, preprint v1.1, December 2026.

They are reproduced here unchanged from the author's verification companion for the three preprints on the logarithm series and the prime decimal. The programs are the author's work and are distributed under the MIT licence in [LICENSE-code](LICENSE-code) (copyright 2026 MathematicsResearch contributors). Keep that notice with every copy. The licence covers the software only. It does not extend to the preprints or to any third-party article cited in them.

The enclosing proofs and their status are written out in [Results.md](../Results.md#5-the-prime-decimal-first-order-profile). Replaying these programs verifies finite rational statements. It does not prove the uniform asymptotic expansion, which depends on the prime number theorem, the Siegel–Walfisz theorem, Vaughan's estimate and the Erdős–Turán inequality.

## What each program certifies

| Program | Statement checked with exact rational arithmetic | Section of the preprint |
|---|---|---|
| [Primes/verify.py](Primes/verify.py) | The printed Bellman policies are optimal. They give the zero-deficit constant 109739369/1234567900, the two decade optima 1/30 and 22726942660879097315533750/89999999999999999999999991, and the word example 61/1800. | 7, 8 |
| [Primes/Constants.py](Primes/Constants.py) | An independent policy-iteration search recovers the same two decade optima and the exact zero maximizer 123456789/1111111111. | 8, A, B |
| [Primes/AllDigits.py](Primes/AllDigits.py) | The exact limit intervals for all ten digits, with the sign conclusions for each digit. | A, B |
| [Primes/Tighter.py](Primes/Tighter.py) | Integer subdivision proves 0.26944170 ≤ *a* and *b* ≤ 0.82075310, and two point evaluations give *a* ≤ 0.26944174 and 0.82075309 ≤ *b*, for the lower and upper limits *a*, *b* of the scaled interval discrepancy. | C |

## Replay

Requirements: a POSIX shell, `sha256sum`, `cmp`, and Python 3 with the standard library only. The programs contain no `assert` statements, so the optimized mode `-O` checks exactly as much as the plain mode. The programs were run with Python 3.14.4 on Linux. The author's instructions name Python 3.12 as a supported version. That version was not available for this replay.

```sh
sh replay.sh /absolute/path/to/a/new/output/directory
```

The script checks [SHA256SUMS](SHA256SUMS), runs every program under `python3 -I -B -S` and again under `python3 -I -B -S -O`, and compares each output byte for byte with the reference output in [expected](expected). The four programs take under two minutes in total on one core. The mutation controls take under three minutes.

## Mutation controls

```sh
python3 -I -B -S mutation_controls.py
```

[mutation_controls.py](mutation_controls.py) changes one constant, policy entry, digit set or claimed bound at a time in a fresh copy of a program and requires the program to reject the change or to print different output. It runs every control in both interpreter modes. A control that passes silently, or that exceeds its time limit, makes the script fail. Add `quick` to skip the `Tighter.py` controls.

## Scope

Finite certificates show only the finite statements they check. The prime-decimal results are paper proofs that use classical external theorems. They are not formalized, and they have had no independent human peer review.

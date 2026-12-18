# First-order discrepancy of the Copeland–Erdős decimal

Anonymous private manuscript v1.0, December 2026. AI systems generated the mathematics and writing. No human has reviewed this work. Cross-model review is not independent human peer review.

Run `bash build.sh` from the supplied directory on Linux. The script uses Python 3 with the standard library, pdfLaTeX with Latin Modern and the packages listed in Primes.tex, and Poppler. Both programs are run in isolated normal and optimized modes. The script rejects warnings, missing characters, bad boxes, inconsistent program outputs or unequal PDF passes. It produces Primes.pdf, receipt.txt and page images under build/. For an exact check alone, run `python3 -I -B -S verify.py`. No prime file, network access or search is needed. Constants.py is the original supplemental policy search. Floating-point outputs in it are for display only.

## Evidence and scope

* Paper proof with External input. Section 3 states Siegel–Walfisz including the prime number theorem, Vaughan's estimate at a rational phase, and Erdős–Turán. The result is asymptotic and supplies no numerical threshold. The profile, its endpoint identity, and the lower bound at mantissa 3 follow on paper. The latter uses just one interval and does not locate a global maximum.
* Finite certificate. The assertion tested is closure under every retained edge, feasibility of the printed choice, exact Bellman equality and its selected value in each state of Sections 7–8, and the stated fractions. Any failed check invalidates this certificate. The proof that omitted choices are dominated and the contraction argument are mathematical steps, outside the program. There is no sampling or numerical tolerance. No kernel verification is asserted.
* Literature. On 2026-12-16 UTC the primary statement of Nakai and Shiokawa (1997), pp. 345–346, equation (1), was checked via https://matwbn.icm.edu.pl/ksiazki/aa/aa81/aa8143.pdf . The parameter n counts digits, the block is contained in that prefix and the constant may depend on length. This confirms the fixed-word order for f(x)=x. No length-uniform implication was inferred. The public repository cited in reference 6 describes an Ingham hypothesis. Its Lean proof was not audited. Srivastav v2, (1.1) and footnote 1, records the exponential sum estimate. Original textbook proofs were not checked. There is no priority claim.
* Review provenance. This is a nonblind implementation and self-check of the supplied proof and reviews, all read before drafting. No missing implication was identified within the stated scope and classical inputs. The numerical global endpoints over all mantissas are left open. No benchmark action was taken.

## Input SHA-256 before drafting

Paths below are relative to the private review root. These files are provenance only and are not required by the build.

```
683bc17384c829ae4e9c04b4a6549c0746bed89b9393ce47f9e5515a16bc29e7  Contract.md
8896f22a1865246227fcddfb5dc66e257434b33418c587ce5e0ae95e017469eb  out/Proofs/Primes/Proof.md
f64a83da54a0405cb07a626a7c6eac815efe8360498d14b03f00b018fe1d3584  out/Proofs/Primes/Constants.md
d3080e50c12362cf6ea348dce56fd57c19f92858586f1c859c33d1708930308f  out/Proofs/Primes/Constants.py
c5f3e51be07bbb36940b493d2e2e9680de1fe8e7e24289075d68c7332429bef1  out/Reviews/Primes/Review.md
b92846344d9c7fa681727467e0f4cce096b55c1153570c619fa7328affc0da40  out/Reviews/Constants/Review.md
d74f18e5587585ce53b015cc02d56f9573c94200eea5ec0a047f8ba5d1f2df93  out/Reviews/PrimeSources/Report.md
```

## Inspection receipt

2026-12-16 UTC. The final two Hail passes produced identical PDFs with SHA-256 3043027006acb9b0a35cb730d80b270ae9babf936dc4a7a37866556b71a7f899. All nine Poppler renders at 1150 pixels on the long side were inspected visually. Pages 2, 4, 7 and 9 matched the previously inspected render hashes. The changed pages 1, 3, 5, 6 and 8 were inspected again. Equations, intervals, repeating decimals, table columns, text and references fit within the page. The automated receipt records input and image hashes and the exact calculations.

Development checks included the original search in both modes, extraction of policy breakpoints from its rational choices, and a draft TeX pass which exposed a long reference. The final builds corrected that line. The comparison at mantissa 3 and the worked example for 11 were added during drafting.

## Final input recheck

Two notes changed during drafting. Both were reread at handoff. They clarify the model, cumulative error, clipped thresholds, discrepancy convention and decade seam already addressed in the manuscript. Their numerical results and the Python supplement are unchanged. The hashes at recheck are

```
72f30d2d70480c52abdafc088dbaff975e014dac2e80bf2a082a77bd797834d2  out/Proofs/Primes/Proof.md
5583c8eb7d7ef832f333e027d906b3aea474a211c91921df6b242fa2bff41284  out/Proofs/Primes/Constants.md
```

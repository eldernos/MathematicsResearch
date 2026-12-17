# R · General first repetitions

**Complete for coordinator replay.** Owner — Phase 67 R implementation, GPT-6.3 Astra. The [standalone Lean module](General.lean) imports only mathlib. The [proof](proof.md) gives the statements, derivations, scope and credit. The [worker replay log](lean.log) records the exact source hash, toolchain and axiom lists.

## Results

* For every word on a finite alphabet, the extended-real lower limit of r(n)/n is at least 2 iff for each prescribed natural-valued h = o(n) the lengths satisfying r(n) > 2n + h(n) have density one. Zero allowance alone is equivalent. At any real c > 1 the count of lengths m ≤ n with r(m) > c m times c − 1 is at most r(n) − n. Both finite estimates, the actual excess H and the nonmonotone envelope are formalized.
* Under the same lower limit hypothesis, for each δ ≥ 0 the upper natural density of lengths satisfying r(n) ≤ (2 + δ)n is at most min(1, 7δ/(1 + δ)). See `earliest_spacing`, `proportional_count` and `proportional_density`. The last occupied length of the previous group obeys 7n < 6(J + H(J)), where J is the next second offset. This gives an induction accounting for a partial final group.
* The generic exponent-two rational bound implies the lower limit and density theorem via ordinary greedy digits. The specializations to √2 and the golden ratio are unconditional. A strict ceiling n < j + F holds for both whenever b^F ≥ 3. This includes F = 1 in ternary.
* No new specified digit, normality or benchmark conclusion. The sparse example in Phase 66 Controls §2 remains a counterexample to inferring a prescribed digit in an alphabet of size at least three. The strongest remaining mathematical question here is sharpness of the proportional estimate. A single pair at ratio 7/6 would not prove sharpness for a sequence of groups.

## Inputs and checks

Phase 65 receipt `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd`, mathematics `3d6cdd17fec4052534dc342a7fe4e061d44367da`. Phase 66 ZIP SHA-256 `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`, manifest `6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d`. All 65 loose files matched the manifest. For provenance obtain the Phase 66 review archive from the coordinator and verify its manifest. Relevant inputs are Euler §§3–4, AllBases, Density, Limit, R1, TwoLags, Review-general, Checks-and-corrections and Controls. None are needed to compile the module.

Worker replay on Hail with Lean 4.36.0 and mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Run `lake env lean R/General.lean` from a matching standalone environment. Source SHA-256 `823fe8afb1d61202c77556d02830888ed47786e80950eafbaef2f2425b7d71d5` matched on both machines. Exit 0, no warnings, 30 axiom reports using subsets of propext, Classical.choice and Quot.sound. No placeholders or added axioms found.

Next verification step for the coordinator is the separate final replay including leanchecker. This worker ran standalone Lean only. No project changes, repository gate, commit or push.

The worker hashes refer to the pre-assembly copy. The packaged source drops a blank line at EOF. Use the final replay for its SHA-256.

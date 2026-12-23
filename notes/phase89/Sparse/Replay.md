# Sparse package inputs and replay

The dispatch base is `44e76ecf6e7057de095171fda54229e70e298da3`, tree `045d59237d26884a4271377d211244062034fa08`. Its parent is the Phase 88 receipt `75c0243a559623b3b23e68ced9c41fbc029798be`, tree `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b`. The reviewed and locked predecessors are `476f2277372e4eb50dafcade8591ffde87de01a3` and `dee9ec83eaf8a94b8ee0ffadf6d4b7f05d3ee9cb`. The inputs are dispatch B1–3 and J3, the Phase 88 comparisons cited in the proof, and the integer and rational fixtures defined in [checker.py](checker.py).

Hail used Python 3.14.4. Each invocation used a fresh empty scratch directory. The standalone programs were streamed on standard input over SSH. They import only the Python standard library and require no remote checkout, credentials supplied for the task, or supplementary data. From the Sparse directory the equivalent commands are

~~~sh
python3 -I -B - < checker.py > normal.out
python3 -I -B -O - < checker.py > optimized.out
cmp expected.txt normal.out
cmp normal.out optimized.out
sha256sum expected.txt normal.out optimized.out
python3 -I -B - --require-no-exception < checker.py
python3 -I -B -O - --require-no-exception < checker.py
~~~

Both positive runs exited 0. Their raw stdout SHA-256 and the LF fixture SHA-256 were all `8f79ff1861a3216989b13e5718fe375ef34bb6cef6f2ac56059a7f3ab2fb3bb0`. Both negative runs exited 1 with empty stdout and one LF-terminated stderr line, “all-lattice control fails exclusion” (SHA-256 `9fb8735ce44f6e8e89ca71421f800dd393d1d945b04f2ef45bfc65773b72e399`). This control deliberately requests an exclusion contradicted by the periodic-grid witness. The positive suite separately verifies the witness by an exact integer geometric sum.

The checker compares two ways of generating seam digits, verifies the offset cancellation including $B=1$, checks both extremes of the fractional residual with rational modular distances, compares window counts by a direct scan, and tests the two signs of discrepancy on a rational sample. The lattice saturation fixture uses explicit integer margins. The order-two prefix fixture tests finite frequency and the forcing zero block. The above-cap arbitrary-prefix obstruction and the all-prefix positive overwrite result are proved symbolically. The checker neither enumerates astronomical shells nor substitutes an empirical onset for the theorem.

The following unchanged public Phase 88 scripts also exited 0 in both modes. Their raw stdout hashes agreed with the corresponding LF-normalized fixtures at the dispatch pin.

| Program under notes/phase88 | Fixture | SHA-256 in both modes |
| --- | --- | --- |
| Interpolation/packing.py | Interpolation/packing_expected.txt | bdc60a7be7a343939f8e361223502639edd84048f2c4f7e0773f048a65b08061 |
| Interpolation/spread_check.py | Interpolation/spread_expected.txt | 08a3ebce2d812c8c7c8b90e3c4e0de95043b23ba16535af36aa53f1610b86ed6 |
| Radices/checker.py | Radices/expected.txt | e70af18292b798aa09941bce01f6f0cd1f9c2c7274636060f8234732f5d2a6b6 |
| Discrepancy/checker.py | Discrepancy/expected.txt | f8e1fc11d83d4932f3a2a05adcdf42812279ba75d9e6054bdb11857fbb442d2a |

The initially probed Hail directory did not provide a Git checkout for this replay. Standalone scratch replay therefore used the pinned file contents. An initial fixture-hash comparison used an unavailable .NET method on Windows. It was rerun with the available SHA-256 API and all four comparisons passed. Private originals are reserved for coordinator replay. Lean work, phase integration and whole-repository verification are outside this package.

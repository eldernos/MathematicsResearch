# Replay record

[Proof and scorecard](README.md) · [New checker](check.py) · [Expected LF stdout](expected.txt)

The finite inputs are in the checker. It uses rational arithmetic and explicit failure checks that stay active under Python optimization. The controls reconstruct the actual numerators independently from two enclosures for each constant. They check four dyadic sparse starts through shift 64 after a displacement of denominator dividing \(2^{192}\), and a shell fixture of length 16,384 with two matching phase words except for their central bit. The opposite-sign carry at equality, the coloop, the common-fibre collision in the \(Y\) coordinate, the unpaid factor of two in determinant clearing, and the parity-free fixture are negative controls. The arithmetic checks have no floating-point or external-package dependency.

For the new replay put the exact two files in a clean isolated Hail scratch directory. The LF fixture has four lines with a final newline and no carriage return.

~~~sh
python3 -I -B check.py > ordinary.txt
python3 -I -B -O check.py > optimized.txt
cmp expected.txt ordinary.txt
cmp expected.txt optimized.txt
sha256sum check.py expected.txt ordinary.txt optimized.txt
~~~

The source SHA-256 is **3ce69dac15fa8ee7786336b5a5e4965f7957c8ef7151efdbdba745cf14e41664**. The expected stdout SHA-256 is **038691053116052a4196bef8e14c4c4d81fec3287026f6ffa4b22a535773cbb9**. New-checker execution is pending. Hail rejected a direct public fetch of the Phase 89 base with “not our ref”. The no-upload constraint prevented transferring the new checker or its fixture. No new-checker result is claimed.

**Comparison run.** Through Hail SSH in batch mode, an isolated detached checkout of the publicly fetchable Phase 88 receipt reported HEAD **75c0243a559623b3b23e68ced9c41fbc029798be** and tree **bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b**, with a clean checkout at entry and exit. On Linux with Python 3.14.4 and Git 2.53.0 the checker and fixture pairs were copied into a clean scratch directory outside the checkout. Each checker exited zero in both modes, and each comparison with its pinned expected stdout exited zero.

| Phase 88 checker | Expected and both observed stdout SHA-256 |
| --- | --- |
| [Dimension](../../phase88/Interpolation/dimension.py) | aa2185aa5650bfe47e13facce46826129e9318bee3eb4ff3eba53371e8c9ce72 |
| [Packing](../../phase88/Interpolation/packing.py) | bdc60a7be7a343939f8e361223502639edd84048f2c4f7e0773f048a65b08061 |
| [Radices](../../phase88/Radices/checker.py) | e70af18292b798aa09941bce01f6f0cd1f9c2c7274636060f8234732f5d2a6b6 |

The comparison run used these commands, from the outer checkout and then from the scratch directory for each pair. The relative paths name the three checker and fixture pairs in the table.

~~~sh
git fetch --no-tags https://github.com/eldernos/MathematicsResearch.git refs/pull/28/head
git checkout --detach FETCH_HEAD
git rev-parse HEAD HEAD^{tree}
git status --porcelain
cp "$checker_path" "$fixture_path" "$scratch/"
cd "$scratch"
python3 -I -B "$checker" > "$stem.ordinary"
python3 -I -B -O "$checker" > "$stem.optimized"
cmp "$fixture" "$stem.ordinary"
cmp "$fixture" "$stem.optimized"
sha256sum "$checker" "$fixture" "$stem.ordinary" "$stem.optimized"
~~~

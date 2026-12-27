# Package C replay

Base commit **2729126c93dd62330b8a0d5fc197c58bbbe244a7**, tree
**a7c2391d5ffd0ce8aa57152630cb7d30c71c1c5b**. The delivering commit
is reported separately to avoid embedding a self-referential hash.

**Finite certificate.** Run from the repository root, using a fresh
empty working directory for each isolated interpreter if desired.
This portable driver compares raw bytes, including LF, and checks
failure status. It uses no third-party modules.

~~~python
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory

folder = Path("notes/phase93/Images").resolve()
expected = (folder / "expected.txt").read_bytes()
good = b"[[[0,0,1],[1]],[[0,0,1],[1]],true]"
bad = [good.replace(b"true", b"false"), good.replace(b"[1]", b"[0]"),
       good[:-1], good.replace(b"1", b"1.0")]
for flags in ([], ["-O"]):
    cmd = [executable, "-I", "-B", *flags, str(folder / "verify.py")]
    with TemporaryDirectory() as cwd:
        out = run(cmd, cwd=cwd, capture_output=True)
        if (out.returncode, out.stdout, out.stderr) != (0, expected, b""):
            raise SystemExit(out)
        out = run(cmd + ["--check"], cwd=cwd, input=good, capture_output=True)
        if (out.returncode, out.stdout, out.stderr) != (0, b"claim accepted\n", b""):
            raise SystemExit(out)
        for sample in bad:
            out = run(cmd + ["--check"], cwd=cwd, input=sample, capture_output=True)
            if out.returncode != 1 or out.stdout or not out.stderr.startswith(b"rejected: "):
                raise SystemExit(out)
~~~

Local Windows Python 3.13.13 replay with isolated scratch, both modes,
exit 0, stderr empty, identical 244 bytes of LF stdout matching
[expected.txt](expected.txt). All four external corruptions rejected
with status 1 in each mode. No Hail or whole-project verification
claimed. SHA-256 for [verify.py](verify.py) is
**5374d1b71dc11f93f9e33abaab21273507f6b2c69bcc15d1225f998f7e6ecd23**.
For stdout and the fixture it is
**e9f86b0e775d3f6876cac919ab0b8abef339be20b22da27ce9365cc2d7cf95f1**.

## What is checked

* The JSON mode reads a triple consisting of a non-affine target, an
  image and a Boolean claim of exception membership. Each rational
  function is a numerator and denominator pair. Polynomials are nonempty
  integer arrays in ascending degree, with zero encoded by a single
  zero and no redundant high zeros. No reduction is required. For
  example the positive control above asks whether the square belongs
  to its own exceptional span.
* The default run checks all 81 numerators of degree at most three and
  26 nonzero denominators of degree at most two with coefficients
  $-1,0,1$, counting presentations including repeated functions.
  Targets in order are $t^2,1/t,t^2+t,t^3-3t,t^3,t^7,(1+t)/(2-t)$.
  The cleared derivative identity is checked against independent
  coefficient rank, including the two special curvature formulas.
  A zero numerator here means an identity. A nonzero polynomial does
  **not** certify pointwise nonvanishing on every interval.
* Eight tuple ranks include dependence modulo constants and modulo
  nonlinear targets, repeated entries, denominators and cancellation.
  The union test also checks that $t^2+t^3$ escapes both individual
  spaces. Twelve malformed or false claims are rejected internally.
* For all length-ten bit words append the infinite ternary tail
  $0202\ldots$ to the doubled digits, compute the exact fractional
  digits before and after halving, and invert two rational affine maps.
  Across the prefixes halving gives 5,120 ones and no twos. The
  infinite statement follows separately because division by two
  takes every doubled bit to that bit term by term with no carry,
  and the [affine proof](README.md) treats every rational offset
  and nonzero scale. Prefix counts alone prove no limiting claim.

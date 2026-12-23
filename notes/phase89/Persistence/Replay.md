# Hail replay

The execution base is `44e76ecf6e7057de095171fda54229e70e298da3` with tree `045d59237d26884a4271377d211244062034fa08`. The finite checker is self-contained and uses only the standard library. Its arithmetic input is the binary sequence of ordinary positive-integer representations through width 64, with seven successor bits, and a grid of 256 cells. The full seed histogram is evaluated by complete width counts and independently by residue intervals. Literal small streams check both methods. The largest input is represented by integer counts and never expanded digit by digit.

Run on Hail through the `hail` SSH alias. The following PowerShell commands reproduce the stdout and exit status checks from the repository root. Each invocation uses a new Linux scratch directory. The source runs through standard input and the scratch directory is removed after the check.

```powershell
foreach ($opt in @('', '-O')) {
    foreach ($trial in @('', '--negative carry', '--negative histogram', '--negative lookahead')) {
        $remote = 'd=$(mktemp -d) && cd "$d" || exit 2; python3 -I -B {0} - {1} > replay.txt; status=$?; cat replay.txt; sha256sum replay.txt; rm -- replay.txt; cd /; rmdir "$d"; exit "$status"' -f $opt, $trial
        Get-Content -Raw -Encoding utf8 -LiteralPath notes/phase89/Persistence/check.py |
            ssh -o BatchMode=yes hail $remote
        $expectedStatus = [int]($trial -ne '')
        if ($LASTEXITCODE -ne $expectedStatus) { throw "Unexpected status for $opt $trial" }
    }
}
Get-FileHash -Algorithm SHA256 -LiteralPath notes/phase89/Persistence/expected.txt
```

Hail reported Linux, Python 3.14.4 and Git 2.53.0. Both successful invocations returned status 0 and the SHA-256 of the frozen LF [expected output](expected.txt). Both invocations for each malformed input returned status 1, with identical rejection messages and hashes. The checker bytes were also streamed directly and reproduced the successful output in both modes. An optimized positive replay measured by `/usr/bin/time -v` took 0.49 seconds with maximum resident set 22,964 KiB. An initial optional timing invocation failed from the SSH quoting of a multiword format argument and was rerun with `-v`.

| Input | Expected output or rejection | SHA-256 of stdout |
| --- | --- | --- |
| Authenticated arithmetic input | [Frozen LF output](expected.txt) | `b68d00a53a71943cdf874a9f1fcc5df53088c84ef7ebc71773bd425613599dd4` |
| Dropped carry | `rejected: independent arithmetic counts disagree` | `5a9e082c92ad05a9edf769854d69e34d05d1666e1f8016087211e2b3ad1977ad` |
| Wrong histogram total | `rejected: histogram total differs from the start count` | `605e11ba460bda7b1631819c36273e3effb51910dd1dc59b66f64f91018a495d` |
| Missing lookahead | `rejected: insufficient lookahead` | `7b11c4a7847540d90d013b49c7f23ae06498e7f640f67604c82ba208d15ab55e` |

The [checker](check.py) has SHA-256 `6afbdd48661b95bb946db4466529be0c5119e3ecaae739f05dc50a91b390b044`. Its comparisons and rejections certify finite facts. The [paper proof](Champernowne.md) supplies their arithmetic transfer to every later cutoff. Integrated Lean, site and phase verification are separate from this replay.

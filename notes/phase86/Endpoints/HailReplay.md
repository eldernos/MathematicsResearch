# Phase 86 E · Hail replay of the endpoint checker

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. The three files were copied
over private SSH into a fresh `mktemp -d` directory on Hail, run with `python3 -I`,
compared byte for byte with `cmp`, and the directory was removed afterwards.
Nothing else from the repository was present. This is a finite replay only.

| Item | Value |
| --- | --- |
| Host | Hail, Linux 7.0.0-43-generic, Python 3.14.4 |
| `checker.py` SHA-256 | `73f227c6ab1488c2bbedab171ac5621750e2cf19210a6573b9b97fb117202bd9` |
| `expected_output.txt` SHA-256 (LF) | `85fcf2a778510372468c4e9f6ba15d2e40b810658538371e1461647b33659449` |
| `expected_output_quick.txt` SHA-256 (LF) | `4364f575bafe0a94eefc267a95bb55acd19ffec83ac269742f27371fc79c375b` |

| Flags | Mode | Exit | Output | Time | Checks |
| --- | --- | --- | --- | --- | --- |
| none | full | 0 | identical | 53 s | 48,965 |
| none | `--quick` | 0 | identical | 3 s | 17,248 |
| `-O` | full | 0 | identical | 61 s | 48,965 |
| `-O` | `--quick` | 0 | identical | 4 s | 17,248 |

The same four runs also match on the Windows host, Python 3.12.2, after
normalizing CRLF.

Command used (from `notes/phase86/Endpoints`):

~~~sh
D=$(ssh hail 'mktemp -d /tmp/p86E.XXXXXX')
scp -q checker.py expected_output.txt expected_output_quick.txt hail:"$D"/
ssh hail "cd $D && sha256sum checker.py expected_output*.txt &&
  for f in '' '-O'; do for m in '' '--quick'; do
    exp=expected_output.txt; [ -n \"\$m\" ] && exp=expected_output_quick.txt
    python3 -I \$f checker.py \$m > out.txt; echo rc=\$? \$f \$m; cmp out.txt \$exp && echo MATCH
  done; done; cd / && rm -rf $D"
~~~

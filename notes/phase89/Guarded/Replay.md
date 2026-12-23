# Hail finite replay

**Finite certificate.** The input was the standalone [checker source](guarded.py) with SHA-256 `243711d55846ccf6ff20e463ad5546e7b128d346b385fc3b33a7b8674feade9d` and the [466-byte LF fixture](expected.txt) with SHA-256 `3c77c2da0b0d157e19e39cd270bcc9f7448eb56a43874d02d5ca6ead41cb6ec3`. Python 3.14.4 on Hail read the checker on stdin over SSH. Each process started in an empty scratch directory. Its stdout, stderr and timing files were removed after hashing, and the directory was removed empty. The checker used only the Python standard library.

| Command | Exit | Stdout bytes | Stderr bytes | Wall seconds | Maximum RSS (KiB) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `python3 -I -B - --check` | 0 | 466 | 0 | 0.07 | 14468 |
| `python3 -I -B -O - --check` | 0 | 466 | 0 | 0.15 | 17296 |
| `python3 -I -B - --reject` | 1 | 0 | 37 | 0.03 | 12976 |
| `python3 -I -B -O - --reject` | 1 | 0 | 37 | 0.12 | 17096 |

Both positive stdout hashes matched the LF fixture. Both negative stderr hashes were `101295a21ced06206ed8413c7fa5b917a870a81cf7ea90ec1752965e231959e6`. The negative message was `selected image violates guard margin` followed by LF. The empty stream hash was `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Rejections use explicit runtime checks that survive `-O`.

Two launcher attempts failed before Python started, first from a shell-quoted cleanup command and then from a process argument API unavailable on the Windows host. The successful launcher passed the exact source bytes via stdin to the remote Python process. The finite cases cover small rational grids, schedule arithmetic at selected shell joins, the initialization prefix through slot 13 and the stated old-rule cuts. Neither the enormous first nonlinear shell nor an infinite limit was evaluated.

To replay from a Linux checkout on Hail, run the following from its root. It passes the source on stdin and keeps the expected bytes in the checkout.

```sh
set -eu
source_dir=$PWD/notes/phase89/Guarded
work=$(mktemp -d)
cd "$work"
python3 -I -B - --check < "$source_dir/guarded.py" > plain 2> plain.err
python3 -I -B -O - --check < "$source_dir/guarded.py" > opt 2> opt.err
cmp plain opt
cmp plain "$source_dir/expected.txt"
test ! -s plain.err
test ! -s opt.err
plain_rc=0
opt_rc=0
python3 -I -B - --reject < "$source_dir/guarded.py" > bad 2> bad.err || plain_rc=$?
python3 -I -B -O - --reject < "$source_dir/guarded.py" > bad_opt 2> bad_opt.err || opt_rc=$?
test "$plain_rc" -eq 1
test "$opt_rc" -eq 1
test ! -s bad
test ! -s bad_opt
printf '%s\n' 'selected image violates guard margin' > expected.err
cmp bad.err bad_opt.err
cmp bad.err expected.err
sha256sum "$source_dir/guarded.py" plain opt bad.err bad_opt.err
rm -- plain opt plain.err opt.err bad bad.err bad_opt bad_opt.err expected.err
cd /
rmdir -- "$work"
```

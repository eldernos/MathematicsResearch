# Finite replay on Hail

**Finite certificate.** Base commit
`fa73d60f7b49455953a164a74c8ae4d362bd58f6`, tree
`d253c449a7068a8b7b47f140abb39c8c93aa76f1`.
Replay used Python 3.14.4 over SSH, in a fresh private directory made by
`mktemp -d /tmp/p88_measures.XXXXXX`. For a fresh replay, copy
[checker.py](checker.py), [selector.py](selector.py), [expected.txt](expected.txt)
and the pinned [Early selector](../../phase86/Selection/Early/selector.py),
preserving their paths relative to the repository root. From
`notes/phase88/Measures` in that isolated copy, run

~~~sh
set -eu
python3 -I -B checker.py >plain
python3 -I -B -O checker.py >opt
cmp plain opt
cmp plain expected.txt
if python3 -I -B checker.py --reject-greedy >negative-plain 2>&1; then
  exit 2
else
  test "$?" -eq 1
fi
if python3 -I -B -O checker.py --reject-greedy >negative-opt 2>&1; then
  exit 2
else
  test "$?" -eq 1
fi
cmp negative-plain negative-opt
python3 -I -B selector.py 27 >prefix
printf '%s\n' '0 0 0 0 1 0 2 1 0 2 1 2 0 0' | cmp - prefix
sha256sum plain opt negative-plain prefix
~~~

Both positive modes exited 0 and wrote the same 566 LF bytes.
Both negative modes exited 1 and wrote the same 56 bytes, the line
`FAIL greedy branch admits a completion inside the guard`.

| Byte sequence | SHA-256 |
| --- | --- |
| Expected output and both positive logs | `3209a73dcda229ee94a3a287afc0feb87c72a2aca905c3e552f735e6e1c4520f` |
| Both negative logs | `5757fcf8bab24917da6f76ec6d80ddde9359cf50e594b6a2a1fb7bf9a4614116` |
| Prefix command output | `453a890e98ea9914a83bb1cb9b116781e44283dd9879df0ba7e810d72361c1bd` |
| Checker | `6eee7501959f7efefc11a6767f0cde8d607a4fb6251ea2367cc1742235bec23e` |
| Guarded selector | `bdc197ca167aecef0962a4aacec15a7d9308ca1f08bba7ec919ce92ea5742a55` |
| Pinned Early selector dependency | `241fd2cf8ee15ae274f9ca8a7db8f006a2281dfd01dae621922b4e4136a6ad06` |

The first actual reserved block is at slot 9. The checker evaluates the
six Early scores on its genuine frozen prefix and gets the greedy
permutation $(0,1,2)$. For the label-1 guard, the frozen partial sum is
zero. The expanded rational search has unique hit $0/1$ with cap 74.
On the greedy branch even the full possible label-1 mass is at most
$a_{11}+(9/8)a_{15}<a_9/4$. The guard chooses $(1,0,2)$ with a
strict separation from $0/1$. The prefix command then continues from
that choice. On original LS-44 through the same slots the labels are
all zero. Its $W_0$ differs from the guarded value already by
$a_9$ at the first changed slot, with later difference smaller than
$a_9/8$.

The checker compares the closed-interval search against direct
denominator enumeration on 1,452 signed rational intervals, including
integer crossings, exact endpoints and singletons. It independently
enumerates all short-denominator rationals in four guard intervals
and all permutations of the next two blocks to check signed containment.
It tests an empty interval of admissible rationals, an excessive
height, and the overlap that occurs when the two-slot-only tail
bound is substituted at height 729. It verifies five shell meshes
without forming slot-sized powers. It computes the original $W_0$
grid controls at cuts 5 and 7 with exact fractions.

These checks concern finite instances and the actual initial choices.
The infinite claims are paper proofs. No independent human peer
review is recorded.

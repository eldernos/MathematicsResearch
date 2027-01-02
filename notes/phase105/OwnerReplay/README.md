# Reproduce the formal statements

Use Linux with Git, Bash, Python 3.11 or newer, Elan and the toolchain named in [lean-toolchain](../../../lean-toolchain). The first run needs network access for dependencies. Take C from the verification receipt in the research branch, or extract it as the parent of the receipt-only commit as below. Use a new directory.

~~~bash
export PATH="$HOME/.elan/bin:$PATH"
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-105
cd owner-replay-105
R=$(git rev-parse origin/research/phase-105-arithmetic-dependence)
git diff-tree --no-commit-id --name-only -r "$R"
C=$(git rev-parse "$R^")
git checkout --detach "$C"
OUT="$(mktemp -d)/replay"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures --out-dir "$OUT"
cat "$OUT/report.txt"
~~~

Check that the receipt is the only changed file and the printed C from Git agrees with the full lock in that receipt. Use the recorded full hash if the branch ever moves. The ordinary command omits the last two options and their argument. It skips adverse tests and prints a new output location. Logs and the machine-readable report stay outside the checkout. Use a filesystem with room for a fresh project build and a copy of dependencies. The runner copies cached dependency products when available, otherwise obtains them with Lake. It pins source revisions and trusts the host, toolchain and dependency binaries.

[What the statements mean](Expected.md) · [Exact expectations](OwnerReplay.lean) · [Manifest](manifest.json) · [Verifier](check_replay.py) · [Evidence boundaries](../Results.md)

The runner checks 129 headlines and four controls, representing 132 distinct propositions because H-36 and H-37 coincide. It compares 139 definitions or equations. The 193 project modules comprise the earlier 182 plus five new modules and six earlier dependencies, OrderedComponents, Resonance, SharpDiscrepancy, LogTwoLinearForms, LogTwoTransitions and Phase75Gram. Each is replayed by name. Allowed axioms are propext, Classical.choice and Quot.sound. The negative path retains the 101 earlier mutations in 97 groups and adds 17 separately diagnosed mutations. These are checks of the consumer and its assertions. They do not turn the full research record into formal mathematics.

The new ln 2 conclusion concerns simultaneous observations in a large union of five-bit cells. The narrower positive-frequency test, true coefficient question, growing comparison, moving Fourier threshold and global characteristic-zero result require separate evidence. Cross-model review and kernel replay are not independent human peer review.

# Hail replay of the binary minimax bounds

**Kernel-verified.** The [module](../../../NormalityChecker/Phase90Profile.lean)
defines the profile directly as a real series, then takes the infimum of
the suprema on the unit interval. The proof of
`NormalityChecker.Phase90Profile.enclosure` gives
$199/1000 < M < 1/3$. Neither the sharper Python certificate nor the
asymptotic transfer in GF-639 is part of this Lean statement.

The source was developed against worktree base `6ddaf2dff7c50c38bd9c5365b4f971c10c441111` (descending from Phase 90 dispatch `ab432f5417bc4a3bdcd9e9bd69131ad7add4cfb5`).
For this isolated module replay on Hail, the prepared checkout was cloned
at `93ec81ed9aeebbcb9f2ee967a2321b768f01966c`, its dependency cache
was copied, and the module was added. It imports only Mathlib. This
receipt covers that module alone. All commands exited zero. Both compiler
invocations produced no diagnostics.

~~~sh
set -e
export PATH="$HOME/.elan/bin:$PATH"
lake env lean --version
sha256sum NormalityChecker/Phase90Profile.lean
lake env lean -DwarningAsError=true NormalityChecker/Phase90Profile.lean
lake env lean -DwarningAsError=true -o .lake/build/lib/lean/NormalityChecker/Phase90Profile.olean NormalityChecker/Phase90Profile.lean
lake env leanchecker -v NormalityChecker.Phase90Profile
printf "%s\n" "import NormalityChecker.Phase90Profile" "open NormalityChecker.Phase90Profile" "#print axioms c_bounds" "#print axioms K_bounds" "#print axioms remainder" "#print axioms cell_range" "#print axioms lower_cover" "#print axioms upper_cover" "#print axioms arithmetic" "#print axioms lower" "#print axioms upper" "#print axioms enclosure" | lake env lean -DwarningAsError=true --stdin
~~~

Combined output in command order follows.

~~~text
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
a1a7abba1477bb63c656cdb4faafce2e63fdc2f9fc78f2ece3b218e6a51d6269  NormalityChecker/Phase90Profile.lean
replaying NormalityChecker.Phase90Profile
'NormalityChecker.Phase90Profile.c_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.K_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.remainder' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.cell_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.lower_cover' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.upper_cover' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.arithmetic' depends on axioms: [propext]
'NormalityChecker.Phase90Profile.lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Profile.enclosure' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

The arithmetic theorem is a closed Boolean computation by kernel
reduction. Its axiom set is a strict subset of the three used for the
real inequalities. There are no admitted lemmas or native decision
procedures in this module.

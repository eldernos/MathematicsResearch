# Finite controls on shortcuts

Run `python3 -I -B check.py` and `python3 -I -B -O check.py` here. Require zero exit, empty standard error and exact agreement with [expected.txt](expected.txt). The [source](check.py) uses integer and rational arithmetic. These are **finite certificates** and illustrations only.

* The sum of lower endpoints on a five-bit grid has three possible unit intervals of width 1/32 above it. Check every cell. Prefix enumeration compares binary strings directly with the half-open transition interval. For N = 1, x = 1/4 already needs the last-run allowance.
* At total zero a diagonal character is identically one. Subtracting all previous pairs changes the remainder. The triangular array with entry one when the pair index exceeds the time index tends to one with the pair limit first and zero in reverse order. The finite slices illustrate this. The [orbit argument](../Components/Gram.md) supplies a counterexample with the actual coordinates.
* Alternating long blocks show the failure of selecting a single successful split. See the [genuine orbit version](../Arithmetic/Coverage.md). The spacing of rationals with bounded denominator is the reason an error strictly smaller than the reciprocal height forces equality.
* Removing the delay changes the frequency. Letting a coefficient depend on the reciprocal slack changes the quantifiers since that reciprocal is unbounded. Multiplying two negative lower brackets can overshoot zero. The [restricted integral](../OwnerReplay/Expected.md) and [unrestricted adverse example](../Threshold/Audit.md) explain the scope.

Separate checks cover [initialized arithmetic and signs](../Arithmetic/Initialized.md#exact-finite-replay) and [critical values and graphs](../Slopes/README.md#replay-and-limits). The [owner runner](../OwnerReplay/README.md) tests altered propositions by their exact Lean diagnostics.

# A linear selector on the cube-root schedule

## Interface pin

Call this construction **Bin**. It uses the zero background, the [LS-44
schedule](../../phase85/Efficient/README.md#1-the-finite-family) and
the [LS-48 transfer](../../phase85/Formal/Deterministic.md). Its score
is different. No equality of computed partitions or polynomial cost is
assumed. This pin records design choices, with verification to follow.

Shell *r* starts at *N* = 3ʳ. Slot *k* is *N* + 2*k*. Use the
Phase85Deterministic definitions of *K*, width *w* and remainderStart.
Block numbers and positions start at zero. A permutation sends labels
to positions, so read the inverse in slot order. The incomplete tail
uses labels 0, 1, … in order. Label 1's slot (the index *m* = 1)
with zero. Keep all earlier shells fixed.

Use integer log base three of *bⁿ* for the mesh tick, including equality.
Read odd terms through the **inclusive** upper cut. Test the rational
fractional part in half-open equal bins, so negative inputs and ties
at boundaries have exact decisions. Center by averaging over a full
fresh permutation in the window. Include constant rows as controls.
The target is every fixed integer base at least two and bounded
nonconstant integer row, with frequencies absorbed into that row.
The formal endpoint is `Phase85Deterministic.PrefixSmall`.

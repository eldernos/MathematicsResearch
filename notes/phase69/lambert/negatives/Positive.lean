import Five
/-! Positive twin of the deliberate negatives: the same tactic proves the true values. -/
example : Five.H .plusStar 2 = -2 := by decide
example : Five.H .plusStar 1 = 0 := by decide
example : Five.H .plus 3 = -2 := by decide
example : Five.G .ordinary 1 = 2 := by decide

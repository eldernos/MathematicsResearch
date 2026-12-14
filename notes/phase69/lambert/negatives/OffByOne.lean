import Five
/-! Deliberate negative: the ordinary odd-prime factor at valuation one is 2, not 1. Must not compile. -/
example : Five.G .ordinary 1 = 1 := by decide

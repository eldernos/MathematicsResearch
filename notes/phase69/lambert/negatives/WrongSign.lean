import Five
/-! Deliberate negative: the squarefree-plus factor at v = 2 is -2, not +2. Must not compile. -/
example : Five.H .plusStar 2 = 2 := by decide

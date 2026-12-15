/-! Deliberate negative: compiles with a warning, but the sorry gate must reject it. -/
theorem sorryCanary : (1 : Nat) = 2 := by sorry
#print axioms sorryCanary

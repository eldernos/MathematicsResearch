/-! Deliberate negative: compiles, but the axiom gate must reject the extra axiom. -/
axiom canaryFalse : False
theorem canary : (1 : Nat) = 2 := canaryFalse.elim
#print axioms canary

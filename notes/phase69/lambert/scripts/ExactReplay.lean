import LeanChecker
/-! Invoke the installed LeanChecker function directly for exact names.
The non-fresh CLI uses prefix matching, which includes unintended descendants.
This is an executable checker harness, not a mathematical module. -/
#eval do
  for name in [`LambertDigits.BinaryMainComplete, `LambertDigits.Resonance,
      `LambertDigits.FullSupportAndGalois, `LambertDigits.Applications,
      `LambertDigits.Distribution.Resonance] do
    IO.println s!"replayFromImports {name}"
    replayFromImports name
    IO.println s!"PASS {name}"

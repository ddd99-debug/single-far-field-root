import SFF
import BeamAssembly
import Lean.Util.CollectAxioms

#check @Illumination.finite_illumination
#print axioms Illumination.finite_illumination
#check @SingleWave.from_finite
#print axioms SingleWave.from_finite

open Lean Meta Elab Command SingleWave

-- Expand the outer quantifiers, the common pattern and both solution obligations.
private def intended : Prop :=
  ∀ k : ℝ, 0 < k → ∀ d : Direction, ∃ A B C, Shape d A B C ∧ A ∪ C ≠ B ∪ C ∧
    ∃ f : Pattern,
      ((∃ u, Solves k d (A ∪ C) u f) ∧ ∀ u g, Solves k d (A ∪ C) u g → g = f) ∧
      ((∃ u, Solves k d (B ∪ C) u f) ∧ ∀ u g, Solves k d (B ∪ C) u g → g = f)

example : MainStatement = intended := rfl

set_option maxHeartbeats 32000000 in
run_cmd do
  liftTermElabM do
    let env ← getEnv
    let goal := mkConst ``intended
    let mut visited : Nat := 0
    let mut hits : Nat := 0
    let mut control := false
    for (name, ci) in env.constants do
      let some idx := env.getModuleIdxFor? name | continue
      let modName := env.header.moduleNames[idx.toNat]!
      unless (`SFF).isPrefixOf modName || [`Illumination, `PositiveKernel, `BeamDensity,
        `UniformSynthesis, `BeamAssembly].contains modName do continue
      visited := visited + 1
      if ci.isAxiom || ci.isUnsafe then throwError "Invalid declaration: {name}"
      let axs ← collectAxioms name
      for a in axs do
        unless [`propext, `Classical.choice, `Quot.sound].contains a do
          throwError "Unexpected dependency of {name}: {a}"
      let us := ci.levelParams.map fun _ => Level.zero
      let ty := ci.type.instantiateLevelParams ci.levelParams us
      if name == ``SingleWave.continuation then
        control ← withTransparency .all <| isDefEq ty (mkConst ``SingleWave.AnnularContinuation)
      unless ← withTransparency .all <| isDefEq ty goal do continue
      hits := hits + 1
      logInfo m!"Closed proof found: {name}"
    unless control do throwError "Positive control failed"
    logInfo m!"Checked {visited} project declarations. The annular continuation positive control passed."
    if hits == 0 then
      throwError "OPEN. No declaration has the required unconditional type up to definitional equality."

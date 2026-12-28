import SFF
import WallFamily
import BeamAssembly
import Lean.Util.CollectAxioms

#check @SingleWave.Physics.Toroidal.Duality.all_orders
#print axioms SingleWave.Physics.Toroidal.Duality.all_orders
#check @SingleWave.Physics.Toroidal.Duality.jet_pde
#print axioms SingleWave.Physics.Toroidal.Duality.jet_pde
#check @SingleWave.Physics.Toroidal.Duality.point_exterior
#print axioms SingleWave.Physics.Toroidal.Duality.point_exterior
#check @SingleWave.Physics.Toroidal.Duality.emitted
#print axioms SingleWave.Physics.Toroidal.Duality.emitted
#check @SingleWave.Physics.Central.Deform.all_corrections
#print axioms SingleWave.Physics.Central.Deform.all_corrections
#check @SingleWave.Physics.Central.Deform.small_path
#print axioms SingleWave.Physics.Central.Deform.small_path
#check @SingleWave.Physics.Central.Deform.missing_trace
#print axioms SingleWave.Physics.Central.Deform.missing_trace
#check @SingleWave.Physics.Central.Deform.nonzero_inner
#print axioms SingleWave.Physics.Central.Deform.nonzero_inner
#check @SingleWave.Physics.Central.Deform.repaired
#print axioms SingleWave.Physics.Central.Deform.repaired
#check @SingleWave.Physics.Central.Deform.resonant_family
#print axioms SingleWave.Physics.Central.Deform.resonant_family
#check @SingleWave.Physics.Central.Deform.feedback_residual
#print axioms SingleWave.Physics.Central.Deform.feedback_residual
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
        `UniformSynthesis, `BeamAssembly,
        `SourceOrders, `DirectionalPDE, `JetEquation, `JetChart, `AxialFields, `ArrayCorrections,
        `WallCorrection, `ResonantRepair, `WallFamily].contains modName do continue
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

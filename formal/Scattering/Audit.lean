import SFF
import Lean.Util.CollectAxioms

/-! Run with `lake env lean Audit.lean`. This file is outside the proof
    dependency graph. Check the actual types separately from axiom use. -/


example : SingleWave.AnnularContinuation := SingleWave.continuation
example : ∀ k : ℝ, 0 < k → ∀ d, SingleWave.Green k d := fun k _ d => SingleWave.Energy.green k d
example : SingleWave.Construction → SingleWave.MainStatement := SingleWave.from_construction
example : Nonempty SingleWave.Systems := ⟨SingleWave.verifiedSystems⟩

#check @SingleWave.Box.exact_sums
#print axioms SingleWave.Box.exact_sums
#check @SingleWave.Seed.transfer_tail
#print axioms SingleWave.Seed.transfer_tail
#check @SingleWave.Seed.divisor_nonzero
#print axioms SingleWave.Seed.divisor_nonzero
#check @SingleWave.Seed.actual_inverse
#print axioms SingleWave.Seed.actual_inverse
#check @SingleWave.Seed.actual_series
#print axioms SingleWave.Seed.actual_series
#check @SingleWave.Seed.inverse_cont
#print axioms SingleWave.Seed.inverse_cont
#check @SingleWave.Seed.matrix_eq
#print axioms SingleWave.Seed.matrix_eq
#check @SingleWave.Seed.det_cont
#print axioms SingleWave.Seed.det_cont
#check @SingleWave.Seed.sign_left
#print axioms SingleWave.Seed.sign_left
#check @SingleWave.Seed.sign_right
#print axioms SingleWave.Seed.sign_right
#check @SingleWave.Seed.compatible_full
#print axioms SingleWave.Seed.compatible_full
#check @SingleWave.Seed.weighted_equivalence
#print axioms SingleWave.Seed.weighted_equivalence
#check @SingleWave.Seed.augmented_equivalence
#print axioms SingleWave.Seed.augmented_equivalence
#check @SingleWave.Seed.linear_walls
#print axioms SingleWave.Seed.linear_walls
#check @SingleWave.verifiedSystems
#print axioms SingleWave.verifiedSystems
#check @SingleWave.RingArray.tube_wall
#print axioms SingleWave.RingArray.tube_wall
#check @SingleWave.pair_admissible
#print axioms SingleWave.pair_admissible
#check @SingleWave.makeShape
#print axioms SingleWave.makeShape
#check @SingleWave.arrange
#print axioms SingleWave.arrange
#check @SingleWave.from_selected
#print axioms SingleWave.from_selected
#check @SingleWave.from_iterates
#print axioms SingleWave.from_iterates

#print SingleWave.MainStatement
#print SingleWave.Counterpair
#print SingleWave.Physical
#check @SingleWave.Energy.green
#check @SingleWave.continuation
#check @SingleWave.from_construction
#check @SingleWave.Newton.Iterates.conclusion
#print axioms SingleWave.Energy.green
#print axioms SingleWave.continuation
#print axioms SingleWave.Newton.Iterates.conclusion
#print axioms SingleWave.from_construction
#print axioms SingleWave.Seed.jt_sum
#print axioms SingleWave.Seed.mode_imaginary
#print axioms SingleWave.Seed.curve
#print axioms SingleWave.trace_estimates
#check @SingleWave.reduction
#check @SingleWave.Seed.resonance
#check @SingleWave.Seed.normal_outer
#check @SingleWave.Seed.compatible_rows
#check @SingleWave.Bounds.joint_root
#check @SingleWave.Witness.rescale
#check @SingleWave.Green.same_pattern
#print axioms SingleWave.Seed.resonance
#print axioms SingleWave.Seed.normal_outer
#print axioms SingleWave.Seed.scalar_forcing
#print axioms SingleWave.Seed.product_column
#print axioms SingleWave.Seed.compatible_rows
#print axioms SingleWave.Enclosures.series
#print axioms SingleWave.Winds.family
#print axioms SingleWave.Bounds.control_root
#print axioms SingleWave.Bounds.joint_root
#print axioms SingleWave.Green.same_pattern
#print axioms SingleWave.reduction

#check @SingleWave.recover
#print axioms SingleWave.recover
#check @SingleWave.Zonal.Regular.unique_expansion
#print axioms SingleWave.Zonal.Regular.unique_expansion
#check @SingleWave.Disk.nonzero
#print axioms SingleWave.Disk.nonzero
#check @SingleWave.Disk.separation
#print axioms SingleWave.Disk.separation
#check @SingleWave.Disk.solve
#print axioms SingleWave.Disk.solve
#check @SingleWave.Disk.Symbol.invertible
#print axioms SingleWave.Disk.Symbol.invertible
#check @SingleWave.Disk.Diagonal.interacting
#print axioms SingleWave.Disk.Diagonal.interacting
#check @SingleWave.RingArray.Plan.families
#print axioms SingleWave.RingArray.Plan.families
#check @SingleWave.Scattering.Layer.exterior
#print axioms SingleWave.Scattering.Layer.exterior
#check @SingleWave.Scattering.Realization.device
#print axioms SingleWave.Scattering.Realization.device
#check @SingleWave.from_finite
#print axioms SingleWave.from_finite

#check @SingleWave.Physics.two_spheres
#print axioms SingleWave.Physics.two_spheres
#check @SingleWave.Physics.Central.two_limits
#print axioms SingleWave.Physics.Central.two_limits
#check @SingleWave.Physics.Toroidal.ArrayData.compact
#print axioms SingleWave.Physics.Toroidal.ArrayData.compact
#check @SingleWave.Physics.Toroidal.Jump.half_jump
#print axioms SingleWave.Physics.Toroidal.Jump.half_jump
#check @SingleWave.Physics.Toroidal.Jump.exterior_jump
#print axioms SingleWave.Physics.Toroidal.Jump.exterior_jump
#check @SingleWave.Physics.Toroidal.ArrayData.radiation
#print axioms SingleWave.Physics.Toroidal.ArrayData.radiation
#check @SingleWave.Physics.Toroidal.ArrayData.jump
#print axioms SingleWave.Physics.Toroidal.ArrayData.jump
#check @SingleWave.Physics.Toroidal.physical_rings
#print axioms SingleWave.Physics.Toroidal.physical_rings
#check @SingleWave.Physics.Toroidal.Duality.extinction
#print axioms SingleWave.Physics.Toroidal.Duality.extinction
#check @SingleWave.Physics.Toroidal.Duality.ring_solver
#print axioms SingleWave.Physics.Toroidal.Duality.ring_solver
#check @SingleWave.Physics.Toroidal.Duality.local_response
#print axioms SingleWave.Physics.Toroidal.Duality.local_response
#check @SingleWave.Physics.Toroidal.Duality.stable_response
#print axioms SingleWave.Physics.Toroidal.Duality.stable_response
#check @SingleWave.Physics.Toroidal.Duality.admissible_limit
#print axioms SingleWave.Physics.Toroidal.Duality.admissible_limit
#check @SingleWave.Physics.Toroidal.Duality.bounded_array
#print axioms SingleWave.Physics.Toroidal.Duality.bounded_array
#check @SingleWave.Physics.Toroidal.Duality.Decay.incident_bound
#print axioms SingleWave.Physics.Toroidal.Duality.Decay.incident_bound
#check @SingleWave.Physics.Toroidal.Duality.Decay.load_decay
#print axioms SingleWave.Physics.Toroidal.Duality.Decay.load_decay
#check @SingleWave.Physics.Central.Deform.actual_return
#print axioms SingleWave.Physics.Central.Deform.actual_return
#check @SingleWave.Physics.Central.Deform.converges
#print axioms SingleWave.Physics.Central.Deform.converges
#check @SingleWave.Physics.Central.Deform.analytic_wall
#print axioms SingleWave.Physics.Central.Deform.analytic_wall
#check @SingleWave.Physics.Central.Deform.exact_trace
#print axioms SingleWave.Physics.Central.Deform.exact_trace
#check @SingleWave.Physics.Central.Deform.first_variation
#print axioms SingleWave.Physics.Central.Deform.first_variation
#check @SingleWave.Physics.Central.Deform.both_derivatives
#print axioms SingleWave.Physics.Central.Deform.both_derivatives
#check @SingleWave.Physics.Central.Deform.devices
#print axioms SingleWave.Physics.Central.Deform.devices
#check @SingleWave.Physics.Central.Deform.secondary_response
#print axioms SingleWave.Physics.Central.Deform.secondary_response
#check @SingleWave.Physics.Central.Deform.common_wave
#print axioms SingleWave.Physics.Central.Deform.common_wave
#check @SingleWave.Physics.Central.Deform.remote
#print axioms SingleWave.Physics.Central.Deform.remote
#check @SingleWave.Physics.Central.Deform.simultaneous_iff
#print axioms SingleWave.Physics.Central.Deform.simultaneous_iff
#check @SingleWave.Physics.Central.Deform.at_zero
#print axioms SingleWave.Physics.Central.Deform.at_zero
example : ∀ C : SingleWave.Body, SingleWave.Rings SingleWave.axis C →
    ∃ f, SingleWave.Physical 1 SingleWave.axis C f :=
  fun _ h => SingleWave.Physics.Toroidal.physical_rings h

open Lean
set_option maxHeartbeats 32000000 in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut direct : Nat := 0
  let mut seen : NameSet := {}
  for (name, ci) in env.constants do
    let some idx := env.getModuleIdxFor? name | continue
    let modName := env.header.moduleNames[idx.toNat]!
    unless (`SFF).isPrefixOf modName do continue
    if ci.isAxiom then throwError "Axiom declared in {modName}: {name}"
    if ci.isUnsafe then throwError "Unsafe declaration in {modName}: {name}"
    let axs ← collectAxioms name
    for a in axs do
      unless [`propext, `Classical.choice, `Quot.sound].contains a do
        throwError "Disallowed dependency of {name}: {a}"
    if ci.type == mkConst `SingleWave.MainStatement then
      direct := direct + 1
      logInfo m!"Closed declaration whose type is MainStatement: {name}"
    count := count + 1
    seen := seen.insert modName
  if count == 0 then throwError "No SFF declarations were inspected"
  logInfo m!"PASS: scanned {count} declarations in {seen.toArray.size} SFF modules (including generated declarations)."
  logInfo m!"Closed declarations of type SingleWave.MainStatement found by syntactic comparison: {direct}."

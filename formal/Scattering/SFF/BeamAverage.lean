import SFF.DirectionMeasure
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex Metric MeasureTheory
namespace SingleWave.Physics
namespace Spherical
open Superposition
open Central.Deform (dir dir_con dir_val)
local instance : MeasurableSpace Direction := borel Direction
local instance : BorelSpace Direction := ⟨rfl⟩
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _

open Energy (slope slope_slope frame d2)
lemma beam_diff : ContDiff ℝ 2 beam :=
  (contDiff_const.mul (ofRealCLM.contDiff.comp (contDiff_fst.inner ℝ contDiff_snd))).cexp

lemma slice_c (y x : Space) : ContDiffAt ℝ 2 (slice beam y) x :=
  beam_diff.contDiffAt.comp x (contDiffAt_id.prodMk contDiffAt_const)

lemma beam_d (y e x : Space) : slope (slice beam y) e x =
    (I * ↑(inner ℝ y e)) * slice beam y x := by
  let A := ofRealCLM.comp (innerSL ℝ y)
  have a := (A.hasFDerivAt (x:=x)).const_mul I |>.cexp
  have f : slice beam y = fun x => exp (I*A x) := by
    funext t
    simp [slice,beam,A,real_inner_comm t y]
  rw [f,Energy.slope,a.fderiv,smul_apply,smul_apply,smul_eq_mul,smul_eq_mul,mul_comm]
  rfl

lemma beam_dd (y e x : Space) : d2 (slice beam y) e x =
    -(slice beam y x) * (↑(inner ℝ y e)*↑(inner ℝ y e)) := by
  have a : slope (slice beam y) e = (I * ↑(inner ℝ y e)) • slice beam y :=
    funext (beam_d y e)
  rw [← slope_slope (slice_c y x),a,Energy.slope,fderiv_const_smul
    ((slice_c y x).differentiableAt (by norm_num)),smul_apply,smul_eq_mul]
  change _ * slope (slice beam y) e x = _
  rw [beam_d]
  linear_combination ((inner ℝ y e:ℂ)^2 * slice beam y x) * I_sq

theorem beam_pde (θ : Direction) (x : Space) : Helmholtz 1 (slice beam θ.val) x := by
  refine ⟨slice_c _ _,?_⟩
  rw [lap]
  simp_rw [beam_dd,← Finset.mul_sum,contracted,real_inner_self_eq_norm_sq,θ.property]
  simp

theorem sphere_pde (x : Space) : Helmholtz 1 spherical x :=
  Smooth.helmholtz ω (Y:=fun θ : Direction => θ.val) (K:=beam)
    (fun _ => beam_diff.contDiffAt) continuous_subtype_val (fun θ => beam_pde θ x)

end Spherical
end SingleWave.Physics

import SFF.RadialMean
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

lemma oscillator {r : ℝ} (hr : 0 < r) : times r = (mass:ℂ)*sin r := by
  let F (x : ℝ) := times x * cos (↑x - r) - speed x * sin (↑x-r)
  have d (x) (hx : 0 < x) : HasDerivAt F 0 x := by
    have a := (hasDerivAt_id' x).ofReal_comp.sub_const (r:ℂ)
    convert! ((time_d x).mul ((Complex.hasDerivAt_cos _).comp_of_eq x a rfl)).sub
      ((speed_d hx).mul ((Complex.hasDerivAt_sin _).comp_of_eq x a rfl)) using 1
    simp only [Function.comp_apply,ofReal_one]
    ring
  have c : Continuous F := by
    have a := line_diff.continuous
    have b := line_diff.continuous_deriv (by norm_num)
    unfold F times speed
    fun_prop
  have m : Ioi 0 ⊆ {x | F x = F r} := fun x hx =>
    isOpen_Ioi.is_const_of_deriv_eq_zero isPreconnected_Ioi
      (fun y hy => (d y hy).differentiableAt.differentiableWithinAt)
      (fun y hy => (d y hy).deriv) hx hr
  have e : F 0 = F r := closure_minimal m (isClosed_eq c continuous_const)
    (show (0:ℝ) ∈ closure (Ioi 0) from by simp)
  simpa [F,zero_speed,times] using e.symm

lemma average_signal {x : Space} (h : x ≠ 0) :
    spherical x = (mass:ℂ) * (sin ‖x‖ / ‖x‖) := by
  have k := oscillator (norm_pos_iff.mpr h)
  have e : spherical x = line ‖x‖ := by
    conv_lhs => rw [← line_radial]
    simp [lift,R]
  rw [e,← mul_div_assoc,eq_div_iff (ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr h)),mul_comm]
  exact k

end Spherical
end SingleWave.Physics

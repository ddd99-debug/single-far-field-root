import SFF.AxialJets
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

lemma recurrence {r : ℝ} (hr : 0 < r) :
    (r:ℂ)^2 * radialMode 3 r = 5*radialMode 2 r - radialMode 1 r := by
  have a : ric 3 r = (5/(r:ℂ))*ric 2 r - ric 1 r := by
    simp only [ric_wave,blade,Nat.cast_one,Nat.cast_zero]
    ring
  have h := ofReal_ne_zero.mpr hr.ne'
  rw [radialMode,radialMode,radialMode,a]
  field_simp
  ring

def z3 (t : ℝ) : TestSpace N := (5/2:ℂ) • cubic D t + (3/2:ℂ) • dipole D t
lemma z3_val (t : ℝ) (p : Param N) :
    z3 D t p = multipole (t • axis.val) 3 (third (t • axis.val) axis) (D.surface p) := by
  have e : R (t • axis.val) (D.surface p) = distFlow D t p := norm_sub_rev ..
  have a : axial (t • axis.val) axis.val (D.surface p) = axialZ D t p := by
    change ↑(inner ℝ axis.val (D.surface p - t • axis.val)) =
      (↑(inner ℝ axis.val (D.surface p)-t):ℂ)
    rw [inner_sub_right,real_inner_smul_right,real_inner_self_eq_norm_sq,
      axis.property,one_pow,mul_one]
  simp only [z3,cubic,dipole,ContinuousMap.smul_apply,ContinuousMap.add_apply,
    ContinuousMap.sub_apply,ContinuousMap.mul_apply,multipole,third,square_eq,
    Pi.mul_apply,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,lift,Function.comp_apply,a,radial,e]
  change 5/2 * (axialZ D t p * axialZ D t p * axialZ D t p * radialMode 3 (distFlow D t p) -
    3 * (axialZ D t p * radialMode 2 (distFlow D t p))) +
    3/2 * (axialZ D t p * radialMode 1 (distFlow D t p)) = _
  linear_combination (3/2:ℂ) * axialZ D t p * recurrence (posFlow D t p)

lemma z3_mem (t : ℝ) : orbit (z3 D t) ∈ attainable D := by
  have k := jets D t
  rw [z3,map_add,map_smul,map_smul]
  exact (attainable D).add_mem ((attainable D).smul_mem _ k.2.2.2)
    ((attainable D).smul_mem _ k.2.1)

end Duality
end Toroidal
end SingleWave.Physics

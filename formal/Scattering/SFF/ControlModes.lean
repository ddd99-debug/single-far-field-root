import SFF.IncomingJets
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

open Seed
lemma recur2 {r : ℝ} (hr : 0 < r) :
    (r:ℂ)^2 * radialMode 2 r = 3*radialMode 1 r - radialMode 0 r := by
  have a : ric 2 r = (3/(r:ℂ))*ric 1 r - ric 0 r := by
    simp only [ric_wave,blade,Nat.cast_zero];ring
  have h := ofReal_ne_zero.mpr hr.ne'
  rw [radialMode,radialMode,radialMode,a]
  field_simp
  ring

lemma z2_val (x : ℝ) (p : Param N) :
    z2 D x p =
      (((3:ℂ)*(axialZ D x p)^2-↑(distFlow D x p)^2)/2)*mode D 2 x p := by
  simp only [z2,quad,ContinuousMap.smul_apply,ContinuousMap.add_apply,ContinuousMap.mul_apply,
    ContinuousMap.sub_apply,smul_eq_mul]
  change 3/2*(axialZ D x p*axialZ D x p*radialMode 2 (distFlow D x p) -
    radialMode 1 (distFlow D x p)) + 1/2*radialMode 0 (distFlow D x p) =
    _ * radialMode 2 (distFlow D x p)
  linear_combination (1/2:ℂ)*recur2 (posFlow D x p)

def harmon (j : ℕ) := if j = 1 then dipole D 0 else z2 D 0
lemma harmon_val {j : ℕ} (h : j = 1 ∨ j = 2) (p : Param N) :
    harmon D j p = (ric j ‖D.surface p‖ / (‖D.surface p‖:ℂ)) *
      ↑(Legendre12 j (inner ℝ axis.val (D.surface p) / ‖D.surface p‖)) := by
  have a : distFlow D 0 p = ‖D.surface p‖ := by simp [distFlow,R]
  have k := ofReal_ne_zero.mpr (show ‖D.surface p‖ ≠ 0 by rw [← a];exact (posFlow D 0 p).ne')
  have u (n) : mode D n 0 p = ric n ‖D.surface p‖ / (‖D.surface p‖:ℂ)^(n+1) := by
    change radialMode n (distFlow D 0 p) = _
    rw [a,radialMode]
  have w : axialZ D 0 p = ↑(inner ℝ axis.val (D.surface p)) := by simp [axialZ]
  rcases h with rfl|rfl
  · rw [harmon,if_pos rfl,dipole,ContinuousMap.mul_apply,ContinuousMap.mul_apply,u,w]
    simp only [Legendre12,if_true,ofReal_div]
    field_simp
  rw [harmon,if_neg (by decide),z2_val,u,w,a]
  norm_num [Legendre12]
  field_simp

end Duality
end Toroidal
end SingleWave.Physics

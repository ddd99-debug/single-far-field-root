import SFF.WeakSingularity
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
namespace Singular

lemma half_period (a : Turn) : ∃ x : ℝ, (x:Turn) = a ∧ |x| ≤ 1/2 := by
  let v := AddCircle.equivIco 1 (-1/2) a
  refine ⟨v.val,AddCircle.coe_equivIco,abs_le.mpr ?_⟩
  have b := v.property
  exact ⟨by linarith [b.1],by linarith [b.2]⟩

lemma cs_zero : cs 0 = 1 := by simp [cs]
lemma sn_zero : sn 0 = 0 := by simp [sn]

lemma cos_turn (x : ℝ) : cs (x:Turn) = Real.cos (2*(Real.pi*x)) := by
  rw [cs,AddCircle.toCircle_apply_mk,Circle.coe_exp,exp_ofReal_mul_I_re,div_one,mul_assoc]

def loss (a b : Turn) := 1 - inner ℝ (edir a) (edir b)
lemma loss_dist (a b : Turn) : 8*(dist a b)^2 ≤ loss a b := by
  obtain ⟨x,hx,h⟩ := half_period (a-b)
  have u : inner ℝ (edir a) (edir b) = cs (a-b) := by
    have j := edir_rot (a-b) 0 b
    rw [sub_add_cancel,zero_add,edir_dot (a-b),cs_zero,sn_zero,mul_one,mul_zero,add_zero] at j
    exact j
  have c : |Real.pi*x| ≤ Real.pi/2 := by
    rw [abs_mul,abs_of_pos Real.pi_pos];nlinarith [Real.pi_pos]
  have t := Real.mul_abs_le_abs_sin c
  rw [abs_mul,abs_of_pos Real.pi_pos,← mul_assoc,div_mul_cancel₀ _ Real.pi_ne_zero] at t
  have j := pow_le_pow_left₀ (show 0 ≤ 2*|x| by positivity) t 2
  rw [loss,u,dist_eq_norm,← hx,cos_turn,Real.cos_two_mul,
    (AddCircle.norm_coe_eq_abs_iff 1 one_ne_zero).mpr (by simpa using h)]
  rw [sq_abs] at j
  nlinarith [Real.sin_sq_add_cos_sq (Real.pi*x)]

lemma loss_nn (a b : Turn) : 0 ≤ loss a b :=
  le_trans (by positivity) (loss_dist a b)
lemma loss_expr (a b : Turn) : loss a b = 1 - (cs a*cs b+sn a*sn b) := by rw [loss,edir_dot]
lemma loss_comm (a b : Turn) : loss a b = loss b a := by rw [loss,loss,real_inner_comm]

lemma surface_sq (M h z : ℝ) (p q : Pair) :
    R (point M h z q) (point M h z p)^2 =
      2*h^2*loss p.1 q.1+2*rho M h p.1*rho M h q.1*loss p.2 q.2 := by
  change R (cyl (rho M h q.1) (z+h*sn q.1) q.2) (cyl (rho M h p.1) (z+h*sn p.1) p.2)^2 = _
  rw [chord,loss_expr p.1,loss]
  unfold rho
  linear_combination h^2 * circle_id p.1 + h^2 * circle_id q.1

lemma project (M h z : ℝ) (p q : Pair) :
    inner ℝ (normal q) (point M h z p - point M h z q) =
      -h*loss p.1 q.1 - rho M h p.1 * cs q.1 * loss p.2 q.2 := by
  change inner ℝ (cyl (cs q.1) (sn q.1) q.2)
    (cyl (rho M h p.1) (z+h*sn p.1) p.2 - cyl (rho M h q.1) (z+h*sn q.1) q.2) = _
  rw [inner_sub_right,cyl_dot,cyl_dot,real_inner_self_eq_norm_sq,edir_unit,loss_expr p.1,
    loss,real_inner_comm (edir p.2)]
  unfold rho
  linear_combination -h * circle_id q.1

end Singular
end Toroidal
end SingleWave.Physics

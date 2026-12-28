import SFF.PoissonPlane
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

def sep (M h z t : ℝ) (p q : Pair) :=
  R (point M h z q) (point M (h+t) z p)

def proj (M h z t : ℝ) (p q : Pair) :=
  inner ℝ (normal q) (point M (h+t) z p - point M h z q)

lemma sep_sq (M h z t : ℝ) (p q : Pair) :
    sep M h z t p q ^ 2 =
      t^2 + 2*(h+t)*h*loss p.1 q.1 + 2*rho M (h+t) p.1*rho M h q.1*loss p.2 q.2 := by
  change R (cyl (rho M h q.1) (z+h*sn q.1) q.2)
    (cyl (rho M (h+t) p.1) (z+(h+t)*sn p.1) p.2)^2 = _
  rw [chord,loss_expr p.1,loss]
  unfold rho
  linear_combination (h+t)^2*circle_id p.1 + h^2*circle_id q.1

lemma proj_eq (M h z t : ℝ) (p q : Pair) :
    proj M h z t p q = t-(h+t)*loss p.1 q.1-rho M (h+t) p.1*cs q.1*loss p.2 q.2 := by
  change inner ℝ (cyl (cs q.1) (sn q.1) q.2)
    (cyl (rho M (h+t) p.1) (z+(h+t)*sn p.1) p.2 - cyl (rho M h q.1) (z+h*sn q.1) q.2) = _
  rw [inner_sub_right,cyl_dot,cyl_dot,real_inner_self_eq_norm_sq,edir_unit,loss_expr p.1,
    loss,real_inner_comm (edir p.2)]
  unfold rho
  linear_combination -h*circle_id q.1

variable {M h t : ℝ} (hp : 0 < h) (mr : h < M)
include hp mr

omit mr in
lemma collar_rho (ht : 0 ≤ t) (b : t < reach M h/2) (a : Turn) :
    reach M h/2 ≤ rho M (h+t) a := by
  have r : reach M h ≤ M-h := min_le_right _ _
  unfold rho
  nlinarith [cs_lower a]

theorem sep_lower (ht : 0 ≤ t) (b : t < reach M h/2) (z : ℝ) (p q : Pair) :
    t^2 + (2*reach M h)^2 * ((dist p.1 q.1)^2 + (dist p.2 q.2)^2) ≤ sep M h z t p q^2 := by
  have mp := reach_pos hp mr
  have mh : reach M h ≤ h := min_le_left _ _
  have v := collar_rho hp ht b p.1
  have a := mul_le_mul v (rho_ge hp (M:=M) q.1) mp.le (by linarith)
  have f := mul_le_mul (show reach M h ≤ h+t by linarith) mh mp.le (by linarith)
  have a₁ := mul_le_mul f (loss_dist p.1 q.1) (by positivity) (by positivity)
  have a₂ := mul_le_mul a (loss_dist p.2 q.2) (by positivity)
    (mul_nonneg (by linarith) (rho_pos hp mr q.1).le)
  rw [sep_sq]
  nlinarith only [a₁,a₂,sq_nonneg (reach M h * dist p.1 q.1),
    sq_nonneg (reach M h * dist p.2 q.2)]

theorem lower_pair (ht : 0 ≤ t) (b : t < reach M h/2) (z : ℝ) (p q : Pair) :
    t ≤ sep M h z t p q ∧ 2*reach M h*dist p q ≤ sep M h z t p q := by
  have u : 0 ≤ sep M h z t p q := norm_nonneg _
  have m := reach_pos hp mr
  have g := sep_lower hp mr ht b z p q
  constructor
  · apply (sq_le_sq₀ ht u).mp
    exact le_trans (le_add_of_nonneg_right (by positivity)) g
  · rw [Prod.dist_eq]
    refine (sq_le_sq₀ (by positivity) u).mp ?_
    rw [mul_pow]
    apply le_trans _ g
    apply le_add_of_nonneg_of_le (sq_nonneg _)
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
    rcases le_total (dist p.1 q.1) (dist p.2 q.2) with e|e
    · rw [max_eq_right e]; exact le_add_of_nonneg_left (sq_nonneg _)
    · rw [max_eq_left e]; exact le_add_of_nonneg_right (sq_nonneg _)

theorem normal_remainder (ht : 0 ≤ t) (b : t < reach M h/2) (z : ℝ) (p q : Pair) :
    2 * reach M h * |proj M h z t p q - t| ≤ sep M h z t p q ^ 2 := by
  have m := reach_pos hp mr
  have v := collar_rho hp ht b p.1
  have c : |cs q.1| ≤ 1 := by
    simpa only [cs,Circle.norm_coe] using abs_re_le_norm (AddCircle.toCircle q.1:ℂ)
  have s := loss_nn p.1 q.1
  have d := loss_nn p.2 q.2
  have vp : 0 < rho M (h+t) p.1 := by linarith
  have mh : reach M h ≤ h := min_le_left _ _
  rw [proj_eq,sep_sq,show t-(h+t)*loss p.1 q.1-rho M (h+t) p.1*cs q.1*loss p.2 q.2 -t =
     -((h+t)*loss p.1 q.1)-rho M (h+t) p.1*cs q.1*loss p.2 q.2 by ring]
  refine (mul_le_mul_of_nonneg_left (abs_sub _ _) (by positivity : 0 ≤ 2*reach M h)).trans ?_
  rw [abs_neg,abs_mul,abs_of_pos (by positivity : 0 < h+t),abs_of_nonneg s,abs_mul,abs_mul,
    abs_of_pos vp,abs_of_nonneg d]
  have w := (mul_le_of_le_one_right m.le c).trans (rho_ge hp q.1)
  nlinarith only [sq_nonneg t,mul_le_mul_of_nonneg_right mh (mul_nonneg (by positivity : 0 ≤ h+t) s),
    mul_le_mul_of_nonneg_left w (mul_nonneg vp.le d)]

end Jump
end Toroidal
end SingleWave.Physics

import SFF.ChordEstimate
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
namespace Singular

def reach (M h : ℝ) := min h (M-h)
variable {M h : ℝ} (hp : 0 < h) (mr : h < M)
include hp mr

lemma reach_pos : 0 < reach M h := lt_min hp (sub_pos.mpr mr)
omit mr in
lemma rho_ge (a : Turn) : reach M h ≤ rho M h a := by
  apply (min_le_right h (M-h)).trans
  unfold rho
  nlinarith [cs_lower a]

theorem lower (z : ℝ) (p q : Pair) :
    4*reach M h * dist p q ≤ R (point M h z q) (point M h z p) := by
  have mp := reach_pos hp mr
  have mh : reach M h ≤ h := min_le_left _ _
  have v := rho_pos hp mr p.1
  have u := rho_pos hp mr q.1
  have a : reach M h ^ 2 ≤ rho M h p.1 * rho M h q.1 := by
    rw [sq]
    exact mul_le_mul (rho_ge hp _) (rho_ge hp _) mp.le v.le
  have a₁ := mul_le_mul (pow_le_pow_left₀ mp.le mh 2) (loss_dist p.1 q.1)
    (by positivity) (by positivity)
  have a₂ := mul_le_mul a (loss_dist p.2 q.2) (by positivity) (by positivity)
  have l₁ := mul_nonneg (sq_nonneg h) (loss_nn p.1 q.1)
  have l₂ := mul_nonneg (mul_pos v u).le (loss_nn p.2 q.2)
  refine (sq_le_sq₀ (by positivity) (show 0 ≤ R _ _ from norm_nonneg _)).mp ?_
  rw [surface_sq,Prod.dist_eq]
  rcases le_total (dist p.1 q.1) (dist p.2 q.2) with e|e
  · rw [max_eq_right e];nlinarith only [a₂,l₁]
  · rw [max_eq_left e];nlinarith only [a₁,l₂]

theorem normal_gain (z : ℝ) (p q : Pair) :
    2 * reach M h * |inner ℝ (normal q) (point M h z p - point M h z q)| ≤
      R (point M h z q) (point M h z p)^2 := by
  have mp := reach_pos hp mr
  have mh : reach M h ≤ h := min_le_left _ _
  have v := rho_pos hp mr p.1
  have c : |cs q.1| ≤ 1 := by simpa only [cs,Circle.norm_coe] using abs_re_le_norm (AddCircle.toCircle q.1:ℂ)
  have s := loss_nn p.1 q.1
  have t := loss_nn p.2 q.2
  rw [project,surface_sq]
  refine (mul_le_mul_of_nonneg_left (abs_sub _ _) (by positivity : 0 ≤ 2*reach M h)).trans ?_
  rw [abs_mul,abs_neg,abs_of_pos hp,abs_of_nonneg s,abs_mul,abs_mul,abs_of_pos v,
    abs_of_nonneg t]
  have w := (mul_le_of_le_one_right mp.le c).trans (rho_ge hp q.1)
  nlinarith only [mul_le_mul_of_nonneg_right mh (mul_nonneg hp.le s),
    mul_le_mul_of_nonneg_left w (mul_nonneg v.le t)]

lemma point_injective (z : ℝ) : Function.Injective (point M h z) := by
  intro p q eq
  have t := lower hp mr z p q
  rw [R,eq,sub_self,norm_zero] at t
  exact dist_eq_zero.mp (le_antisymm
    (nonpos_of_mul_nonpos_right t (mul_pos (by norm_num) (reach_pos hp mr))) dist_nonneg)

end Singular
end Toroidal
end SingleWave.Physics

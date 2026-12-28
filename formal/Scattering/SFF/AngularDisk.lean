import SFF.StarWall
import Mathlib.Analysis.Calculus.Deriv.Star
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open scoped ComplexConjugate
namespace Collar

def region : Set ℂ := ball 0 (21/20)
def extension (L : ℝ) (v : Modes) (m z : ℂ) : ℂ :=
  ↑a*z*localField L v (z*m) (z^2)
lemma axis_in (θ : Direction) : (μ θ:ℂ) ∈ region := by
  simpa [region] using show |μ θ| < 21/20 by linarith [unit θ]
lemma flip {m : ℂ} (hm : m ∈ region) : conj m ∈ region := by simpa [region] using hm

variable {L : ℝ} (hl : 30 ≤ L) {m : ℂ} (hm : m ∈ region)
include hm

lemma point_bounds {z : ℂ} (hz : ‖z‖ ≤ 19/2) :
    ‖z*m‖ ≤ 10 ∧ ‖z^2‖ ≤ 10^2 := by
  rw [region,mem_ball,dist_zero_right] at hm
  rw [norm_mul,norm_pow]
  exact ⟨(mul_le_mul hz hm.le (norm_nonneg _) (by norm_num)).trans (by norm_num),
    pow_le_pow_left₀ (norm_nonneg _) (by linarith) 2⟩

include hl
lemma extended_bound (v : Modes) {z : ℂ} (hz : ‖z‖ ≤ 19/2) :
    ‖extension L v m z‖ ≤ cost v := by
  have g := point_bounds hm hz
  have b := (ball_estimate (L:=L) (M:=10) (by linarith) (by linarith) v g.1 g.2).2
  rw [extension,norm_mul,norm_mul,norm_real,Real.norm_eq_abs,abs_of_pos a_pos]
  exact mul_le_mul ((mul_le_of_le_one_left (norm_nonneg _)
    (show a ≤ 1 by linarith [boundsA.2])).trans (hz.trans (by norm_num))) b (norm_nonneg _) (by norm_num)

lemma extended_diff (v : Modes) : DifferentiableOn ℂ (extension L v m) (ball 0 (19/2)) := by
  have j : ∀ z ∈ ball (0:ℂ) (19/2), ‖z‖ ≤ 19/2 := fun z hz =>
    by simpa only [mem_ball,dist_zero_right] using (le_of_lt (mem_ball.mp hz))
  have d := curve (L:=L) (M:=10) (by linarith) (by linarith) v
    (t:=fun z : ℂ => z*m) (q:=fun z => z^2) isOpen_ball (by fun_prop) (by fun_prop)
    (fun z hz => (point_bounds hm (j z hz)).1) (fun z hz => (point_bounds hm (j z hz)).2)
  exact ((differentiableOn_const _).mul differentiableOn_id).mul d

lemma cauchy (v : Modes) {z : ℂ} (hz : ‖z‖ ≤ 8) :
    ‖deriv (extension L v m) z‖ ≤ cost v := by
  have b : closedBall z 1 ⊆ ball (0:ℂ) (19/2) := by
    intro y hy
    rw [mem_closedBall] at hy
    rw [mem_ball,dist_zero_right]
    have k := dist_triangle y z 0
    rw [dist_zero_right,dist_zero_right] at k
    linarith
  simpa only [div_one] using Complex.norm_deriv_le_of_forall_mem_sphere_norm_le one_pos
    ((extended_diff hl hm v).diffContOnCl_ball b)
    (fun y hy => extended_bound hl hm v (z:=y) (by
      have := b (sphere_subset_closedBall hy)
      rw [mem_ball,dist_zero_right] at this
      exact this.le))

lemma regular_lipschitz (v : Modes) {x y : ℂ} (hx : ‖x‖ ≤ 8) (hy : ‖y‖ ≤ 8) :
    ‖extension L v m y - extension L v m x‖ ≤ cost v * ‖y-x‖ := by
  apply (convex_closedBall (0:ℂ) 8).norm_image_sub_le_of_norm_deriv_le _ _
    (by simpa using hx) (by simpa using hy)
  · intro z hz
    exact (extended_diff hl hm v).differentiableAt (isOpen_ball.mem_nhds
      (closedBall_subset_ball (by norm_num : (8:ℝ)<19/2) hz))
  · intro z hz
    exact cauchy hl hm v (by simpa using hz)


end Collar

end Deform
end Central
end SingleWave.Physics

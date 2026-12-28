import SFF.MovingWalls
import SFF.ContinuationField
import Mathlib.Analysis.Complex.Liouville
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def μ (θ : Direction) := inner ℝ axis.val θ.val
lemma unit (θ : Direction) : |μ θ| ≤ 1 := by
  simpa [μ,axis.property,θ.property] using abs_real_inner_le_norm axis.val θ.val

def amp (L : ℝ) (v : Modes) (θ : Direction) (z : ℂ) : ℂ :=
  ↑a*z*localField L v (z*μ θ) (z^2)
def cost (v : Modes) : ℝ := 10 * (‖v‖ * Real.exp (10^2/6))
def Small (v : Modes) : Prop := cost v ≤ 1/32

lemma ray_agrees (L : ℝ) (v : Modes) (θ : Direction) (r : ℝ) :
    amp L v θ r = (a:ℂ)*r * evaluate L v (r • θ.val) := by
  rw [amp,← agrees,real_inner_smul_right,norm_smul,θ.property,mul_one,Real.norm_eq_abs,
    ← ofReal_pow |r|,sq_abs,ofReal_pow,ofReal_mul]
  rfl

variable {L : ℝ} (hl : 30 ≤ L)
lemma ray_bounds (θ : Direction) {z : ℂ} (hz : ‖z‖ ≤ 10) :
    ‖z*μ θ‖ ≤ 10 ∧ ‖z^2‖ ≤ 10^2 := by
  rw [norm_mul,norm_real,Real.norm_eq_abs,norm_pow]
  exact ⟨(mul_le_of_le_one_right (norm_nonneg _) (unit θ)).trans hz,
    pow_le_pow_left₀ (norm_nonneg _) hz 2⟩

include hl
lemma amp_bound (v : Modes) (θ : Direction) {z : ℂ} (hz : ‖z‖ ≤ 10) :
    ‖amp L v θ z‖ ≤ cost v := by
  have g := ray_bounds θ hz
  have b := (ball_estimate (L:=L) (M:=10) (by linarith) (by linarith) v g.1 g.2).2
  rw [amp,norm_mul,norm_mul,norm_real,Real.norm_eq_abs,abs_of_pos a_pos]
  exact mul_le_mul ((mul_le_of_le_one_left (norm_nonneg _)
    (show a ≤ 1 by linarith [boundsA.2])).trans hz) b (norm_nonneg _) (by norm_num)

lemma amp_diff (v : Modes) (θ : Direction) : DifferentiableOn ℂ (amp L v θ) (ball 0 10) := by
  have j : ∀ z ∈ ball (0:ℂ) 10, ‖z‖ ≤ 10 := fun z hz =>
    by simpa only [mem_ball,dist_zero_right] using (le_of_lt (mem_ball.mp hz))
  have d := curve (L:=L) (M:=10) (by linarith) (by linarith) v
    (t:=fun z : ℂ => z*μ θ) (q:=fun z => z^2) isOpen_ball (by fun_prop) (by fun_prop)
    (fun z hz => (ray_bounds θ (j z hz)).1) (fun z hz => (ray_bounds θ (j z hz)).2)
  exact ((differentiableOn_const _).mul differentiableOn_id).mul d

lemma cauchy (v : Modes) (θ : Direction) {z : ℂ} (hz : ‖z‖ ≤ 8) :
    ‖deriv (amp L v θ) z‖ ≤ cost v := by
  have b : closedBall z 1 ⊆ ball (0:ℂ) 10 := by
    intro y hy
    rw [mem_closedBall] at hy
    rw [mem_ball,dist_zero_right]
    have k := dist_triangle y z 0
    rw [dist_zero_right,dist_zero_right] at k
    linarith
  simpa only [div_one] using Complex.norm_deriv_le_of_forall_mem_sphere_norm_le one_pos
    ((amp_diff hl v θ).diffContOnCl_ball b)
    (fun y hy => amp_bound hl v θ (z:=y) (by
      have := b (sphere_subset_closedBall hy)
      rw [mem_ball,dist_zero_right] at this
      exact this.le))

lemma regular_lipschitz (v : Modes) (θ : Direction) {x y : ℂ} (hx : ‖x‖ ≤ 8) (hy : ‖y‖ ≤ 8) :
    ‖amp L v θ y - amp L v θ x‖ ≤ cost v * ‖y-x‖ := by
  apply (convex_closedBall (0:ℂ) 8).norm_image_sub_le_of_norm_deriv_le _ _
    (by simpa using hx) (by simpa using hy)
  · intro z hz
    exact (amp_diff hl v θ).differentiableAt (isOpen_ball.mem_nhds
      (closedBall_subset_ball (by norm_num : (8:ℝ)<10) hz))
  · intro z hz
    exact cauchy hl v θ (by simpa using hz)

end Deform
end Central
end SingleWave.Physics

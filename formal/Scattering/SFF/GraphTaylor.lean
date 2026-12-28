import SFF.TwoObstacles
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

lemma cost_nn (v : Modes) : 0 ≤ cost v := by unfold cost;positivity

lemma drift_bound (x : ℝ) : |damp x| ≤ |x|^2 := by
  have d : ∀ t : ℝ, HasDerivAt damp (1-Real.cos t) t :=
    fun t => (hasDerivAt_id' t).sub (Real.hasDerivAt_sin t)
  have g : ‖damp x - damp 0‖ ≤ |x| * ‖x-0‖ := by
    refine (convex_closedBall (0:ℝ) |x|).norm_image_sub_le_of_norm_deriv_le
      (fun z _ => (d z).differentiableAt) ?_ (mem_closedBall_self (abs_nonneg _)) (by simp)
    intro t ht
    have k := Real.abs_cos_sub_cos_le 0 t
    rw [Real.cos_zero,zero_sub,abs_neg] at k
    rw [(d t).deriv,Real.norm_eq_abs]
    exact k.trans (by simpa using ht)
  simpa [Real.norm_eq_abs,sq,show damp 0 = 0 by simp [damp]] using g

variable {L u s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)

def linearHeight (L u s : ℝ) (v : Modes) (θ : Direction) :=
  a*s*eliminate u (evaluate L v (s • θ.val))

include hl hu hs hv
lemma shifted_amp (θ : Direction) :
    ‖amp L v θ (height L u s v θ) - amp L v θ s‖ ≤ 4*cost v^2 := by
  have j := regular_lipschitz hl v θ (norm_shift hs (x:=0) (by norm_num [zone]))
    (norm_shift hs (fixed hl hu hs hv θ).1)
  rw [ofReal_zero,add_zero,add_sub_cancel_left,norm_real,Real.norm_eq_abs,← ofReal_add] at j
  exact j.trans ((mul_le_mul_of_nonneg_left (size hl hu hs hv θ)
    (cost_nn _)).trans_eq (by ring))

theorem displacement (θ : Direction) :
    |correction L u s v θ - linearHeight L u s v θ| ≤ 24*cost v^2 := by
  have f := (fixed hl hu hs hv θ).2
  let x := correction L u s v θ
  let G := amp L v θ
  have e : x - linearHeight L u s v θ =
      damp x + eliminate u (G (height L u s v θ) - G s) := by
    change damp x + eliminate u (G (s+x)) = x at f
    rw [show linearHeight L u s v θ = eliminate u (G s) by
      rw [show G s = _ from ray_agrees L v θ s,← ofReal_mul,component_scale];rfl]
    rw [height,ofReal_add]
    simp only [eliminate,sub_re,sub_im] at f ⊢
    change x - _ = damp x + ((G (↑s+↑x)).re - _ - _)
    linarith
  rw [show correction L u s v θ = x from rfl,e]
  refine (abs_add_le ..).trans (add_le_add (drift_bound x) (pi_bound hu _ ) |>.trans ?_)
  have t := pow_le_pow_left₀ (abs_nonneg _) (size hl hu hs hv θ) 2
  unfold x G
  linarith [shifted_amp hl hu hs hv θ]

end Deform
end Central
end SingleWave.Physics

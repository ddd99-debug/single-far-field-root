import SFF.ShellTaylor
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

lemma norm_cost (v : Modes) : ‖v‖ ≤ cost v := by
  have h := Real.one_le_exp (by norm_num : (0:ℝ) ≤ 10^2/6)
  unfold cost
  linarith [norm_nonneg v,mul_le_mul_of_nonneg_left h (norm_nonneg v)]

lemma band {s : ℝ} (hs : s = a ∨ s = b) : s ∈ Ioo (2/5:ℝ) 8 := by
  rcases hs with rfl | rfl <;> constructor <;>
    linarith [boundsA.1,boundsA.2,boundsB.1,boundsB.2]

variable {L u s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)

include hl hu hs hv

lemma displacement_cost (θ : Direction) :
    ‖evaluate L v (site L u s v θ) - evaluate L v (s • θ.val)‖ ≤ 32*cost v^2 := by
  let r := height L u s v θ
  let x := correction L u s v θ
  let g := evaluate L v (s • θ.val)
  let y := evaluate L v (site L u s v θ) - g
  have q := shifted_amp hl hu hs hv θ
  rw [ray_agrees,ray_agrees] at q
  have e : (a:ℂ)*r*y =
      ((a:ℂ)*r*evaluate L v (site L u s v θ)-(a:ℂ)*s*g) - ((a:ℂ)*x*g) := by
    unfold y r height x
    push_cast
    ring
  have p : 0 < s := by linarith [(band hs).1]
  have b : ‖g‖ ≤ cost v := (eval_bound (by linarith : 0 < L) v (x:=s • θ.val)
    (by rw [norm_smul,θ.property,mul_one,Real.norm_eq_abs,abs_of_pos p]
        linarith [(band hs).2])).trans (norm_cost _)
  have d : ‖(a:ℂ)*x*g‖ ≤ 4*cost v^2 := by
    rw [norm_mul,norm_mul,norm_real,norm_real,Real.norm_eq_abs,Real.norm_eq_abs,abs_of_pos a_pos]
    refine (mul_le_mul ((mul_le_of_le_one_left (abs_nonneg _)
      (show a ≤ 1 by linarith [boundsA.2])).trans (size hl hu hs hv θ)) b (norm_nonneg _)
      (mul_nonneg (by norm_num) (cost_nn v))).trans_eq (by ring)
  have h : ‖(a:ℂ)*r*y‖ ≤ 8*cost v^2 := by
    rw [e]
    exact (norm_sub_le ..).trans ((add_le_add q d).trans_eq (by ring))
  have j : 2/5 ≤ r := (profile hl hu hs hv).lo θ
  rw [norm_mul,norm_mul,norm_real,norm_real,Real.norm_eq_abs,Real.norm_eq_abs,
    abs_of_pos a_pos,abs_of_pos (by linarith : 0 < r)] at h
  have k : 1/4 ≤ a*r := by nlinarith [boundsA.1]
  change ‖y‖ ≤ _
  linarith [mul_le_mul_of_nonneg_right k (norm_nonneg y)]

end Deform
end Central
end SingleWave.Physics

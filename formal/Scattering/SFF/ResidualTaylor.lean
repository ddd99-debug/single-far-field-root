import SFF.ShiftedTrace
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def firstRest (L u s : ℝ) (v : Modes) (θ : Direction) :=
  P₃ (μ θ) * (speed s * linearHeight L u s v θ) +
     10 * (evaluate L v (s • θ.val)).im

lemma cubic_bound (θ : Direction) : |P₃ (μ θ)| ≤ 4 := by
  rw [P₃,abs_div,abs_of_pos (by norm_num : (0:ℝ)<2)]
  apply (div_le_iff₀ (by norm_num : (0:ℝ)<2)).mpr
  refine (abs_sub ..).trans ?_
  rw [abs_mul,abs_mul,abs_pow,abs_of_pos (by norm_num : (0:ℝ)<5),
    abs_of_pos (by norm_num : (0:ℝ)<3)]
  linarith [unit θ,pow_le_pow_left₀ (abs_nonneg _) (unit θ) 3]

lemma speed_bound {s : ℝ} (hs : s = a ∨ s = b) :
    |speed s| ≤ |gamma| + |beta| := by
  rcases hs with rfl|rfl
  · simp [speed]
  rw [speed,if_neg (by linarith [boundsA.2,boundsB.1])]
  exact le_add_of_nonneg_left (abs_nonneg _)

theorem first_variation : ∃ K : ℝ, 0 < K ∧ ∀ {L u s : ℝ} {v : Modes}, 30 ≤ L →
    u ∈ parameter → (s = a ∨ s = b) → Small v → ∀ θ,
    |rest L u s v θ - firstRest L u s v θ| ≤ K*cost v^2 := by
  obtain ⟨M,p,d⟩ := radial_quadratic
  let A := 16*M + (|gamma|+|beta|)*24
  have ap : 0 ≤ A := by unfold A;positivity
  refine ⟨4*A+320,by positivity,fun {L u s v} hl hu hs hv θ => ?_⟩
  let x := correction L u s v θ
  have r := (fixed hl hu hs hv θ).1
  have j : |thirdRadial (s+x) - speed s * linearHeight L u s v θ| ≤ A * cost v^2 := by
    rw [show thirdRadial (s+x) - speed s * linearHeight L u s v θ =
      (thirdRadial (s+x) - speed s * x) + speed s * (x - linearHeight L u s v θ) by ring]
    refine (abs_add_le ..).trans ?_
    rw [abs_mul]
    have h := (d hs x r).trans (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (abs_nonneg _) (size hl hu hs hv θ) 2) p)
    exact (add_le_add h (mul_le_mul (speed_bound hs) (displacement hl hu hs hv θ)
      (abs_nonneg _) (by positivity))).trans_eq (by unfold A;ring)
  let t := evaluate L v (site L u s v θ) - evaluate L v (s • θ.val)
  have h : |t.im| ≤ 32 * cost v^2 := (abs_im_le_norm t).trans (displacement_cost hl hu hs hv θ)
  have e : rest L u s v θ - firstRest L u s v θ =
      P₃ (μ θ) * (thirdRadial (s+x)-speed s * linearHeight L u s v θ) + 10 * t.im := by
    simp only [rest,firstRest,t,site,height,x,thirdRadial,sub_im]
    ring
  rw [e]
  refine (abs_add_le ..).trans ?_
  rw [abs_mul,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<10)]
  exact (add_le_add (mul_le_mul (cubic_bound θ) j (abs_nonneg _) (by norm_num))
    (mul_le_mul_of_nonneg_left h (by norm_num))).trans_eq (by ring)

end Deform
end Central
end SingleWave.Physics

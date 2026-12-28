import SFF.ProjectedRoot
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def height (L u s : ℝ) (v : Modes) (θ : Direction) := s + correction L u s v θ
def site (L u s : ℝ) (v : Modes) (θ : Direction) : Space :=
  height L u s v θ • θ.val
def load (L u χ : ℝ) (v : Modes) : Wave :=
  Physics.q 0 axis u χ + phase χ • evaluate L v
def rest (L u s : ℝ) (v : Modes) (θ : Direction) :=
  let r := height L u s v θ
  P₃ (μ θ) * Seed.radial j₃ y₃ r + 10 * (evaluate L v (r • θ.val)).im

lemma components (u : ℝ) (z : ℂ) : (eliminate u z:ℂ) + ζ u * ↑(10 * z.im) = z := by
  apply Complex.ext <;> simp [eliminate,ζ]
  ring
lemma component_scale (u a : ℝ) (z : ℂ) : eliminate u (a*z) = a * eliminate u z := by
  simp [eliminate];ring

lemma seed_zero_mode {x s : ℝ} (hs : s = a ∨ s = b) :
    Seed.radial j₀ y₀ (s+x) = -Real.sin x / (a*(s+x)) := by
  have e : Real.sin ((s+x)-a) = Real.sin x := by
    rcases hs with rfl|rfl
    · rw [add_sub_cancel_left]
    · rw [b,show a+2*Real.pi+x-a = x+2*Real.pi by ring,Real.sin_add_two_pi]
  unfold Seed.radial j₀ y₀
  rw [← e,Real.sin_sub,div_mul_eq_div_div]
  ring

lemma ray_total (L u χ : ℝ) (v : Modes) (θ : Direction) {r : ℝ} (p : 0 < r) :
    load L u χ v (r • θ.val) + w 0 axis u χ (r • θ.val) =
      total u χ (μ θ) r + phase χ * evaluate L v (r • θ.val) := by
  have n : R 0 (r • θ.val) = r := by
    simp [R,norm_smul,θ.property,abs_of_pos p]
  have c : cosine 0 axis (r • θ.val) = μ θ := by
    simp [cosine,n,μ,real_inner_smul_right,p.ne']
  have k : r • θ.val ≠ 0 := fun e => p.ne' (by rw [← n,e];simp [R])
  rw [load,Pi.add_apply,Pi.smul_apply,smul_eq_mul,Physics.q,outgoing_formula k,
    n,c,split,add_right_comm]

variable {L u s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)
include hl hu hs hv

theorem height_mem (θ : Direction) : height L u s v θ ∈ Ioo (0:ℝ) 8 :=
  shifted hs (fixed hl hu hs hv θ).1

theorem cancellation (θ : Direction) :
    Seed.radial j₀ y₀ (height L u s v θ) + eliminate u (evaluate L v (site L u s v θ)) = 0 := by
  have e := (fixed hl hu hs hv θ).2
  let x := correction L u s v θ
  change damp x + eliminate u (amp L v θ (s+x)) = x at e
  rw [← ofReal_add,ray_agrees,← ofReal_mul,component_scale,damp] at e
  have t : 0 < s+x := (height_mem hl hu hs hv θ).1
  change Seed.radial j₀ y₀ (s+x) + eliminate u (evaluate L v ((s+x) • θ.val)) = 0
  rw [seed_zero_mode hs]
  have := a_pos
  field_simp
  linarith

theorem exact_trace (θ : Direction) (χ : ℝ) :
    load L u χ v (site L u s v θ) + w 0 axis u χ (site L u s v θ) =
      phase χ * ζ u * rest L u s v θ := by
  rw [site,ray_total _ _ _ _ _ (height_mem hl hu hs hv θ).1]
  have t := congrArg ofReal (cancellation hl hu hs hv θ)
  rw [site,ofReal_add,ofReal_zero] at t
  have g := components u (evaluate L v (height L u s v θ • θ.val))
  unfold total weight rest
  push_cast at g ⊢
  linear_combination (phase χ) * t - (phase χ) * g

theorem full_iff (θ : Direction) (χ : ℝ) :
    load L u χ v (site L u s v θ) + w 0 axis u χ (site L u s v θ) = 0 ↔
    rest L u s v θ = 0 := by
  have p : ζ u ≠ 0 := fun e => by
    have j := congrArg Complex.im e
    norm_num [ζ] at j
  rw [exact_trace hl hu hs hv θ χ]
  simp [phase,exp_ne_zero,p]

end Deform
end Central
end SingleWave.Physics

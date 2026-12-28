import WallCorrection
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open Toroidal.Duality

def amplitudeFix (u t χ : ℝ) : ℂ := -(phase χ * ζ u * t * j₀ a) / H j₀ y₀ a
def repair (u t χ : ℝ) : Wave := amplitudeFix u t χ • multipole 0 0 unitMode

lemma repair_mem (u t χ : ℝ) : repair u t χ ∈ emitters := by
  have h : pointLoad 0 0 ∈ emitters := Submodule.subset_span ⟨0,0,by norm_num,rfl⟩
  have e := emitters.smul_mem (amplitudeFix u t χ / I) h
  rwa [monopole_eq,zero_smul,smul_smul,div_mul_cancel₀ _ I_ne_zero] at e

lemma j_positive : 0 < j₀ a :=
  div_pos (Real.sin_pos_of_pos_of_lt_pi a_pos (by linarith [boundsA.2,Real.pi_gt_three])) a_pos

lemma mode_fix (u t χ : ℝ) {s : ℝ} (hs : s = a ∨ s = b) :
    amplitudeFix u t χ * H j₀ y₀ s = -(phase χ * ζ u * t * j₀ s) := by
  have h : H j₀ y₀ a ≠ 0 := by
    intro e
    have := congrArg Complex.re e
    simp [H,j_positive.ne'] at this
  have k := div_mul_cancel₀ (-(phase χ * ζ u * t * j₀ a)) h
  rcases hs with rfl | rfl
  · exact k
  have e : H j₀ y₀ b = (Seed.q:ℂ)*H j₀ y₀ a := by
    rw [H,H,match₀.1,match₀.2];push_cast;ring
  rw [e,match₀.1,ofReal_mul,amplitudeFix,mul_left_comm,k]
  ring

variable {L u s t : ℝ} (hl : 30 ≤ L) (hu : u ∈ parameter)
  (hs : s = a ∨ s = b) (hv : Small (perturb u t))

include hl hu hv
lemma nonzero_inner (ht : t ≠ 0) (χ : ℝ) (θ : Direction) :
    load L u χ (perturb u t) (site L u a (perturb u t) θ) +
      w 0 axis u χ (site L u a (perturb u t) θ) ≠ 0 := by
  rw [Ne,full_iff hl hu (.inl rfl) hv,missing_trace hl hu (.inl rfl) hv]
  exact mul_ne_zero ht j_positive.ne'

include hs in
lemma repaired (χ : ℝ) (θ : Direction) :
    let x := site L u s (perturb u t) θ
    load L u χ (perturb u t) x + adjusted u χ (repair u t χ) x = 0 := by
  dsimp only
  rw [adjusted,Pi.add_apply,← add_assoc,exact_trace hl hu hs hv,missing_trace hl hu hs hv,
    repair,Pi.smul_apply,smul_eq_mul,site,height_perturb hl hu hs hv,
    mono (radius_on_ray hs θ).2,R,sub_zero,(radius_on_ray hs θ).1,mode_fix u t χ hs]
  push_cast
  ring

end Deform
end Central
end SingleWave.Physics

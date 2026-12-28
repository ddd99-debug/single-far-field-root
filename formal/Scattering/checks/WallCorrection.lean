import ArrayCorrections
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open Toroidal.Duality
def perturb (u t : ℝ) : Modes := lp.single 1 0 (ζ u * t)

lemma small_path (u : ℝ) : ∀ᶠ t in 𝓝 (0:ℝ), Small (perturb u t) := by
  have h : Continuous (fun t : ℝ => cost (perturb u t)) := by
    simp only [cost,perturb,lp.norm_single zero_lt_one]
    fun_prop
  have p : cost (perturb u 0) < 1/32 := by
    simp [cost,perturb]
  exact (h.continuousAt.eventually (gt_mem_nhds p)).mono fun _ g => g.le

lemma evaluate_perturb (L u t : ℝ) {x : Space} (h : x ≠ 0) :
    evaluate L (perturb u t) x = ζ u * t * j₀ ‖x‖ := by
  rw [evaluate,tsum_eq_single 0]
  · simp [term,perturb,basis,h,oddFactor,leg,
      (explicit_modes _ (norm_pos_iff.mpr h)).1]
  intro n e
  rw [term,perturb,lp.single_apply_ne _ _ _ e,zero_mul]

variable {L u s t : ℝ} (hl : 30 ≤ L) (hu : u ∈ parameter)
  (hs : s = a ∨ s = b) (hv : Small (perturb u t))

lemma radius_on_ray (hs : s = a ∨ s = b) (θ : Direction) :
    ‖s • θ.val‖ = s ∧ s • θ.val ≠ 0 := by
  have p : 0 < s := hs.elim (fun e => e.symm ▸ a_pos) (fun e => e.symm ▸ b_pos)
  have r : ‖s • θ.val‖ = s := by simp [norm_smul,θ.property,abs_of_pos p]
  exact ⟨r,norm_pos_iff.mp (r.trans_gt p)⟩

include hl hu hs hv
lemma height_perturb (θ : Direction) : height L u s (perturb u t) θ = s := by
  obtain ⟨r,p⟩ := radius_on_ray hs θ
  have e : update L u s (perturb u t) θ 0 = 0 := by
    rw [update,ofReal_zero,add_zero,damp,Real.sin_zero,sub_self,zero_add]
    rw [ray_agrees,evaluate_perturb _ _ _ p,r]
    simp [eliminate,ζ]
    ring
  rw [height,← only hl hu hs hv θ (by norm_num [zone]) e,add_zero]

lemma missing_trace (θ : Direction) :
    rest L u s (perturb u t) θ = t * j₀ s := by
  obtain ⟨r,p⟩ := radius_on_ray hs θ
  have m : Seed.radial j₃ y₃ s = 0 := hs.elim
    (fun e => e.symm ▸ radial₃.1) (fun e => e.symm ▸ radial₃.2.1)
  simp only [rest,height_perturb hl hu hs hv,m,mul_zero,zero_add,evaluate_perturb _ _ _ p,r]
  simp [ζ]
  ring

end Deform
end Central
end SingleWave.Physics

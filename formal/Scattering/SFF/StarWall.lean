import SFF.StarBody
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

lemma Profile.analytic {f : Direction → ℝ} (p : Profile f)
    (hf : ∀ x : Space, x ≠ 0 → AnalyticAt ℝ (fun y => f (dir y)) x) : Wall (solid f) := by
  intro x hx
  have e := (p.edge x).mp hx
  have nx : x ≠ 0 := norm_ne_zero_iff.mp (e.trans_ne (p.pos _).ne')
  let g := fun y : Space => ‖y‖ - f (dir y)
  have a : AnalyticAt ℝ g x := (norm_analytic nx).sub (hf x nx)
  refine ⟨g,a,sub_eq_zero.mpr e,?_,.of_forall fun y => (show ‖y‖ < f (dir y) ↔ ‖y‖ - f (dir y) < 0 from sub_neg.symm)⟩
  have k : HasFDerivAt g (fderiv ℝ g x) ((1:ℝ) • x) := by
    rw [one_smul]
    exact a.differentiableAt.hasFDerivAt
  have h := k.comp_hasDerivAt 1 ((hasDerivAt_id' (1:ℝ)).smul_const x)
  have b : HasDerivAt (fun t : ℝ => g (t • x)) ‖x‖ 1 := by
    have d := (((hasDerivAt_id' (1:ℝ)).mul_const ‖x‖).sub_const (f (dir x)))
    rw [one_mul] at d
    apply d.congr_of_eventuallyEq
    filter_upwards [lt_mem_nhds zero_lt_one] with t ht
    unfold g
    rw [norm_smul,Real.norm_eq_abs,abs_of_pos ht,dir_smul ht]
  have z := b.unique h
  intro r
  rw [r,zero_apply] at z
  exact (norm_ne_zero_iff.mpr nx) z

variable {L u s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)
include hl hu hs hv

lemma profile : Profile (height L u s v) := by
  refine ⟨height_c hl hs continuous_const continuous_const continuous_id (fun _ => hu)
    (fun _ => hv),?_,fun θ => (height_mem hl hu hs hv θ).2.le⟩
  intro θ
  unfold height
  have t := (fixed hl hu hs hv θ).1.1
  rcases hs with rfl|rfl <;> linarith [boundsA.1,boundsB.1]

theorem vanishes_iff (χ : ℝ) :
    (∀ x ∈ frontier (solid (height L u s v)), load L u χ v x + w 0 axis u χ x = 0) ↔
    ∀ θ, rest L u s v θ = 0 := by
  rw [(profile hl hu hs hv).graph,forall_mem_range]
  exact forall_congr' (fun θ => full_iff hl hu hs hv θ χ)

omit hs in
lemma inner_limit (θ : Direction) : height L u a v θ ≤ 1 := by
  unfold height
  linarith [(fixed hl hu (.inl rfl) hv θ).1.2,boundsA.2]

omit hs in
lemma outer_limit (θ : Direction) : 6 < height L u b v θ := by
  unfold height
  linarith [(fixed hl hu (.inr rfl) hv θ).1.1,boundsB.1]

omit hs in
lemma nesting : closure (solid (height L u a v)) ⊆ solid (height L u b v) := by
  intro x hx
  have i := ((profile hl hu (.inl rfl) hv).closed x).mp hx
  change ‖x‖ < height L u b v (dir x)
  linarith [inner_limit hl hu hv (dir x),outer_limit hl hu hv (dir x)]

omit hs in
lemma separated : Gap (frontier (solid (height L u a v))) (frontier (solid (height L u b v))) := by
  refine ⟨5,by norm_num,fun x hx y hy => ?_⟩
  rw [norm_sub_rev]
  linarith [((profile hl hu (.inl rfl) hv).edge x).mp hx,
    ((profile hl hu (.inr rfl) hv).edge y).mp hy,
    inner_limit hl hu hv (dir x),outer_limit hl hu hv (dir y),norm_sub_norm_le y x]

end Deform
end Central
end SingleWave.Physics

import SFF.WallLinear
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _

variable {L u s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)

open Classical in
def reduced (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (v : Modes) :
    C(Direction,ℝ) :=
  if hv : Small v then ⟨rest L u s v,rest_c hl hs continuous_const continuous_const continuous_id
    (fun _ => hu) (fun _ => hv)⟩ else 0

lemma small_zero : Small 0 := by norm_num [Small,cost]
lemma neighborhood : ∀ᶠ v : Modes in 𝓝 0, Small v := by
  have k : Continuous cost := by unfold cost;fun_prop
  have h : ∀ᶠ v in 𝓝 (0:Modes), cost v < 1/32 :=
    k.continuousAt.eventually (gt_mem_nhds (show cost 0 < 1/32 by norm_num [cost]))
  exact h.mono fun _ t => t.le

include hl hu hs
lemma reduced_val (hv : Small v) (θ : Direction) : reduced hl hu hs v θ = rest L u s v θ := by
  rw [reduced,dif_pos hv]
  rfl

lemma reduced_zero : reduced hl hu hs 0 = 0 := by
  obtain ⟨K,_,h⟩ := first_variation
  apply ContinuousMap.ext
  intro θ
  rw [reduced_val hl hu hs small_zero]
  have g := h hl hu hs small_zero θ
  have b : firstRest L u s 0 θ = 0 :=
    congrArg (fun z : C(Direction,ℝ) => z θ) (map_zero (variation hl hs u))
  simpa [cost,b] using g

lemma derivative_value (v : Modes) (θ : Direction) :
    derivative hl hu hs v θ = firstRest L u s v θ := rfl

theorem reduced_deriv : HasFDerivAt (reduced hl hu hs) (derivative hl hu hs) 0 := by
  obtain ⟨K,p,h⟩ := first_variation
  rw [hasFDerivAt_iff_isLittleO_nhds_zero,Asymptotics.isLittleO_iff]
  intro ε he
  let M := K*(10*Real.exp (10^2/6))^2
  have pos : 0 < M := by unfold M;positivity
  filter_upwards [neighborhood,ball_mem_nhds (0:Modes) (div_pos he pos)] with y hy t
  rw [mem_ball,dist_zero_right,lt_div_iff₀' pos] at t
  rw [zero_add,reduced_zero,sub_zero]
  refine (ContinuousMap.norm_le _ (by positivity)).mpr fun θ => ?_
  rw [ContinuousMap.sub_apply,reduced_val hl hu hs hy,derivative_value,Real.norm_eq_abs]
  exact (h hl hu hs hy θ).trans ((show K*cost y^2 = M*‖y‖*‖y‖ by unfold M cost;ring).trans_le
    (mul_le_mul_of_nonneg_right t.le (norm_nonneg _)))

omit hs in
theorem both_derivatives :
    HasFDerivAt (fun w => (reduced hl hu (.inl rfl) w,reduced hl hu (.inr rfl) w))
      ((derivative hl hu (.inl rfl)).prod (derivative hl hu (.inr rfl))) 0 :=
  (reduced_deriv hl hu (.inl rfl)).prodMk (reduced_deriv hl hu (.inr rfl))

end Deform
end Central
end SingleWave.Physics

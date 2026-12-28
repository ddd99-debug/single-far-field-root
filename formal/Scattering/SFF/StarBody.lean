import SFF.StarDirection
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def solid (f : Direction → ℝ) : Body := {x | ‖x‖ < f (dir x)}

structure Profile (f : Direction → ℝ) : Prop where
  cont : Continuous f
  lo : ∀ θ, 2/5 ≤ f θ
  hi : ∀ θ, f θ ≤ 8

lemma cont_scale {g : Direction → ℝ} (cg : Continuous g) (h : ∀ θ, |g θ| ≤ 8) :
    Continuous (fun x => g (dir x) • x) := by
  refine continuous_iff_continuousAt.mpr fun x => ?_
  by_cases e : x = 0
  · subst x
    rw [ContinuousAt,smul_zero,tendsto_zero_iff_norm_tendsto_zero]
    have t := (continuousAt_id (x:=(0:Space))).norm.tendsto.const_mul (8:ℝ)
    simp only [id_eq,norm_zero,mul_zero] at t
    exact squeeze_zero (fun _ => norm_nonneg _) (fun x => by
      rw [norm_smul,Real.norm_eq_abs]
      exact mul_le_mul_of_nonneg_right (h _) (norm_nonneg _)) t
  exact (cg.continuousAt.comp (dir_con e)).smul continuousAt_id

namespace Profile
variable {f : Direction → ℝ} (p : Profile f)
include p

lemma pos (θ : Direction) : 0 < f θ := by linarith [p.lo θ]
lemma core : (0:Space) ∈ solid f := by
  change ‖(0:Space)‖ < _
  rw [norm_zero]
  exact p.pos _

def chart (p : Profile f) : Space ≃ₜ Space where
  toFun x := (f (dir x))⁻¹ • x
  invFun x := f (dir x) • x
  left_inv x := by
    dsimp only
    rw [dir_smul (inv_pos.mpr (p.pos _)),smul_inv_smul₀ (p.pos _).ne']
  right_inv x := by
    dsimp only
    rw [dir_smul (p.pos _),inv_smul_smul₀ (p.pos _).ne']
  continuous_toFun := cont_scale (p.cont.inv₀ (fun θ => (p.pos θ).ne')) (fun θ => by
    change |(f θ)⁻¹| ≤ 8
    rw [abs_of_pos (inv_pos.mpr (p.pos θ)),inv_le_iff_one_le_mul₀ (p.pos θ)]
    linarith [p.lo θ])
  continuous_invFun := cont_scale p.cont (fun θ => by rw [abs_of_pos (p.pos _)];exact p.hi θ)

lemma radius (x : Space) : dist (p.chart x) 0 = (f (dir x))⁻¹ * ‖x‖ := by
  rw [dist_zero_right]
  change ‖(f (dir x))⁻¹ • x‖ = _
  rw [norm_smul,Real.norm_eq_abs,abs_of_pos (inv_pos.mpr (p.pos _))]

lemma pre : solid f = p.chart ⁻¹' ball (0:Space) 1 := by
  ext x
  rw [mem_preimage,mem_ball,p.radius,inv_mul_lt_iff₀ (p.pos _),mul_one]
  rfl

theorem like : BallLike (solid f) := ⟨p.chart,p.pre⟩

lemma edge (x : Space) : x ∈ frontier (solid f) ↔ ‖x‖ = f (dir x) := by
  rw [p.pre,← p.chart.preimage_frontier,frontier_ball (0:Space) one_ne_zero,
    mem_preimage,mem_sphere,p.radius,inv_mul_eq_div,div_eq_iff (p.pos _).ne',one_mul]

lemma closed (x : Space) : x ∈ closure (solid f) ↔ ‖x‖ ≤ f (dir x) := by
  rw [p.pre,← p.chart.preimage_closure,closure_ball (0:Space) one_ne_zero,
    mem_preimage,mem_closedBall,p.radius,inv_mul_le_iff₀ (p.pos _),mul_one]

lemma graph : frontier (solid f) = range (fun θ => f θ • θ.val) := by
  ext x
  rw [p.edge]
  constructor
  · exact fun hx => ⟨dir x,by dsimp only;rw [← hx,polar]⟩
  · rintro ⟨θ,rfl⟩
    rw [dir_ray (p.pos θ)]
    simp [norm_smul,θ.property,abs_of_pos (p.pos θ)]

end Profile

end Deform
end Central
end SingleWave.Physics

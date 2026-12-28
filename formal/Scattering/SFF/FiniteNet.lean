import SFF.PhysicalLayer
import Mathlib.Analysis.Normed.Module.HahnBanach
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric
variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
  (W : Submodule ℂ E) (K : E →L[ℂ] E)
  (k : IsCompactOperator K) (h : ∀ x, x - K x ∈ W)

include k h in
lemma net :
    ∃ F : Submodule ℂ E, FiniteDimensional ℂ F ∧ F ≤ W ∧
      ∀ x ∈ W.topologicalClosure, ∃ y ∈ F, ‖K x - y‖ ≤ 1/2 * ‖x‖ := by
  let V := W.topologicalClosure
  have a (x) (hx : x ∈ V) : K x ∈ V := by
    simpa using V.sub_mem hx (show x - K x ∈ V from subset_closure (h x))
  let s := K '' (closedBall 0 1 ∩ (V : Set E))
  obtain ⟨Q,c,b⟩ := k.image_closedBall_subset_compact 1
  have t : TotallyBounded s := c.totallyBounded.subset
    ((image_mono inter_subset_left).trans b)
  obtain ⟨T,pt,ft,ct⟩ := finite_approx_of_totallyBounded t (1/4) (by norm_num)
  have pp (y : T) : ∃ z ∈ W, dist y.val z < 1/4 := by
    obtain ⟨x,hx,e⟩ := pt y.property
    exact Metric.mem_closure_iff.mp (show y.val ∈ closure (W : Set E) from e ▸ a x hx.2)
      (1/4) (by norm_num)
  choose f hf d using pp
  let := ft.fintype
  let F := Submodule.span ℂ (range f)
  have ff : FiniteDimensional ℂ F := FiniteDimensional.span_of_finite ℂ (finite_range f)
  refine ⟨F,ff,Submodule.span_le.mpr (by rintro z ⟨x,rfl⟩; exact hf x),fun x hx => ?_⟩
  by_cases z : x = 0
  · exact ⟨0,F.zero_mem,by simp [z]⟩
  have p := norm_pos_iff.mpr z
  let r : ℂ := ↑‖x‖
  have nr : ‖r‖ = ‖x‖ := by simp [r]
  have b : K (r⁻¹ • x) ∈ s := by
    refine ⟨_,⟨?_,V.smul_mem _ hx⟩,rfl⟩
    rw [mem_closedBall,dist_zero_right,norm_smul,norm_inv,nr,inv_mul_cancel₀ p.ne']
  obtain ⟨y,hy,e⟩ := mem_iUnion₂.mp (ct b)
  let j : T := ⟨y,hy⟩
  have v := dist_triangle (K (r⁻¹ • x)) y (f j)
  have d' : dist y (f j) < 1/4 := d j
  rw [mem_ball] at e
  have m : ‖K (r⁻¹ • x) - f j‖ ≤ 1/2 := by rw [← dist_eq_norm];linarith
  refine ⟨r • f j,F.smul_mem _ (Submodule.subset_span (mem_range_self j)),?_⟩
  have g : r ≠ 0 := norm_ne_zero_iff.mp (nr.trans_ne p.ne')
  calc
    _ = ‖r • (K (r⁻¹ • x) - f j)‖ := by rw [smul_sub,map_smul,smul_inv_smul₀ g]
    _ ≤ _ := by rw [norm_smul,nr,mul_comm];exact mul_le_mul_of_nonneg_right m p.le

end Duality
end Toroidal
end SingleWave.Physics

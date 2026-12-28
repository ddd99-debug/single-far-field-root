import SFF.BoundedSplit
import SFF.LinearLayer
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

/-- A single linear choice valid on every compact observation set. Only
    the bound, not the solution map, depends on the observation set. -/
structure Stable where
  T : attainable D →ₗ[ℂ] Wave × Pattern
  physical : ∀ σ : attainable D, lifts D σ.val (T σ)
  bound : ∀ {U : Body}, IsCompact U → U ⊆ Exterior D.body →
    ∃ M : ℝ, 0 ≤ M ∧ ∀ σ : attainable D, ∀ x ∈ U, ‖(T σ).1 x‖ ≤ M * ‖σ‖

set_option maxSynthPendingDepth 16 in
theorem stable_response : Nonempty (Stable D) := by
  obtain ⟨F,ff,fw,A,e⟩ := bounded_split D
  obtain ⟨S,h⟩ := select D
  let B := (attainable D).subtypeL - D.equation.comp A
  have s (σ) : B σ ∈ F := e σ
  let T := (layerPair D).comp A.toLinearMap + S.comp B.toLinearMap
  refine ⟨⟨T,fun σ => ?_,fun {U} c u => ?_⟩⟩
  · obtain ⟨p,g,t⟩ := h _ (fw (s σ))
    refine ⟨add (bounded D) (D.radiation (A σ)) p,
      symm_add (invariant_wave D (A σ)) g,fun z => ?_⟩
    change D.outgoing (A σ) (D.surface z) + (S (B σ)).1 (D.surface z) = _
    have k : D.surface z ∈ frontier D.body := by rw [← D.support];exact mem_range_self z
    rw [t,D.jump _ k,D.boundary_value_at]
    exact add_sub_cancel _ _
  obtain ⟨a,pa,r⟩ := layer_bound D c u
  obtain ⟨b,pb,t⟩ := selected_bound D F fw h c u
  refine ⟨a*‖A‖+b*‖B‖,by positivity,fun σ x hx => ?_⟩
  change ‖D.outgoing (A σ) x + (S (B σ)).1 x‖ ≤ _
  rw [add_mul,mul_assoc,mul_assoc]
  exact (norm_add_le _ _).trans (add_le_add ((r _ _ hx).trans
    (mul_le_mul_of_nonneg_left (A.le_opNorm σ) pa))
    ((t _ (s σ) _ hx).trans (mul_le_mul_of_nonneg_left (B.le_opNorm σ) pb)))

end Duality
end Toroidal
end SingleWave.Physics

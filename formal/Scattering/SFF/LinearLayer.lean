import SFF.TraceKernel
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

def layerPair : Density N →ₗ[ℂ] Wave × Pattern where
  toFun τ := (D.waveMap τ,D.pattern τ)
  map_add' σ τ := by
    apply Prod.ext
    · exact map_add D.waveMap σ τ
    · apply Energy.General.same_far one_pos (bounded D) D.body_open
        (D.radiation (σ+τ)) (add (bounded D) (D.radiation σ) (D.radiation τ))
      exact fun x _ => congrFun (map_add D.waveMap σ τ) x
  map_smul' c σ := by
    apply Prod.ext
    · exact map_smul D.waveMap c σ
    · apply Energy.General.same_far one_pos (bounded D) D.body_open
        (D.radiation (c • σ)) (scale (bounded D) (D.radiation σ) c)
      exact fun x _ => congrFun (map_smul D.waveMap c σ) x

set_option maxSynthPendingDepth 16 in
theorem selected_bound (F : Submodule ℂ (Density N)) [FiniteDimensional ℂ F]
    (w : F ≤ attainable D)
    {T : Density N →ₗ[ℂ] Wave × Pattern} (h : ∀ σ ∈ attainable D, lifts D σ (T σ))
    (c : IsCompact U) (u : U ⊆ Exterior D.body) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ σ ∈ F, ∀ x ∈ U, ‖(T σ).1 x‖ ≤ M*‖σ‖ := by
  let : CompactSpace U := isCompact_iff_compactSpace.mp c
  let Q : F →ₗ[ℂ] C(U,ℂ) := {
    toFun := fun σ => ⟨fun x => (T σ.val).1 x.val, continuousOn_iff_continuous_domRestrict.mp
      ((h _ (w σ.property)).1.trace.mono (u.trans (compl_subset_compl.mpr subset_closure)))⟩
    map_add' := by intro a b;apply ContinuousMap.ext;intro x;change (T (a.val+b.val)).1 x.val = ((T a.val).1 + (T b.val).1) x.val; rw [map_add];rfl
    map_smul' := by intro a b;apply ContinuousMap.ext;intro x;change (T (a • b.val)).1 x.val = (a • (T b.val).1) x.val;rw [map_smul];rfl }
  have q := LinearMap.continuous_of_finiteDimensional (𝕜:=ℂ) (E:=↥F) (F':=C(U,ℂ)) Q
  let A : F →L[ℂ] C(U,ℂ) := ⟨Q,q⟩
  refine ⟨‖A‖,norm_nonneg _,fun σ hσ x hx => ?_⟩
  let z : F := ⟨σ,hσ⟩
  exact ((A z).norm_coe_le_norm ⟨x,hx⟩).trans (A.le_opNorm z)

end Duality
end Toroidal
end SingleWave.Physics

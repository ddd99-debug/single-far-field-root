import SFF.TraceDecomposition
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

def lifts (σ : Density N) (p : Wave × Pattern) :=
  ExteriorWave 1 D.body p.1 p.2 ∧ axialSymm D.body p.1 ∧
    ∀ t : Param N, p.1 (D.surface t) = σ t.1 t.2.1

theorem select :
    ∃ T : Density N →ₗ[ℂ] Wave × Pattern, ∀ σ ∈ attainable D, lifts D σ (T σ) := by
  obtain ⟨S,h⟩ := section_exists D
  refine ⟨S.comp (-D.boundary),fun σ hσ => ?_⟩
  have m : (-D.boundary) σ ∈ loads D := by
    obtain ⟨w,f,e,g,b⟩ := hσ
    refine (feasible D _).mpr ⟨(w,f),e,g,?_⟩
    rw [← D.support]
    rintro _ ⟨p,rfl⟩
    rw [LinearMap.neg_apply,Pi.neg_apply,neg_neg,D.boundary_value_at]
    exact b p
  obtain ⟨e,g,b⟩ := h _ m
  refine ⟨e,g,fun t => ?_⟩
  have k := b (D.surface t) (by rw [← D.support];exact mem_range_self t)
  rw [LinearMap.neg_apply,Pi.neg_apply,neg_neg,D.boundary_value_at] at k
  exact k

set_option maxSynthPendingDepth 16 in
theorem finite_bound (F : Submodule ℂ (Density N)) [FiniteDimensional ℂ F]
    (w : F ≤ attainable D) (c : IsCompact U) (u : U ⊆ Exterior D.body) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ σ ∈ F, ∃ p, lifts D σ p ∧ ∀ x ∈ U, ‖p.1 x‖ ≤ M*‖σ‖ := by
  obtain ⟨T,h⟩ := select D
  let : CompactSpace U := isCompact_iff_compactSpace.mp c
  let Q : F →ₗ[ℂ] C(U,ℂ) := {
    toFun := fun σ => ⟨fun x => (T σ.val).1 x.val, continuousOn_iff_continuous_domRestrict.mp
      ((h _ (w σ.property)).1.trace.mono (u.trans (compl_subset_compl.mpr subset_closure)))⟩
    map_add' := by intro a b;apply ContinuousMap.ext;intro x;change (T (a.val+b.val)).1 x.val = ((T a.val).1 + (T b.val).1) x.val; rw [map_add];rfl
    map_smul' := by intro a b;apply ContinuousMap.ext;intro x;change (T (a • b.val)).1 x.val = (a • (T b.val).1) x.val;rw [map_smul];rfl }
  have q := LinearMap.continuous_of_finiteDimensional (𝕜:=ℂ) (E:=↥F) (F':=C(U,ℂ)) Q
  let A : F →L[ℂ] C(U,ℂ) := ⟨Q,q⟩
  refine ⟨‖A‖,norm_nonneg _,fun σ hσ => ⟨T σ,h σ (w hσ),fun x hx => ?_⟩⟩
  let z : F := ⟨σ,hσ⟩
  exact ((A z).norm_coe_le_norm ⟨x,hx⟩).trans (A.le_opNorm z)

end Duality
end Toroidal
end SingleWave.Physics

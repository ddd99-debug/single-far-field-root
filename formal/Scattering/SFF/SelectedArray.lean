import SFF.PhysicalLoads
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

def Estimate (C : Body) (S : SolutionMap) (U : Body) (M : ℝ) (q : Wave) :=
  ∀ A : ℝ, 0 ≤ A → (∀ x ∈ frontier C, ‖q x‖ ≤ A) → ∀ x ∈ U, ‖(S q).1 x‖ ≤ M*A

set_option maxSynthPendingDepth 16 in
theorem selected_array :
    ∃ S : SolutionMap, (∀ q ∈ admissibleLoads D, Response D.body q (S q)) ∧
    ∀ U : Body, IsCompact U → U ⊆ Exterior D.body → ∃ M : ℝ, 0 ≤ M ∧
      ∀ q ∈ admissibleLoads D, Estimate D.body S U M q := by
  obtain ⟨s⟩ := stable_response D
  let W := attainable D
  have z : LinearMap.ker W.subtype = ⊥ := by
    rw [LinearMap.ker_eq_bot]
    exact W.subtype_injective
  obtain ⟨J,j⟩ := W.subtype.exists_leftInverse_of_injective z
  let S := s.T.comp (J.comp (-D.restrictLoad))
  have v (q : Wave) (σ : Density N) (m : σ ∈ W)
      (t : ∀ p : Param N, q (D.surface p) = σ p.1 p.2.1) :
      S q = s.T ⟨-σ,W.neg_mem m⟩ := by
    rw [show S q = s.T (J (-(D.restrictLoad q))) from rfl,(D.restrict_actual t).1]
    exact congrArg s.T (DFunLike.congr_fun j ⟨-σ,W.neg_mem m⟩)
  refine ⟨S,?_,?_⟩
  · rintro q ⟨σ,m,t⟩
    rw [v q σ m t]
    obtain ⟨a,b,e⟩ := s.physical ⟨-σ,W.neg_mem m⟩
    refine ⟨a,b,?_⟩
    rw [← D.support]
    rintro _ ⟨p,rfl⟩
    rw [e,t]
    rfl
  intro U c u
  obtain ⟨M,p,h⟩ := s.bound c u
  refine ⟨M,p,?_⟩
  rintro q ⟨σ,m,t⟩ A ha g x hx
  rw [v q σ m t]
  apply (h _ x hx).trans
  apply mul_le_mul_of_nonneg_left _ p
  change ‖-σ‖ ≤ A
  rw [norm_neg,pi_norm_le_iff_of_nonneg ha]
  intro i
  refine ((σ i).norm_le ha).mpr fun y => ?_
  have a := g _ (show D.surface (i,y,0) ∈ frontier D.body by
    rw [← D.support];exact mem_range_self _)
  rw [t] at a
  exact a

end Duality
end Toroidal
end SingleWave.Physics

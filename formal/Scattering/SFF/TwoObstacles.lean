import SFF.CoupledResidual
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open Toroidal.Duality RingArray
variable {C : Body} {L u : ℝ} {v : Modes}

variable (S : Solver C) (hl : 30 ≤ L) (hu : u ∈ parameter) (hv : Small v)
    (sh : Shape axis (material L u a v) (material L u b v) C)
include hl hu hv sh

/-- The plane-wave boundary condition for the actual physical superposition
    is exactly the pair of complex equations below. All noncentral boundary
    conditions and both exterior PDEs are discharged inside the proof. -/
theorem simultaneous_iff (χ : ℝ) :
    (Solves 1 axis (material L u a v ∪ C) (trial S u χ) (trialFar S u χ) ∧
     Solves 1 axis (material L u b v ∪ C) (trial S u χ) (trialFar S u χ)) ↔
    ((∀ θ, defect S L u χ a v θ = 0) ∧ (∀ θ, defect S L u χ b v θ = 0)) := by
  constructor
  · rintro ⟨f,g⟩
    constructor
    · intro θ
      rw [← wall_trace S hl hu hv (.inl rfl)]
      exact f.2 _ (edge_in hl hu hv sh (.inl rfl) θ)
    intro θ
    rw [← wall_trace S hl hu hv (.inr rfl)]
    exact g.2 _ (edge_in hl hu hv sh (.inr rfl) θ)
  · rintro ⟨e,f⟩
    have j {s : ℝ} (hs : s = a ∨ s = b) (q : ∀ θ, defect S L u χ s v θ = 0) :
        ∀ x ∈ frontier (material L u s v ∪ C), plane 1 axis x + trial S u χ x = 0 := by
      intro x hx
      rcases frontier_union_subset _ _ hx with m|m
      · have t := m.1
        rw [material,(profile hl hu hs hv).graph] at t
        obtain ⟨θ,rfl⟩ := t
        exact (wall_trace S hl hu hv hs χ θ).trans (q θ)
      exact remote S u χ x m.2
    obtain ⟨a,b⟩ := common_wave S hl hu hv sh χ
    exact ⟨⟨a,j (.inl rfl) e⟩,⟨b,j (.inr rfl) f⟩⟩

theorem at_zero (χ : ℝ) (e : ∀ θ, defect S L u χ a v θ = 0)
    (f : ∀ θ, defect S L u χ b v θ = 0) : MainStatement := by
  obtain ⟨p,q⟩ := (simultaneous_iff S hl hu hv sh χ).mpr ⟨e,f⟩
  have j : Witness 1 axis := ⟨_,_,_,sh,sh.distinct,_,_,p,q⟩
  exact fun k hk d => (j.rescale k hk d).of_green hk (Energy.green k d)

end Deform
end Central
end SingleWave.Physics

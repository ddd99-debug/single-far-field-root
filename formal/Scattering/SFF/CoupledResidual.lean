import SFF.CoupledGeometry
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open Toroidal.Duality RingArray
variable {C : Body} {L u : ℝ} {v : Modes}

variable (S : Solver C)

def returnField (u χ : ℝ) : Wave := S.returned (plane 1 axis + w 0 axis u χ)
def trial (u χ : ℝ) := w 0 axis u χ + returnField S u χ
def trialFar (u χ : ℝ) := farSeed 0 axis u χ + (S.S (plane 1 axis + w 0 axis u χ)).2

/-- The actual complex discrepancy at the moving wall. The two summands
    are illumination error and the remaining trace after real elimination. -/
def defect (L u χ s : ℝ) (v : Modes) (θ : Direction) :=
  let x := site L u s v θ
  (plane 1 axis x + returnField S u χ x - load L u χ v x)
    + phase χ * ζ u * rest L u s v θ

theorem remote (u χ : ℝ) (x : Space) (hx : x ∈ frontier C) :
    plane 1 axis x + trial S u χ x = 0 := by
  have a : returnField S u χ x = -(plane 1 axis x + w 0 axis u χ x) :=
    (S.original u χ).2.2 x hx
  rw [trial,Pi.add_apply,a]
  abel

variable (hl : 30 ≤ L) (hu : u ∈ parameter) (hv : Small v)
    (sh : Shape axis (material L u a v) (material L u b v) C)
include hl hu hv

theorem wall_trace {s : ℝ} (hs : s = a ∨ s = b) (χ : ℝ) (θ : Direction) :
    plane 1 axis (site L u s v θ) + trial S u χ (site L u s v θ) =
      defect S L u χ s v θ := by
  unfold defect
  rw [← exact_trace hl hu hs hv θ χ,trial,Pi.add_apply]
  abel

include sh
theorem common_wave (χ : ℝ) :
    ExteriorWave 1 (material L u a v ∪ C) (trial S u χ) (trialFar S u χ) ∧
    ExteriorWave 1 (material L u b v ∪ C) (trial S u χ) (trialFar S u χ) := by
  have e := (outgoing hl hu (.inl rfl) hv χ).add (S.original u χ).1
    (sh.first.bounded.subset subset_union_left) (sh.first.bounded.subset subset_union_right)
  exact ⟨e,e.restrict (union_subset_union (subset_trans subset_closure sh.nested) (Subset.refl _))⟩

lemma edge_in {s : ℝ} (hs : s = a ∨ s = b) (θ : Direction) :
    site L u s v θ ∈ frontier (material L u s v ∪ C) := by
  have h : site L u s v θ ∈ frontier (material L u s v) := by
    rw [material,(profile hl hu hs hv).graph]
    exact mem_range_self θ
  have p : closure (material L u s v) ⊆ closure (material L u b v) := by
    rcases hs with rfl|rfl
    · exact sh.nested.trans subset_closure
    exact Subset.refl _
  have q : site L u s v θ ∉ C :=
    fun g => disjoint_left.mp sh.remote.disjoint (p h.1) (subset_closure g)
  have o : IsOpen (material L u s v) := (profile hl hu hs hv).like.open_nonempty.1
  rw [(o.union sh.rings.open_nonempty.1).frontier_eq]
  rw [o.frontier_eq] at h
  exact ⟨closure_mono subset_union_left h.1,fun z => Or.elim z h.2 q⟩

end Deform
end Central
end SingleWave.Physics

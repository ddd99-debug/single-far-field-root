import AxialFields
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open RingArray Toroidal.Duality

def adjusted (u χ : ℝ) (q : Wave) := w 0 axis u χ + q
def fullField {C : Body} (S : Solver C) (u χ : ℝ) (q : Wave) :=
  adjusted u χ q + S.returned (plane 1 axis + adjusted u χ q)

def coupled (C : Body) (S : Solver C) (L u χ : ℝ) (v : Modes) (q : Wave) :=
  let A := material L u a v
  let B := material L u b v
  let V := fullField S u χ q
  Shape axis A B C ∧ (∃ f, ExteriorWave 1 (A ∪ C) V f ∧ ExteriorWave 1 (B ∪ C) V f) ∧
  (∀ x ∈ frontier C, plane 1 axis x + V x = 0) ∧
  (∀ x, V x = trial S u χ x + (q x + S.returned q x))

lemma assemble_correction {C : Body} {L u : ℝ} {v : Modes}
    (S : Solver C) (p : ∀ q, inClass C q → Toroidal.Duality.Response C q (S.S q))
    (hl : 30 ≤ L) (hu : u ∈ parameter) (hv : Small v)
    (s : Shape axis (material L u a v) (material L u b v) C)
    (χ : ℝ) (q : Wave) (m : q ∈ emission ⊓ generated) :
    coupled C S L u χ v q := by
  have k : adjusted u χ q ∈ emission ⊓ generated :=
    (emission ⊓ generated).add_mem (wave_mem u χ) m
  have r : plane 1 axis ∈ sources := Submodule.subset_span (.inl rfl)
  have g := p (plane 1 axis + adjusted u χ q)
    (Or.inl (generated.add_mem ((show sources ≤ generated from le_sup_left) r) k.2))
  obtain ⟨f,h⟩ := k.1
  have o : Toroidal.Duality.core ⊆ material L u a v := by
    intro x hx
    rw [Toroidal.Duality.core,mem_ball,dist_zero_right] at hx
    exact lt_of_lt_of_le hx ((profile hl hu (.inl rfl) hv).lo _)
  have e := (h.restrict o).add g.1
    (s.first.bounded.subset subset_union_left) (s.first.bounded.subset subset_union_right)
  refine ⟨s,⟨_,e,e.restrict (union_subset_union (subset_trans subset_closure s.nested)
    (Subset.refl _))⟩,fun x hx => ?_,fun x => ?_⟩
  · have y : S.returned (plane 1 axis + adjusted u χ q) x =
        -(plane 1 axis + adjusted u χ q) x := g.2.2 _ hx
    change plane 1 axis x + fullField S u χ q x = 0
    rw [fullField,Pi.add_apply,y,Pi.add_apply,← add_assoc,add_neg_cancel]
  simp only [fullField,adjusted,trial,returnField,map_add,Pi.add_apply]
  abel

theorem all_corrections {J : Type} [Fintype J] [Nonempty J] {β : J → ℝ} {B : ℝ}
    (P : Plan β B) :
    ∀ᶠ R : ℝ in atTop, ∀ z, ∃ S : Solver (P.union axis R z),
    (∀ U : Body, IsCompact U → U ⊆ Exterior (P.union axis R z) → ∃ M : ℝ, 0 ≤ M ∧
      ∀ q, inClass (P.union axis R z) q → Estimate (P.union axis R z) S.S U M q) ∧
    ∀ L : ℝ, 30 ≤ L → ∀ u ∈ parameter, ∀ v : Modes, Small v →
      ∀ χ : ℝ, ∀ q ∈ emitters, coupled (P.union axis R z) S L u χ v q := by
  filter_upwards [all_shapes P,P.geometry axis 8] with R g r
  intro z
  obtain ⟨S,h,t⟩ := all_orders (r z).1
  exact ⟨S,t,fun L hl u hu v hv χ q m =>
    assemble_correction S h hl hu hv (g z L hl u hu v hv) χ q (emitted m)⟩

end Deform
end Central
end SingleWave.Physics

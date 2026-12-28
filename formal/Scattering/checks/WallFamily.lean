import ResonantRepair
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open Toroidal.Duality RingArray
variable {L u t : ℝ} (hl : 30 ≤ L) (hu : u ∈ parameter)

include hl hu
theorem resonant_family :
    ∀ᶠ t : ℝ in 𝓝 0, ∀ χ : ℝ,
      let v := perturb u t
      let W := adjusted u χ (repair u t χ)
      Small v ∧ repair u t χ ∈ emitters ∧
      (t ≠ 0 → ∀ x ∈ frontier (material L u a v), load L u χ v x + w 0 axis u χ x ≠ 0) ∧
      (∃ f, ExteriorWave 1 (material L u a v) W f ∧ ExteriorWave 1 (material L u b v) W f) ∧
      (∀ x ∈ walls L u v, load L u χ v x + W x = 0) := by
  filter_upwards [small_path u] with t h
  intro χ
  refine ⟨h,repair_mem _ _ _,?_,?_,?_⟩
  · intro ht x hx
    rw [material,(profile hl hu (.inl rfl) h).graph] at hx
    obtain ⟨θ,rfl⟩ := hx
    exact nonzero_inner hl hu h ht χ θ
  · have k := (emission ⊓ generated).add_mem (wave_mem u χ) (emitted (repair_mem u t χ))
    obtain ⟨f,g⟩ := k.1
    have o {s : ℝ} (hs : s = a ∨ s = b) :
        Toroidal.Duality.core ⊆ material L u s (perturb u t) := by
      intro x hx
      rw [Toroidal.Duality.core,mem_ball,dist_zero_right] at hx
      exact lt_of_lt_of_le hx ((profile hl hu hs h).lo _)
    exact ⟨f,g.restrict (o (.inl rfl)),g.restrict (o (.inr rfl))⟩
  rintro x (hx|hx)
  · rw [material,(profile hl hu (.inl rfl) h).graph] at hx
    obtain ⟨θ,rfl⟩ := hx
    exact repaired hl hu (.inl rfl) h χ θ
  rw [material,(profile hl hu (.inr rfl) h).graph] at hx
  obtain ⟨θ,rfl⟩ := hx
  exact repaired hl hu (.inr rfl) h χ θ

theorem feedback_residual {J : Type} [Fintype J] [Nonempty J] {β : J → ℝ} {B : ℝ}
    (P : Plan β B) :
    ∀ᶠ R : ℝ in atTop, ∀ z, ∃ S : Solver (P.union axis R z), ∀ᶠ t : ℝ in 𝓝 0, ∀ χ : ℝ,
      let v := perturb u t
      let G := repair u t χ
      coupled (P.union axis R z) S L u χ v G ∧
      ∀ x ∈ walls L u v, plane 1 axis x + fullField S u χ G x =
        plane 1 axis x + S.returned (plane 1 axis + adjusted u χ G) x - load L u χ v x := by
  filter_upwards [all_corrections P] with R g
  intro z
  obtain ⟨S,_,h⟩ := g z
  refine ⟨S,?_⟩
  filter_upwards [resonant_family hl hu] with t e
  intro χ
  obtain ⟨s,m,_,_,zero⟩ := e χ
  refine ⟨h L hl u hu _ s χ _ m,fun x hx => ?_⟩
  have j := eq_neg_of_add_eq_zero_right (zero x hx)
  rw [fullField,Pi.add_apply,j]
  abel

end Deform
end Central
end SingleWave.Physics

import SFF.IncidentBound
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics.Toroidal.Duality
namespace Decay
open Seed Metric

open RingArray
variable {J : Type} [Fintype J] {β : J → ℝ} {B : ℝ} (P : Plan β B)

lemma far_sites : ∀ᶠ R : ℝ in atTop, ∀ z, ∀ y ∈ closure (P.union axis R z),
    R/2 ≤ ‖y‖ := by
  obtain ⟨M,e⟩ := P.offsets
  filter_upwards [P.sites 0,eventually_ge_atTop (2*(M+Disk.h)),eventually_ge_atTop (0:ℝ)]
    with R w t p
  intro z y hy
  rw [Plan.union,closure_iUnion_of_finite] at hy
  obtain ⟨i,hi⟩ := mem_iUnion.mp hy
  have u : 1 ≤ P.κ i := by simp [Plan.κ]
  linarith only [t,le_mul_of_one_le_left p u,(abs_le.mp (e R p i z)).1,
    (abs_le.mp (within Disk.radius.1 ((w z).1 i).1 hi)).1]

theorem load_decay (H : ℝ) : ∃ A : ℝ, 0 < A ∧ ∀ᶠ R : ℝ in atTop,
    ∀ z, ∀ u ∈ parameter, ∀ χ : ℝ, ∀ c : ℂ, ‖c‖ ≤ H →
      ∀ y ∈ closure (P.union axis R z), ‖controlled u χ c y‖ ≤ A / R := by
  obtain ⟨K,k,b⟩ := incident_bound H
  refine ⟨2*K,by positivity,?_⟩
  filter_upwards [far_sites P,eventually_ge_atTop (2:ℝ)] with R r p
  intro z u hu χ c hc x hx
  have e := r z x hx
  have t : 1 ≤ ‖x‖ := by linarith
  refine (b u hu χ c hc x t).trans ?_
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith

end Decay
end SingleWave.Physics.Toroidal.Duality

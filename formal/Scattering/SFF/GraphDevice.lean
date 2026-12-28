import SFF.AnalyticLimit
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def material (L u s : ℝ) (v : Modes) := solid (height L u s v)
def walls (L u : ℝ) (v : Modes) :=
  frontier (material L u a v) ∪ frontier (material L u b v)

variable {L u s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)
include hl hu hs hv

theorem analytic_wall : Wall (material L u s v) :=
  (profile hl hu hs hv).analytic (fun _ hx => Collar.analytic_height hl hu hs hv hx)

theorem outgoing (χ : ℝ) :
    ExteriorWave 1 (material L u s v) (w 0 axis u χ) (farSeed 0 axis u χ) :=
  (seed_exterior _ _ _ _).restrict (singleton_subset_iff.mpr (profile hl hu hs hv).core)

lemma confined {x : Space} (hx : x ∈ closure (material L u s v)) : ‖x‖ ≤ 8 :=
  (((profile hl hu hs hv).closed _).mp hx).trans (profile hl hu hs hv |>.hi _)

omit hs in
theorem convergence_on_walls (z : Modes) : Converges L z (walls L u v) := by
  apply converges_on (by linarith : 0 < L)
  rintro x (hx | hx)
  · exact (confined hl hu (.inl rfl) hv hx.1).trans (by linarith)
  exact (confined hl hu (.inr rfl) hv hx.1).trans (by linarith)

omit hs in
theorem both_iff (χ : ℝ) :
    (∀ x ∈ walls L u v, load L u χ v x + w 0 axis u χ x = 0) ↔
    (∀ θ, rest L u a v θ = 0) ∧ (∀ θ, rest L u b v θ = 0) := by
  rw [← vanishes_iff hl hu (.inl rfl) hv χ,← vanishes_iff hl hu (.inr rfl) hv χ]
  exact ⟨fun k => ⟨fun x hx => k x (.inl hx),fun x hx => k x (.inr hx)⟩,
    fun ⟨h,g⟩ x hx => Or.elim hx (h x) (g x)⟩

open RingArray
omit hl hu hs hv in
theorem all_shapes {J : Type} [Fintype J] [Nonempty J] {β : J → ℝ} {B : ℝ}
    (P : Plan β B) :
    ∀ᶠ R : ℝ in atTop, ∀ z, ∀ L : ℝ, 30 ≤ L → ∀ u ∈ parameter, ∀ v : Modes, Small v →
      Shape axis (material L u a v) (material L u b v) (P.union axis R z) := by
  filter_upwards [P.geometry axis 8] with R hr
  intro z L h u p v t
  obtain ⟨q,δ,pos,e⟩ := hr z
  refine makeShape (profile h p (.inl rfl) t).like (profile h p (.inr rfl) t).like
    (analytic_wall h p (.inl rfl) t) (analytic_wall h p (.inr rfl) t)
    (nesting h p t) (separated h p t) q ⟨δ,pos,fun x hx => e x ?_⟩
  rw [mem_closedBall,dist_zero_right]
  exact confined h p (.inr rfl) t hx

end Deform
end Central
end SingleWave.Physics

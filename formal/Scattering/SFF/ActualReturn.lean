import SFF.LoadDecay
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open Toroidal.Duality RingArray
variable {J : Type} [Fintype J] [Nonempty J] {β : J → ℝ} {B : ℝ} (P : Plan β B)

/-- A is independent of scale and phases. M is a bound for the selected
    physical solution operator at the given scale and phases only. -/
theorem actual_return (H L : ℝ) : ∃ A : ℝ, 0 < A ∧ ∀ᶠ R : ℝ in atTop, ∀ z,
    ∃ S : Solver (P.union axis R z), ∃ M : ℝ, 0 ≤ M ∧
      (∀ q, permitted (P.union axis R z) q →
        Estimate (P.union axis R z) S.S (closedBall 0 L) M q) ∧
      (∀ u ∈ parameter, ∀ χ : ℝ, ∀ c : ℂ, ‖c‖ ≤ H →
        (∀ y ∈ closure (P.union axis R z), ‖controlled u χ c y‖ ≤ A / R) ∧
        (∀ x ∈ closedBall (0:Space) L, ‖S.returned (controlled u χ c) x‖ ≤ M * (A / R))) ∧
      (∀ l : ℝ, 30 ≤ l → ∀ u ∈ parameter, ∀ v : Modes, Small v →
        Shape axis (material l u a v) (material l u b v) (P.union axis R z)) := by
  obtain ⟨A,k,h⟩ := Decay.load_decay P H
  refine ⟨A,k,?_⟩
  filter_upwards [P.geometry axis L,all_shapes P,h,eventually_gt_atTop (0:ℝ)] with R g s e r
  intro z
  obtain ⟨m,δ,d,t⟩ := g z
  obtain ⟨S,_,q⟩ := bounded_array m
  have o : closedBall (0:Space) L ⊆ Exterior (P.union axis R z) := by
    intro x hx a
    have := t x hx x a
    rw [sub_self,norm_zero] at this
    exact d.not_ge this
  obtain ⟨M,p,f⟩ := q _ (isCompact_closedBall _ _) o
  refine ⟨S,M,p,f,fun u hu χ c hc => ⟨e z u hu χ c hc,?_⟩,s z⟩
  have a : permitted (P.union axis R z) (controlled u χ c) := by
    left
    apply Submodule.subset_span
    exact .inr (.inl ⟨u,χ,c,rfl⟩)
  exact f _ a _ (div_nonneg k.le r.le) (fun y hy => e z u hu χ c hc y hy.1)

end Deform
end Central
end SingleWave.Physics

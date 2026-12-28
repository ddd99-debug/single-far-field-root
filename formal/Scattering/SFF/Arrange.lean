import SFF.Admissibility
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

open Real RingArray

/-- At one angle, place the phase family outside a given pair of nested
    central materials. This statement concerns the geometry and the leading
    complex coefficient. It makes no far-field or radiation assumption. -/
theorem arrange {A B : Body} (a : BallLike A) (b : BallLike B) (wa : Wall A) (wb : Wall B)
    (n : closure A ⊆ B) (m : Gap (frontier A) (frontier B))
    (d : Direction) {β : ℝ} (angle : β ∈ Ioo 0 π) {h k : ℝ} (p : 0 < h) (kp : 0 < k)
    {c : ℂ} (hc : c ≠ 0) (M : ℝ) :
    ∃ N : ℕ, 0 < N ∧ ∃ r : Fin N → ℂ → ℝ,
      (∀ i, Continuous (r i)) ∧
      (∀ z : ℂ, Shape d A B (group d β h (fun i => r i z))) ∧
      ∀ z : ℂ, ‖z‖ ≤ M → ∑ i, rot ((k*(1-cos β))*r i z)*c = z := by
  obtain ⟨L,hl⟩ := (isBounded_iff_subset_closedBall (0:Space)).mp b.bounded.closure
  obtain ⟨N,l,r,t,w,f⟩ := finite_rings d angle p kp hc M L
  refine ⟨N,l,r,t,fun z => makeShape a b wa wb n m (w z).1 ?_,f⟩
  obtain ⟨δ,hδ,g⟩ := (w z).2.2
  exact ⟨δ,hδ,fun x hx => g x (hl hx)⟩

end SingleWave

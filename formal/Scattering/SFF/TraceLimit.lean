import SFF.SelectedArray
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

theorem admissible_limit {q : Wave} (hq : ContinuousOn q (frontier D.body))
    (h : ∀ ε : ℝ, 0 < ε → ∃ g ∈ admissibleLoads D,
      ∀ x ∈ frontier D.body, ‖q x - g x‖ ≤ ε) :
    q ∈ admissibleLoads D := by
  have s (p) : D.surface p ∈ frontier D.body := by rw [← D.support];exact mem_range_self p
  let σ : Density N := fun i => ⟨fun a => q (D.surface (i,a,0)),hq.comp_continuous
    ((surface_c D).comp (continuous_const.prodMk (continuous_id.prodMk continuous_const)))
    (fun _ => s _)⟩
  refine ⟨σ,?_,?_⟩
  · apply sufficient D
    intro l v
    have t : σ ∈ closure (attainable D : Set (Density N)) := by
      apply Metric.mem_closure_iff.mpr
      intro ε he
      obtain ⟨g,⟨τ,w,a⟩,b⟩ := h _ (half_pos he)
      refine ⟨τ,w,?_⟩
      rw [dist_eq_norm]
      apply lt_of_le_of_lt _ (half_lt_self he)
      rw [pi_norm_le_iff_of_nonneg (half_pos he).le]
      intro i
      refine (((σ-τ) i).norm_le (half_pos he).le).mpr fun z => ?_
      have m := b _ (s (i,z,0))
      rw [a] at m
      exact m
    exact (closure_minimal v (isClosed_eq l.continuous continuous_const)) t
  rintro ⟨i,a,z⟩
  apply eq_of_dist_eq_zero
  apply le_antisymm _ dist_nonneg
  apply le_of_forall_pos_le_add
  intro ε he
  obtain ⟨g,⟨τ,_,k⟩,b⟩ := h _ (half_pos he)
  have r := b _ (s (i,a,z))
  have t := b _ (s (i,a,0))
  rw [k] at r t
  rw [zero_add,← add_halves ε]
  exact (dist_triangle _ (τ i a) _).trans (add_le_add
    (by rw [dist_eq_norm];exact r) (by rw [dist_comm,dist_eq_norm];exact t))

end Duality
end Toroidal
end SingleWave.Physics

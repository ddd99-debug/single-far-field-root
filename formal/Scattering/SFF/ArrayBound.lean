import SFF.TraceDecomposition
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

theorem layer_bound (c : IsCompact U) (u : U ⊆ Exterior D.body) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ σ : Density N, ∀ x ∈ U, ‖D.outgoing σ x‖ ≤ M*‖σ‖ := by
  let G (p : Space × Param N) := (p.1,D.samples 1 p.2)
  have a : Continuous G := continuous_fst.prodMk ((D.samples_c 1).comp continuous_snd)
  have k (x) (hx : x ∈ U) : x ∉ frontier D.body :=
    fun g => u hx (frontier_subset_closure g)
  have d : ContinuousOn (K ∘ G) (U ×ˢ univ) := by
    intro p hp
    have v : (G p).1 ≠ (G p).2.1 := by
      intro e
      apply k p.1 hp.1
      rw [← D.support]
      exact ⟨p.2,e.symm⟩
    exact ((kernel_joint v).continuousAt.comp a.continuousAt).continuousWithinAt
  obtain ⟨B,b⟩ := (c.prod isCompact_univ).exists_bound_of_continuousOn d
  refine ⟨|B| * (turns N).real univ, mul_nonneg (abs_nonneg _) measureReal_nonneg,?_⟩
  intro σ x hx
  rw [D.integral_field σ (k x hx),mul_right_comm]
  refine norm_integral_le_of_norm_le_const (.of_forall fun p => ?_)
  have z : D.integrand σ x p = (K ∘ G) (x,p) * σ p.1 p.2.1 := by
    simp [integrand,G,K,samples,mul_right_comm]
  rw [z,norm_mul]
  exact mul_le_mul ((b _ ⟨hx,mem_univ p⟩).trans (le_abs_self _))
    (((σ p.1).norm_coe_le_norm _).trans (norm_le_pi_norm σ p.1))
    (norm_nonneg _) (abs_nonneg _)

end Duality
end Toroidal
end SingleWave.Physics

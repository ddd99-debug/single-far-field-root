import SFF.TraceKernel
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

set_option maxSynthPendingDepth 16 in
theorem bounded_split :
    ∃ F : Submodule ℂ (Density N), FiniteDimensional ℂ F ∧ F ≤ attainable D ∧
      ∃ A : (attainable D) →L[ℂ] Density N,
        ∀ σ : attainable D, σ.val - D.equation (A σ) ∈ F := by
  obtain ⟨F,ff,fw,s⟩ := trace_split D
  obtain ⟨P,p,k⟩ := transverse D F
  choose f v g using (fun σ : attainable D => s σ.val σ.property)
  have same (σ : attainable D) (τ : Density N) (y : σ.val - D.equation τ ∈ F) :
      P (f σ) = P τ := by
    apply sub_eq_zero.mp
    rw [← map_sub]
    apply k
    rw [map_sub,show D.equation (f σ) - D.equation τ = (σ.val - D.equation τ) - (σ.val - D.equation (f σ)) by abel]
    exact F.sub_mem y (g σ)
  let A : (attainable D) →ₗ[ℂ] Density N := {
    toFun := fun σ => P (f σ)
    map_add' := by
      intro a b
      rw [← map_add]
      apply same
      rw [Submodule.coe_add,map_add,add_sub_add_comm]
      exact F.add_mem (g a) (g b)
    map_smul' := by
      intro c a
      rw [RingHom.id_apply,← map_smul]
      apply same
      change c • a.val - D.equation (c • f a) ∈ F
      rw [map_smul]
      have z := F.smul_mem c (g a)
      rw [smul_sub] at z
      exact z }
  have b (x : attainable D) : ‖A x‖ ≤ (‖P‖*4)*‖x‖ := by
    rw [mul_assoc]
    exact (P.le_opNorm _).trans (mul_le_mul_of_nonneg_left (v x) (norm_nonneg _))
  let T := A.mkContinuous (‖P‖*4) b
  refine ⟨F,ff,fw,T,fun σ => ?_⟩
  change σ.val - D.equation (P (f σ)) ∈ F
  have r := p (f σ)
  rw [map_sub] at r
  simpa only [sub_add_sub_cancel] using F.add_mem (g σ) r

end Duality
end Toroidal
end SingleWave.Physics

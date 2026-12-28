import SFF.SelfInteraction
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Superposition
namespace ArrayData
variable {N : ℕ} (D : ArrayData N)

open Scattering Disk Module
def column (i j : Fin N) : Density N →L[ℂ] Meridian :=
  (D.block i j).comp (ContinuousLinearMap.proj i)
def sumRow (j : Fin N) := ∑ i, D.column i j
def boundaryOp : Op (Density N) := ContinuousLinearMap.pi D.sumRow
def equation : Op (Density N) := (1/2:ℂ) • (1 : Op (Density N)) + D.boundaryOp

lemma row_compact (j : Fin N) : IsCompactOperator (D.sumRow j) := by
  have k (s : Finset (Fin N)) : IsCompactOperator (∑ i ∈ s, D.column i j : Density N →L[ℂ] Meridian) := by
    induction s using Finset.induction_on with
    | empty => rw [Finset.sum_empty];exact isCompactOperator_zero
    | @insert i s h ih =>
      rw [Finset.sum_insert h]
      have w : IsCompactOperator (D.column i j) :=
        (D.block_compact i j).comp_clm (ContinuousLinearMap.proj i : Density N →L[ℂ] Meridian)
      exact w.add ih
  exact k Finset.univ

theorem compact : IsCompactOperator D.boundaryOp := by
  choose K hK b using (fun j => (isCompactOperator_iff_image_closedBall_subset_compact
    (D.sumRow j).toLinearMap one_pos).mp (D.row_compact j))
  apply (isCompactOperator_iff_image_closedBall_subset_compact
    D.boundaryOp.toLinearMap one_pos).mpr
  refine ⟨_,isCompact_univ_pi hK,?_⟩
  rintro _ ⟨σ,hσ,rfl⟩ j _
  exact b j ⟨σ,hσ,rfl⟩

theorem boundary_value (σ : Density N) (j : Fin N) (a u : Turn) :
    D.boundaryOp σ j a =
      ∑ i : Fin N, ∫ p : Pair, D.integrand σ (D.surface (j,a,u)) (i,p) ∂μ.prod μ := by
  simp_rw [D.block_value]
  change (∑ i, D.column i j) σ a = _
  rw [sum_apply,ContinuousMap.sum_apply]
  rfl

theorem equation_value (σ : Density N) (j : Fin N) (a u : Turn) :
    D.equation σ j a = (1/2:ℂ)*σ j a +
      ∑ i : Fin N, ∫ p : Pair, D.integrand σ (D.surface (j,a,u)) (i,p) ∂μ.prod μ := by
  rw [← D.boundary_value]
  rfl

theorem fredholm :
    IsUnit D.equation ∨ ∃ σ : Density N, σ ≠ 0 ∧ D.equation σ = 0 := by
  have k : IsCompactOperator (-D.boundaryOp) := D.compact.neg
  rcases k.hasEigenvalue_or_mem_resolventSet (by norm_num : (1/2:ℂ) ≠ 0) with q|q
  · obtain ⟨f,h,n⟩ := q.exists_hasEigenvector
    have ef : -D.boundaryOp f = (1/2:ℂ) • f := End.mem_eigenspace_iff.mp h
    right
    refine ⟨f,n,?_⟩
    change (1/2:ℂ) • f + D.boundaryOp f = 0
    rw [← ef,neg_add_cancel]
  · rw [spectrum.mem_resolventSet_iff] at q
    change IsUnit ((1/2:ℂ) • (1:Op (Density N)) - -D.boundaryOp) at q
    rw [sub_neg_eq_add] at q
    exact Or.inl q

end ArrayData
end Toroidal
end SingleWave.Physics

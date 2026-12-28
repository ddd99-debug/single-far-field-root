import SFF.LocalResponse
import Mathlib.Analysis.Normed.Operator.Compact.FiniteDimension
import Mathlib.Analysis.LocallyConvex.HahnBanach
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

def nullPart (F : Submodule ℂ (Density N)) := F.comap D.equation.toLinearMap

theorem finite_preimage (F : Submodule ℂ (Density N)) [FiniteDimensional ℂ F] :
    FiniteDimensional ℂ (nullPart D F) := by
  let P := nullPart D F
  have c : IsClosed (P : Set (Density N)) :=
    F.closed_of_finiteDimensional.preimage D.equation.continuous
  let A := (D.equation.comp P.subtypeL).codRestrict F (fun x => x.property)
  have f : IsCompactOperator (id : F → F) :=
    (isCompactOperator_id_iff_finiteDimensional (𝕜:=ℂ) (E:=↥F)).mpr inferInstance
  have g : IsCompactOperator (P.subtypeL : P → Density N) := by
    have r := (((f.comp_clm A).clm_comp F.subtypeL).sub
      (D.compact.comp_clm P.subtypeL)).smul (2:ℂ)
    convert! r using 1
    funext x
    change x.val = (2:ℂ) • (((1/2:ℂ) • x.val + D.boundaryOp x.val) - D.boundaryOp x.val)
    rw [add_sub_cancel_right,smul_smul]
    norm_num
  exact FiniteDimensional.of_isCompactOperator_id (𝕜:=ℂ) (E:=↥P) (g.codRestrict (fun x => x.property) c)

theorem transverse (F : Submodule ℂ (Density N)) [FiniteDimensional ℂ F] :
    ∃ P : Density N →L[ℂ] Density N, (∀ x, D.equation (x-P x) ∈ F) ∧
      ∀ x, D.equation x ∈ F → P x = 0 := by
  let V := nullPart D F
  have : FiniteDimensional ℂ V := finite_preimage D F
  obtain ⟨p,h⟩ := Submodule.ClosedComplemented.of_finiteDimensional V
  refine ⟨ContinuousLinearMap.id ℂ _ - V.subtypeL.comp p,fun x => ?_,fun x t => ?_⟩
  · change D.equation (x-(x-(p x).val)) ∈ F
    rw [sub_sub_cancel]
    exact (p x).property
  change x - (p x).val = 0
  exact sub_eq_zero.mpr (congrArg Subtype.val (h ⟨x,t⟩)).symm

end Duality
end Toroidal
end SingleWave.Physics

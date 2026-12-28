import SFF.SelectedArray
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

theorem translated_seed (t u χ : ℝ) :
    w (t • axis.val) axis u χ ∈ admissibleLoads D := by
  let y := t • axis.val
  have m (p : Param N) : mode D 0 t p = multipole y 0 unitMode (D.surface p) := by
    change radialMode 0 (distFlow D t p) = _
    have e : R y (D.surface p) = distFlow D t p := norm_sub_rev ..
    simp [multipole,lift,unitMode,e]
  let F := c₀ χ • mode D 0 t + c₃ u χ • z3 D t
  have h : orbit F ∈ attainable D := by
    unfold F
    rw [map_add,map_smul,map_smul]
    exact (attainable D).add_mem ((attainable D).smul_mem _ (jets D t).1)
      ((attainable D).smul_mem _ (z3_mem D t))
  apply orbit_load D h
  · intro p
    simp only [F,ContinuousMap.add_apply,ContinuousMap.smul_apply,m,z3_val,w,
      Pi.add_apply,Pi.smul_apply,y]
  intro i a b z
  have ne (v) : D.surface (i,a,v) ≠ y := (away_axis D t _).symm
  obtain ⟨k,l⟩ := longitude D i a b z
  have e : R y (D.surface (i,a,b)) = R y (D.surface (i,a,z)) := by
    unfold R
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    simp only [norm_sub_sq_real,k,y,real_inner_smul_right,real_inner_comm axis.val _,l]
  rw [outgoing_formula (ne b),outgoing_formula (ne z)]
  simp only [cosine,e,inner_sub_right,l]

end Duality
end Toroidal
end SingleWave.Physics

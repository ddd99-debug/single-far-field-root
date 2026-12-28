import SFF.ArrayBound
import SFF.FiniteReturn
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

theorem trace_split :
    ∃ F : Submodule ℂ (Density N), FiniteDimensional ℂ F ∧ F ≤ attainable D ∧
    ∀ σ ∈ attainable D, ∃ τ : Density N, ‖τ‖ ≤ 4 * ‖σ‖ ∧ σ - D.equation τ ∈ F := by
  let A := (-2:ℂ) • D.boundaryOp
  have eq (x : Density N) : x - A x = D.equation ((2:ℂ) • x) := by
    rw [map_smul]
    change x - (-2:ℂ) • D.boundaryOp x = (2:ℂ) • ((1/2:ℂ) • x + D.boundaryOp x)
    funext j
    apply ContinuousMap.ext
    intro a
    simp only [Pi.smul_apply,Pi.sub_apply,Pi.add_apply,ContinuousMap.smul_apply,
      ContinuousMap.add_apply,ContinuousMap.sub_apply,smul_eq_mul]
    ring
  obtain ⟨F,ff,fw,g⟩ := decomposition (attainable D) A (D.compact.smul (-2:ℂ))
    (fun x => by rw [eq];exact has_eq D _)
  refine ⟨F,ff,fw,fun σ h => ?_⟩
  obtain ⟨τ,t,f⟩ := g σ h
  rw [eq] at f
  refine ⟨(2:ℂ) • τ,?_,f⟩
  rw [norm_smul]
  norm_num
  linarith

/-- The constant is for one fixed array, on a fixed exterior compact set.
    No invertibility of the combined-field equation is assumed. -/
theorem local_response (c : IsCompact U) (u : U ⊆ Exterior D.body) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ σ ∈ attainable D, ∃ p, lifts D σ p ∧
      ∀ x ∈ U, ‖p.1 x‖ ≤ M*‖σ‖ := by
  obtain ⟨F,ff,fw,h⟩ := trace_split D
  obtain ⟨A,pa,a⟩ := layer_bound D c u
  obtain ⟨B,pb,b⟩ := finite_bound D F fw c u
  refine ⟨4*A+B*(1+4*‖D.equation‖),by positivity,fun σ hσ => ?_⟩
  obtain ⟨τ,t,r⟩ := h σ hσ
  obtain ⟨p,⟨w,g,e⟩,q⟩ := b _ r
  refine ⟨(D.outgoing τ+p.1,D.pattern τ+p.2),⟨add (bounded D) (D.radiation τ) w,
    symm_add (invariant_wave D τ) g,fun z => ?_⟩,fun x hx => ?_⟩
  · change D.outgoing τ (D.surface z) + p.1 (D.surface z) = _
    have k : D.surface z ∈ frontier D.body := by rw [← D.support];exact mem_range_self z
    rw [e,D.jump _ k,D.boundary_value_at,Pi.sub_apply,ContinuousMap.sub_apply,add_sub_cancel]
  change ‖D.outgoing τ x + p.1 x‖ ≤ _
  have y := (norm_sub_le σ (D.equation τ)).trans (add_le_add le_rfl
    ((D.equation.le_opNorm τ).trans (mul_le_mul_of_nonneg_left t (norm_nonneg _))))
  refine (norm_add_le _ _).trans ((add_le_add ((a τ x hx).trans
    (mul_le_mul_of_nonneg_left t pa)) ((q x hx).trans (mul_le_mul_of_nonneg_left y pb))).trans ?_)
  exact le_of_eq (by ring)

end Duality
end Toroidal
end SingleWave.Physics

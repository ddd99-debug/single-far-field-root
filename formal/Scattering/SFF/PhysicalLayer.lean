import SFF.LoadMap
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Superposition
namespace ArrayData
variable {N : ℕ} (D : ArrayData N)
open Singular Jump Disk

lemma integral_field (σ : Density N) {x : Space} (hx : x ∉ frontier D.body) :
    D.outgoing σ x = ∫ p, D.integrand σ x p ∂turns N :=
  (D.outgoing_eq σ hx).eq_of_nhds

def waveMap : Density N →ₗ[ℂ] Wave where
  toFun := D.outgoing
  map_add' σ τ := by
    funext x
    rw [Pi.add_apply]
    by_cases hx : x ∈ frontier D.body
    · rw [D.jump _ hx,D.jump _ hx,D.jump _ hx,map_add,map_add,Pi.add_apply]
    · have t (f : Density N) : Integrable (D.integrand f x) (turns N) :=
        (D.regular_at f hx).integrable _ (D.samples_c f)
      rw [D.integral_field _ hx,D.integral_field _ hx,D.integral_field _ hx,
        ← integral_add (t σ) (t τ)]
      exact integral_congr_ae (.of_forall fun p => by
        simp [integrand,K,samples,mul_add,add_mul])
  map_smul' c σ := by
    funext x
    rw [Pi.smul_apply,RingHom.id_apply,smul_eq_mul]
    by_cases hx : x ∈ frontier D.body
    · rw [D.jump _ hx,D.jump _ hx,map_smul,map_smul,Pi.smul_apply,smul_eq_mul]
    · rw [D.integral_field _ hx,D.integral_field _ hx,← integral_const_mul]
      refine integral_congr_ae (.of_forall fun p => ?_)
      simp only [integrand,K,samples,Pi.smul_apply,ContinuousMap.smul_apply,smul_eq_mul]
      ring

def response (f : Wave) : Density N := Ring.inverse D.equation (-D.restrictLoad f)
theorem loaded {f : Wave} (hf : EqOn (D.boundary (D.restrictLoad f)) f (frontier D.body))
    (k : IsUnit D.equation) :
    ExteriorWave 1 D.body (D.waveMap (D.response f)) (D.pattern (D.response f)) ∧
    ∀ x ∈ frontier D.body, D.waveMap (D.response f) x = -f x := by
  have e : D.equation (D.response f) = -D.restrictLoad f :=
    DFunLike.congr_fun (Ring.mul_inverse_cancel _ k) (-D.restrictLoad f)
  refine ⟨D.radiation _,fun x hx => ?_⟩
  change D.outgoing (D.response f) x = _
  rw [D.jump _ hx,e,map_neg,Pi.neg_apply,hf hx]

theorem alternative :
    (∃ u f, Solves 1 axis D.body u f) ∨
    (∃ σ : Density N, σ ≠ 0 ∧ D.equation σ = 0 ∧
      ExteriorWave 1 D.body (D.waveMap σ) (D.pattern σ) ∧
      ∀ x ∈ frontier D.body, D.waveMap σ x = 0) := by
  rcases D.fredholm with k | ⟨σ,ne,e⟩
  · obtain ⟨h,b⟩ := D.loaded D.plane_trace k
    exact .inl ⟨_,_,h,fun x hx => by rw [b x hx,add_neg_cancel]⟩
  · refine .inr ⟨σ,ne,e,D.radiation _,fun x hx => ?_⟩
    change D.outgoing σ x = _
    rw [D.jump _ hx,e,map_zero]
    rfl

end ArrayData
end Toroidal
end SingleWave.Physics

import SFF.TraceAlgebra
import SFF.ProbeContinuous
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

def axialSymm (C : Body) (u : Wave) : Prop :=
  ∀ r t : ℝ, ∀ a b : Turn, cyl r t a ∉ frontier C → cyl r t b ∉ frontier C →
    u (cyl r t b) = u (cyl r t a)

lemma invariant_wave (σ : Density N) : axialSymm D.body (D.outgoing σ) := by
  intro r t a b u v
  rw [(D.outgoing_eq σ u).eq_of_nhds,(D.outgoing_eq σ v).eq_of_nhds]
  simpa only [add_sub_cancel] using D.rotate σ r t a (b-a) u (by simpa using v)

lemma symm_add {C : Body} {u v : Wave} (h : axialSymm C u) (g : axialSymm C v) :
    axialSymm C (u+v) := fun r t a b s p =>
  congrArg₂ (·+·) (h r t a b s p) (g r t a b s p)

lemma symm_scale {C : Body} {u : Wave} (h : axialSymm C u) (z : ℂ) :
    axialSymm C (z • u) := fun r t a b s p => congrArg (z • ·) (h r t a b s p)

def attainable : Submodule ℂ (Density N) where
  carrier := {σ | ∃ u f, ExteriorWave 1 D.body u f ∧ axialSymm D.body u ∧
    ∀ p : Param N, u (D.surface p) = σ p.1 p.2.1}
  zero_mem' := ⟨0,0,zero,fun _ _ _ _ _ _ => rfl,fun _ => rfl⟩
  add_mem' := by
    rintro σ τ ⟨u,f,h,i,e⟩ ⟨v,g,k,j,t⟩
    exact ⟨_,_,add (bounded D) h k,symm_add i j,fun p => by rw [Pi.add_apply,e,t];rfl⟩
  smul_mem' := by
    rintro a σ ⟨u,f,h,i,e⟩
    exact ⟨_,_,scale (bounded D) h a,symm_scale i a,fun p => by rw [Pi.smul_apply,e];rfl⟩

lemma has_eq (σ : Density N) : D.equation σ ∈ attainable D := by
  refine ⟨_,_,D.radiation σ,invariant_wave D σ,fun p => ?_⟩
  have h : D.surface p ∈ frontier D.body := by rw [← D.support];exact mem_range_self p
  rw [D.jump _ h,D.boundary_value_at]

theorem sufficient (σ : Density N)
    (h : ∀ l : Density N →L[ℂ] ℂ, (∀ τ ∈ attainable D, l τ = 0) → l σ = 0) :
    σ ∈ attainable D := by
  refine detect _ ((-2:ℂ) • D.boundaryOp) (D.compact.smul (-2:ℂ)) (fun x => ?_) σ h
  have e : x - ((-2:ℂ) • D.boundaryOp) x = (2:ℂ) • D.equation x := by
    change x - (-2:ℂ) • D.boundaryOp x = (2:ℂ) • ((1/2:ℂ) • x + D.boundaryOp x)
    funext j
    apply ContinuousMap.ext
    intro a
    simp only [Pi.smul_apply,Pi.sub_apply,Pi.add_apply,ContinuousMap.smul_apply,
      ContinuousMap.add_apply,ContinuousMap.sub_apply,smul_eq_mul]
    ring
  rw [e]
  exact (attainable D).smul_mem _ (has_eq D x)

end Duality
end Toroidal
end SingleWave.Physics

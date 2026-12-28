import SFF.WeakOperator
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Superposition
namespace ArrayData
variable {N : ℕ} (D : ArrayData N)

open Disk Singular
variable (i : Fin N)

lemma self_weak : Weak (surfaceKernel (D.M i) (D.h i) (D.z i)) := by
  refine ⟨fun p q h => ?_,self_bound (D.size i).1 (D.size i).2 _⟩
  have j := point_injective (D.size i).1 (D.size i).2 (D.z i)
  have k : point (D.M i) (D.h i) (D.z i) p ≠ (D.emitter i q).1 := j.ne h
  exact (kernel_joint k).continuousAt.comp
    (f:=fun v : Pair × Pair => (point (D.M i) (D.h i) (D.z i) v.1,D.emitter i v.2))
    (((point_c _ _ _).comp continuous_fst).prodMk
      ((D.emitter_c i).comp continuous_snd)).continuousAt

def selfOp := (D.self_weak i).operator
theorem self_compact : IsCompactOperator (D.selfOp i) := (D.self_weak i).op_compact

theorem self_value (σ : Density N) (a u : Turn) :
    ∫ p : Pair, D.integrand σ (D.surface (i,a,u)) (i,p) ∂μ.prod μ =
      D.selfOp i (σ i) a := by
  rw [← integral_add_right_eq_self (μ:=μ.prod μ)
    (fun p => D.integrand σ (D.surface (i,a,u)) (i,p)) (0,u)]
  rw [selfOp,Weak.op_value]
  refine integral_congr_ae (.of_forall fun p => ?_)
  have e := D.co_rotate σ (rho (D.M i) (D.h i) a) (D.z i+D.h i*sn a) 0 u i p
  rw [zero_add] at e
  apply e.trans
  change (↑(area (D.M i) (D.h i) p) * σ i p.1) * combined (D.surface (i,p))
    (normal p) (D.observation i a) = (↑(area (D.M i) (D.h i) p) *
    combined (D.surface (i,p)) (normal p) (D.observation i a)) * σ i p.1
  ring

def block (j : Fin N) : Scattering.Op Meridian :=
  if h : i = j then D.selfOp i else D.crossOp h

theorem block_compact (j : Fin N) : IsCompactOperator (D.block i j) := by
  unfold block
  split
  · exact D.self_compact i
  · exact D.cross_compact _

theorem block_value (j : Fin N) (σ : Density N) (a u : Turn) :
    ∫ p : Pair, D.integrand σ (D.surface (j,a,u)) (i,p) ∂μ.prod μ =
      D.block i j (σ i) a := by
  unfold block
  split
  · subst j;exact D.self_value i σ a u
  · exact D.cross_value _ σ a u

end ArrayData
end Toroidal
end SingleWave.Physics

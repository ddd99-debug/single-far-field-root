import SFF.ContinuousKernel
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Superposition
namespace ArrayData
variable {N : ℕ} (D : ArrayData N)

open Disk

def observation (j : Fin N) (a : Turn) := D.surface (j,a,0)
def emitter (i : Fin N) (p : Pair) : Source :=
  (D.surface (i,p),normal p,(area (D.M i) (D.h i) p:ℂ))

lemma observation_c (j : Fin N) : Continuous (D.observation j) :=
  (point_c (D.M j) (D.h j) (D.z j)).comp (continuous_id.prodMk continuous_const)
lemma emitter_c (i : Fin N) : Continuous (D.emitter i) :=
  (point_c (D.M i) (D.h i) (D.z i)).prodMk (normal_c.prodMk
    (continuous_ofReal.comp (area_c (D.M i) (D.h i))))

lemma sits (i : Fin N) (p : Pair) : D.surface (i,p) ∈ closure (D.component i) :=
  frontier_subset_closure (point_frontier (D.size i).1 (D.size i).2 (D.z i) p)

variable {i j : Fin N}
lemma off (h : i ≠ j) (a : Turn) (p : Pair) : D.observation j a ≠ (D.emitter i p).1 :=
  fun e => disjoint_left.mp (D.separated h) (D.sits i p)
    (show (D.emitter i p).1 ∈ closure (D.component j) from e ▸ D.sits j (a,0))

def crossKernel (h : i ≠ j) : C(Turn × Pair,ℂ) where
  toFun q := K (D.observation j q.1,D.emitter i q.2)
  continuous_toFun := by
    apply continuous_iff_continuousAt.mpr
    intro q
    exact (kernel_joint (D.off h q.1 q.2)).continuousAt.comp
      (f:=fun q : Turn × Pair => (D.observation j q.1,D.emitter i q.2))
      (((D.observation_c j).comp continuous_fst).prodMk
        ((D.emitter_c i).comp continuous_snd)).continuousAt

def crossOp (h : i ≠ j) : Scattering.Op Meridian := integralOp (D.crossKernel h)
theorem cross_compact (h : i ≠ j) : IsCompactOperator (D.crossOp h) := integralOp_compact _

theorem cross_value (h : i ≠ j) (σ : Density N) (a : Turn) (u : Turn) :
    ∫ p : Pair, D.integrand σ (D.surface (j,a,u)) (i,p) ∂μ.prod μ =
      D.crossOp h (σ i) a := by
  rw [← integral_add_right_eq_self (μ:=μ.prod μ)
    (fun p => D.integrand σ (D.surface (j,a,u)) (i,p)) (0,u)]
  rw [crossOp,integralOp_apply]
  refine integral_congr_ae (.of_forall fun p => ?_)
  have e := D.co_rotate σ (rho (D.M j) (D.h j) a) (D.z j+D.h j*sn a) 0 u i p
  rw [zero_add] at e
  apply e.trans
  change (↑(area (D.M i) (D.h i) p) * σ i p.1) * combined (D.surface (i,p)) (normal p) (D.observation j a)
    = (↑(area (D.M i) (D.h i) p) * combined (D.surface (i,p)) (normal p) (D.observation j a)) * σ i p.1
  ring

end ArrayData
end Toroidal
end SingleWave.Physics

import SFF.CollarTrace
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

variable (i : Fin N)

def raw (σ : Density N) (x : Space) := ∫ p : Pair, D.integrand σ x (i,p) ∂ν

open Classical in
def half (σ : Density N) (x : Space) :=
  if x ∈ frontier (D.component i) then
    (1/2:ℂ) * σ i (Function.invFun (point (D.M i) (D.h i) (D.z i)) x).1
  else 0

def entry (σ : Density N) : Wave := D.half i σ + D.raw i σ

lemma on_surface (p : Pair) : D.surface (i,p) ∈ frontier (D.component i) :=
  point_frontier (D.size i).1 (D.size i).2 _ p

lemma interior_c (σ : Density N) {x : Space} (hx : x ∉ frontier (D.component i)) :
    ContinuousAt (D.entry i σ) x := by
  have e : D.entry i σ =ᶠ[𝓝 x] D.raw i σ := by
    filter_upwards [isClosed_frontier.isOpen_compl.mem_nhds hx] with y hy
    simp only [entry,Pi.add_apply,half,if_neg (show y ∉ frontier (D.component i) from hy),zero_add]
  apply ContinuousAt.congr _ e.symm
  have c := continuous_prod_of_discrete_left.mp (D.samples_c σ) i
  exact (layer_pde ν c (x:=x) (fun p ep =>
    hx (ep.symm ▸ D.on_surface i p : x ∈ frontier (D.component i)))).1.continuousAt

lemma entry_self (σ : Density N) (p : Pair) :
    D.entry i σ (D.surface (i,p)) = (1/2:ℂ)*σ i p.1 + D.selfOp i (σ i) p.1 := by
  have j : Function.invFun (point (D.M i) (D.h i) (D.z i)) (D.surface (i,p)) = p :=
    Function.leftInverse_invFun (point_injective (D.size i).1 (D.size i).2 _) p
  rw [entry,Pi.add_apply,half,if_pos (D.on_surface i p),j]
  exact congrArg (_ + ·) (D.self_value i σ p.1 p.2)

lemma entry_cross {j : Fin N} (h : i ≠ j) (σ : Density N) (p : Pair) :
    D.entry i σ (D.surface (j,p)) = D.crossOp h (σ i) p.1 := by
  have k : D.surface (j,p) ∉ frontier (D.component i) := fun e =>
    disjoint_left.mp (D.separated h) (frontier_subset_closure e) (D.sits j _)
  rw [entry,Pi.add_apply,half,if_neg k,zero_add]
  exact D.cross_value h σ p.1 p.2

theorem entry_trace (σ : Density N) : ContinuousOn (D.entry i σ) (D.component i)ᶜ := by
  have hp := (D.size i).1
  have mr := (D.size i).2
  refine continuous_trace hp mr (z:=D.z i) (fun _ hx => D.interior_c i σ hx) ?_ ?_
  · change Continuous (fun p : Pair => D.entry i σ (D.surface (i,p)))
    simp_rw [D.entry_self]
    exact (continuous_const.mul ((σ i).continuous.comp continuous_fst)).add
      ((D.selfOp i (σ i)).continuous.comp continuous_fst)
  · intro p
    have l := exterior_jump hp mr (D.z i) ((σ i).continuous.comp (continuous_fst (Y:=Turn))) p
    change Tendsto _ _ (𝓝 (D.entry i σ (D.surface (i,p))))
    rw [D.entry_self]
    have v : D.selfOp i (σ i) p.1 =
        ∫ q, surfaceKernel (D.M i) (D.h i) (D.z i) p q * σ i q.1 ∂ν := by
      rw [← D.self_value i σ p.1 p.2]
      refine integral_congr_ae (.of_forall fun q => ?_)
      simp only [integrand,K,samples,surface,surfaceKernel]
      ring
    rw [v]
    apply l.congr'
    filter_upwards [small hp mr p] with u hu
    have o := off_wall hp mr (z:=D.z i) hu.1 hu.2
    rw [Function.comp_apply,entry,Pi.add_apply,half,component,if_neg o,zero_add,raw]
    refine integral_congr_ae (.of_forall fun q => ?_)
    simp only [actual,Function.comp_apply,integrand,K,samples,surface,wall]
    ring

end ArrayData
end Toroidal
end SingleWave.Physics

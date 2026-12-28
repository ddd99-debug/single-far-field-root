import SFF.Azimuth
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Superposition
namespace ArrayData
variable {N : ℕ} (D : ArrayData N)

def integrand (σ : Density N) (x : Space) (p : Param N) := K (x,D.samples σ p)
abbrev μ : Measure Turn := AddCircle.haarAddCircle

lemma regular_at (σ : Density N) {x : Space} (hx : x ∉ frontier D.body) :
    Smooth (D.samples σ) K 2 x := by
  rw [← D.support] at hx
  exact fun p => kernel_joint (fun e => hx ⟨p,e.symm⟩)

lemma integrand_c (σ : Density N) {x : Space} (hx : x ∉ frontier D.body) :
    Continuous (D.integrand σ x) :=
  (D.regular_at σ hx).cont (D.samples_c σ)

lemma sum_components (σ : Density N) {x : Space} (hx : x ∉ frontier D.body) :
    D.field σ x = ∑ i : Fin N, ∫ p : Pair, D.integrand σ x (i,p) ∂(μ.prod μ) := by
  change (∫ p, D.integrand σ x p ∂turns N) = _
  unfold turns
  rw [integral_prod _ ((D.integrand_c σ hx).integrable_of_hasCompactSupport (isClosed_tsupport _).isCompact),
    integral_count]

lemma co_rotate (σ : Density N) (r t : ℝ) (a u : Turn) (i : Fin N) (p : Pair) :
    D.integrand σ (cyl r t (a+u)) (i,p+(0,u)) =
      D.integrand σ (cyl r t a) (i,p) := by
  simp only [integrand,K,samples,surface,area,point,normal,Prod.fst_add,Prod.snd_add,add_zero]
  congr 1
  exact (cyl_kernel r t (rho (D.M i) (D.h i) p.1)
    (D.z i+D.h i*sn p.1) (cs p.1) (sn p.1) a p.2 u)

theorem rotate (σ : Density N) (r t : ℝ) (a u : Turn)
    (h : cyl r t a ∉ frontier D.body) (k : cyl r t (a+u) ∉ frontier D.body) :
    D.field σ (cyl r t (a+u)) = D.field σ (cyl r t a) := by
  rw [D.sum_components σ h,D.sum_components σ k]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← integral_add_right_eq_self (μ:=μ.prod μ)
    (fun p : Pair => D.integrand σ (cyl r t (a+u)) (i,p)) (0,u)]
  exact integral_congr_ae (.of_forall (D.co_rotate σ r t a u i))

def average (i : Fin N) (x : Space) (a : Turn) :=
  ∫ b, (area (D.M i) (D.h i) (a,b):ℂ) *
    combined (D.surface (i,a,b)) (normal (a,b)) x ∂μ

theorem meridian (σ : Density N) {x : Space} (hx : x ∉ frontier D.body) :
    D.field σ x = ∑ i, ∫ a, D.average i x a * σ i a ∂μ := by
  rw [D.sum_components σ hx]
  refine Finset.sum_congr rfl fun i _ => ?_
  have c : Continuous (fun p : Pair => D.integrand σ x (i,p)) :=
    continuous_prod_of_discrete_left.mp (D.integrand_c σ hx) i
  rw [integral_prod _ (c.integrable_of_hasCompactSupport (isClosed_tsupport _).isCompact)]
  refine integral_congr_ae (.of_forall fun a => ?_)
  simp only [average,← integral_mul_const]
  refine integral_congr_ae (.of_forall fun b => ?_)
  simp only [integrand,K,samples]
  ring

def planeLoad (i : Fin N) : Disk.Meridian :=
  ⟨fun a => exp (I*↑(D.z i + D.h i*sn a)),by fun_prop⟩

theorem plane_load (p : Param N) :
    plane 1 axis (D.surface p) = D.planeLoad p.1 p.2.1 :=
  plane_cyl _ _ _

end ArrayData
end Toroidal
end SingleWave.Physics

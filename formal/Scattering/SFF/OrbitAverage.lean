import SFF.AdjointEstimate
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}

abbrev TestSpace (N : ℕ) := C(Param N,ℂ)
def mean (f : TestSpace N) (i : Fin N) : Meridian where
  toFun a := ∫ b, f (i,a,b) ∂μ
  continuous_toFun := by
    have c : Continuous (Function.uncurry (fun a b => f (i,a,b))) :=
      f.continuous.comp (continuous_const.prodMk continuous_id)
    simpa only [setIntegral_univ] using
      continuous_parametric_integral_of_continuous (μ:=μ) c isCompact_univ

lemma circle_int (f : TestSpace N) (i : Fin N) (a : Turn) :
    Integrable (fun b => f (i,a,b)) μ :=
  (f.continuous.comp (continuous_const.prodMk (continuous_const.prodMk continuous_id))).integrable_of_hasCompactSupport
    (isClosed_tsupport _).isCompact

def orbit : TestSpace N →ₗ[ℂ] Density N where
  toFun := mean
  map_add' f g := funext fun i => ContinuousMap.ext fun a =>
    integral_add (circle_int f i a) (circle_int g i a)
  map_smul' c f := funext fun i => ContinuousMap.ext fun a =>
    integral_const_mul c (fun b => f (i,a,b))

lemma orbit_val (f : TestSpace N) (i : Fin N) (a : Turn) :
    orbit f i a = ∫ b, f (i,a,b) ∂μ := rfl

lemma wt_eq (f : Meridian) : wt f = ∫ a, ‖f a‖ ∂μ := by
  unfold wt
  rw [integral_prod _ (wt_int f)]
  simp

lemma orbit_est (f : TestSpace N) :
    volume (orbit f) ≤ ∫ p, ‖f p‖ ∂turns N := by
  have c := f.continuous.norm.integrable_of_hasCompactSupport
    (μ:=turns N) (isClosed_tsupport _).isCompact
  unfold turns at c ⊢
  rw [integral_prod _ c,integral_count]
  refine Finset.sum_le_sum fun i _ => ?_
  have b : Integrable (fun p : Pair => ‖f (i,p)‖) ν :=
    (f.continuous.norm.comp (continuous_const.prodMk continuous_id)).integrable_of_hasCompactSupport
      (isClosed_tsupport _).isCompact
  rw [wt_eq,integral_prod _ b]
  exact integral_mono ((orbit f i).continuous.norm.integrable_of_hasCompactSupport
    (isClosed_tsupport _).isCompact) b.integral_prod_left (fun a => norm_integral_le_integral_norm _)

end Duality
end Toroidal
end SingleWave.Physics

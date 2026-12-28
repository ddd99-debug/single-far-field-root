import SourceOrders
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
namespace Toroidal
namespace Duality
open Metric

variable {u : Wave} {x : Space}
lemma turn_partial (h : ContDiffAt ℝ 2 u x) (e d : Space) :
    Energy.slope (Energy.slope u e) d x = Energy.slope (Energy.slope u d) e x := by
  have c := (h.fderiv_right (m := 1) (by norm_num)).differentiableAt one_ne_zero
  have t := h.isSymmSndFDerivAt (by simp)
  unfold Energy.slope
  rw [fderiv_clm_apply (u:=fun _ => e) c (differentiableAt_const e),
    fderiv_clm_apply (u:=fun _ => d) c (differentiableAt_const d)]
  simpa using t d e

lemma smooth_partial (h : ContDiffAt ℝ 3 u x) (e : Space) :
    ContDiffAt ℝ 2 (Energy.slope u e) x :=
  (h.fderiv_right (m:=2) (by norm_num)).clm_apply contDiffAt_const

lemma commute_lap (h : ContDiffAt ℝ 3 u x) (e : Space) :
    Δ (Energy.slope u e) x = Energy.slope (Δ u) e x := by
  have hu : ContDiffAt ℝ 2 u x := h.of_le (by norm_num)
  have b (d : Space) : Energy.slope (Energy.slope u e) d =ᶠ[𝓝 x] Energy.slope (Energy.slope u d) e :=
    (hu.eventually (by simp)).mono fun _ t => turn_partial t e d
  have a : Δ u =ᶠ[𝓝 x] fun y => ∑ i, Energy.slope (Energy.slope u (frame i)) (frame i) y := by
    filter_upwards [hu.eventually (by simp)] with z hz
    rw [lap];simp_rw [slope_slope hz]
  have g (i) (_ : i ∈ Finset.univ) :=
    slope_diff (smooth_partial h (frame i)) (frame i)
  rw [lap,show Energy.slope (Δ u) e x = _ from congrArg (fun f : Space →L[ℝ] ℂ => f e) a.fderiv_eq,
    fderiv_fun_sum g,sum_apply]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← slope_slope (smooth_partial h e)]
  exact (congrArg (fun f : Space →L[ℝ] ℂ => f (frame i)) (b (frame i)).fderiv_eq).trans
    (turn_partial (smooth_partial h (frame i)) e (frame i))

lemma differentiated_pde (h : ContDiffAt ℝ 3 u x)
    (p : ∀ᶠ y in 𝓝 x, Helmholtz 1 u y) (e : Space) : Helmholtz 1 (Energy.slope u e) x := by
  have a : Δ u =ᶠ[𝓝 x] -u := by
    filter_upwards [p] with y hy
    exact eq_neg_of_add_eq_zero_left (by simpa using hy.2)
  refine ⟨smooth_partial h e,?_⟩
  rw [commute_lap h,Energy.slope,a.fderiv_eq,fderiv_neg]
  simp [Energy.slope]

end Duality
end Toroidal
end SingleWave.Physics

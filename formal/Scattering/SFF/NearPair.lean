import SFF.AxialEvaluation
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

lemma diff_identity (x : ℝ) :
    (Spherical.mass:ℂ) • (nearby D x I - nearby D x (-I)) =
      (2*I) • integralPlane D (x • axis.val) := by
  apply ContinuousMap.ext
  intro p
  have e := sub_ne_zero.mpr (away_axis D x p)
  rw [ContinuousMap.smul_apply,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
    integralPlane_val,Spherical.average_signal e,← dist_eq_norm,smul_eq_mul,smul_eq_mul]
  let t := (dist (x • axis.val) (D.surface p):ℂ)
  change (Spherical.mass:ℂ) * (exp (I*t)/t - exp (-I*t)/t) = 2*I*(↑Spherical.mass*(sin t/t))
  rw [mul_comm I,show -I*t = -t*I by ring,exp_mul_I,exp_mul_I,cos_neg,sin_neg]
  ring

variable (l : Density N →L[ℂ] ℂ) (v : ∀ τ ∈ attainable D, l τ = 0)
include v

theorem opposite (x : ℝ) :
    pairing l (nearby D x I) = pairing l (nearby D x (-I)) := by
  have e := congrArg (pairing l) (diff_identity D x)
  rw [map_smul,map_smul,dual_average D l v,smul_zero,smul_eq_mul,map_sub] at e
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left (ofReal_ne_zero.mpr Spherical.mass_ne))

lemma axis_analytic (s : ℂ) : AnalyticOnNhd ℝ (fun x => pairing l (nearby D x s)) univ := by
  apply paired_path D l v (coord_c D) (nearKernel s) _ (near_reg D s)
  intro t p
  rw [nearKernel,near_real,root_real (dist_pos.mpr (away_axis D t p))]
  rfl

lemma far_analytic (s : ℂ) : AnalyticOnNhd ℝ (fun t => pairing l (chart D s t)) univ :=
  paired_path D l v (coord_c D) _ _ (far_reg D s) (fun _ _ => rfl)

end Duality
end Toroidal
end SingleWave.Physics

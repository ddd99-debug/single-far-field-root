import SFF.OppositePhases
import SFF.NearPair
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)
variable (l : Density N →L[ℂ] ℂ) (v : ∀ τ ∈ attainable D, l τ = 0)
include v

lemma oscillatory (x : ℝ) (h : 0 < x) :
    exp (2*I*x) * pairing l (chart D I x⁻¹) = pairing l (chart D (-I) x⁻¹) := by
  have a := opposite D l v x
  rw [factorization D _ h,factorization D _ h,map_smul,map_smul,smul_eq_mul,smul_eq_mul,
    div_mul_eq_mul_div,div_mul_eq_mul_div] at a
  have e := (div_left_inj' (ofReal_ne_zero.mpr h.ne')).mp a
  apply mul_left_cancel₀ (exp_ne_zero (-I*x))
  rw [← mul_assoc,← exp_add,show -I*(x:ℂ)+2*I*x = I*x by ring]
  exact e

lemma extinction (x : ℝ) : pairing l (nearby D x I) = 0 := by
  have q := distinct_phases (far_analytic D l v I) (far_analytic D l v (-I))
    (oscillatory D l v)
  have e : (fun x => pairing l (nearby D x I)) =ᶠ[𝓝 (1:ℝ)] fun _ => 0 := by
    filter_upwards [lt_mem_nhds zero_lt_one] with r hr
    rw [factorization D _ hr,map_smul,q r⁻¹,smul_zero]
  exact (axis_analytic D l v I).eqOn_of_preconnected_of_eventuallyEq
    (fun _ _ => analyticAt_const) isPreconnected_univ (mem_univ _) e (mem_univ x)

omit v in
theorem monopoles_attainable (x : ℝ) : orbit (nearby D x I) ∈ attainable D :=
  sufficient D _ (fun m z => extinction D m z x)

end Duality
end Toroidal
end SingleWave.Physics

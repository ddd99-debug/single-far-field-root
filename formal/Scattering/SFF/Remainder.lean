import SFF.HalfMass
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

def scalarK (r a : ℝ) : ℂ :=
  ((a:ℂ)*exp (I*r) - I*exp (I*r)*a*r)/(r:ℂ)^3 - I*exp (I*r)/r
def errorK (r a t : ℝ) : ℂ := scalarK r a - (↑(t/r^3):ℂ)

lemma scalar_eq {x y : Space} (h : x ≠ y) (v : Space) :
    combined y v x = scalarK (R y x) (inner ℝ v (x-y))/fourPi := by
  simp only [combined,Pi.smul_apply,Pi.add_apply,smul_eq_mul,multipole,Pi.mul_apply,
    unitMode,lift,Function.comp_apply,axial,radialMode,ric_wave,blade,scalarK]
  norm_num
  have := ofReal_ne_zero.mpr (rn h).ne'
  linear_combination (norm := (field_simp;ring)) -(exp (I*R y x) * (inner ℝ v (x-y):ℂ) / ((R y x:ℂ)^3*fourPi)) * I_sq

lemma phase_bound {r : ℝ} (h : 0 < r) : ‖exp (I*r)-1‖ ≤ r := by
  rw [norm_exp_I_mul_ofReal_sub_one,Real.norm_eq_abs,abs_mul,abs_of_pos (by norm_num : 0 < (2:ℝ))]
  have t := show |Real.sin (r/2)| ≤ |r/2| from Real.abs_sin_le_abs
  rw [abs_of_pos (by positivity : 0 < r/2)] at t
  linarith

theorem error_bound {r a t c : ℝ} (hr : 0 < r) (h : |a| ≤ r) (v : |a-t| ≤ c*r^2) :
    ‖errorK r a t‖ ≤ (c+3) * r⁻¹ := by
  let u := exp (I*r)
  have hu : ‖u‖ = 1 := by unfold u;rw [mul_comm I,norm_exp_ofReal_mul_I]
  have e : errorK r a t = ((↑(a-t):ℂ) + (a:ℂ)*(u-1) - I*u*a*r)/(r:ℂ)^3 - I*u/r := by
    simp only [errorK,scalarK,u,ofReal_sub,ofReal_div,ofReal_pow]
    ring
  have l : ‖(↑(a-t):ℂ) + (a:ℂ)*(u-1) - I*u*a*r‖ ≤ (c+2)*r^2 := by
    apply (norm_sub_le ..).trans
    apply (add_le_add_left (norm_add_le _ _) _).trans
    simp only [norm_mul,norm_real,Real.norm_eq_abs,norm_I,hu,one_mul,abs_of_pos hr]
    have ha := mul_le_mul h (phase_bound hr) (norm_nonneg _) hr.le
    change |a| * ‖u-1‖ ≤ r*r at ha
    nlinarith [mul_le_mul_of_nonneg_right h hr.le]
  rw [e]
  apply (norm_sub_le ..).trans
  rw [norm_div,norm_pow,norm_div,norm_mul,norm_I,hu,norm_real,Real.norm_eq_abs,abs_of_pos hr]
  apply le_trans (add_le_add_left (div_le_div_of_nonneg_right l (by positivity)) _)
  exact le_of_eq (by field_simp;ring)

end Jump
end Toroidal
end SingleWave.Physics

import SFF.MatrixKernel
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

def line (c y : ℝ) : ℝ := (Real.sqrt (c + y^2)^3)⁻¹
def primitive (c y : ℝ) := y / (c * Real.sqrt (c + y^2))

variable {c : ℝ}

lemma line_integrable (h : 1 ≤ c) : Integrable (line c) := by
  have hc : 0 < c := lt_of_lt_of_le one_pos h
  refine integrable_inv_one_add_sq.mono' ?_ (.of_forall fun y => ?_)
  · exact (show Measurable (line c) by unfold line;fun_prop).aestronglyMeasurable
  rw [line,Real.norm_eq_abs,abs_of_pos (by positivity : 0 < (Real.sqrt (c+y^2)^3)⁻¹)]
  apply (inv_le_inv₀ (by positivity) (by positivity)).mpr
  have a : 1 ≤ Real.sqrt (c+y^2) := Real.one_le_sqrt.mpr (by nlinarith)
  exact (add_le_add_left h (y^2)).trans (by
    rw [show 3 = 2+1 from rfl,pow_succ (Real.sqrt _) 2,Real.sq_sqrt (by positivity)]
    exact le_mul_of_one_le_right (by positivity) a)

lemma primitive_deriv (h : 0 < c) (y : ℝ) : HasDerivAt (primitive c) (line c y) y := by
  have hp : 0 < c + y^2 := by positivity
  have j := Real.sqrt_pos.mpr hp
  have d := (((hasDerivAt_id' y).pow 2).const_add c).sqrt hp.ne'
  convert! (hasDerivAt_id' y).div (d.const_mul c) (mul_pos h j).ne' using 1
  unfold line
  norm_num
  field_simp
  nlinarith [Real.sq_sqrt hp.le]

lemma primitive_pos (h : 0 < c) : Tendsto (primitive c) atTop (𝓝 (1/c)) := by
  have t := (tendsto_inv_atTop_zero (𝕜:=ℝ)).pow 2
  have u := ((t.const_mul c).add_const 1).sqrt
  simp only [ne_eq,OfNat.ofNat_ne_zero,not_false_eq_true,zero_pow,mul_zero,zero_add,Real.sqrt_one] at u
  have a := tendsto_const_nhds.div (u.const_mul c)
    (show c*1 ≠ 0 by simpa using h.ne') (a:=(1:ℝ))
  rw [mul_one] at a
  apply a.congr'
  filter_upwards [eventually_gt_atTop (0:ℝ)] with y hy
  have e : Real.sqrt (c*(y⁻¹)^2+1) = Real.sqrt (c+y^2) / y := by
    rw [show c*(y⁻¹)^2+1 = (c+y^2)/y^2 by field_simp,Real.sqrt_div (by positivity),
      Real.sqrt_sq hy.le]
  simp only [primitive,Pi.div_apply,e]
  field_simp

theorem line_integral (h : 1 ≤ c) : ∫ y, line c y = 2/c := by
  have hc := zero_lt_one.trans_le h
  have a := primitive_pos hc
  have b : Tendsto (primitive c) atBot (𝓝 (-(1/c))) := by
    apply (a.comp tendsto_neg_atBot_atTop).neg.congr'
    exact .of_forall fun y => by simp [primitive,neg_div]
  rw [integral_of_hasDerivAt_of_tendsto (primitive_deriv hc) (line_integrable h) b a]
  ring

end Jump
end Toroidal
end SingleWave.Physics

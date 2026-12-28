import SFF.AnalyticPairing
import Mathlib.Analysis.Analytic.IsolatedZeros
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

variable {f g : ℝ → ℂ} (hf : AnalyticOnNhd ℝ f univ) (hg : AnalyticOnNhd ℝ g univ)
    (eq : ∀ x : ℝ, 0 < x → exp (2*I*x) * f x⁻¹ = g x⁻¹)
include hf hg eq

lemma sample_phase (a : ℝ) :
    (fun t => exp (2*I*a) * f t) = g := by
  let x := fun n : ℕ => a + (n:ℝ)*Real.pi
  have t : Tendsto x atTop atTop := tendsto_atTop_add_const_left _ a
    (Tendsto.atTop_mul_const Real.pi_pos tendsto_natCast_atTop_atTop)
  have s : Tendsto (fun n => (x n)⁻¹) atTop (𝓝[≠] (0:ℝ)) :=
    (tendsto_inv_atTop_nhdsGT_zero.comp t).mono_right (nhdsGT_le_nhdsNE 0)
  apply AnalyticOnNhd.eq_of_frequently_eq (f:=fun t => exp (2*I*a) * f t)
    (fun r h => analyticAt_const.mul (hf r h)) hg
  apply s.frequently
  apply Eventually.frequently
  filter_upwards [t.eventually (eventually_gt_atTop 0)] with n hn
  have e : exp (2*I*↑(x n)) = exp (2*I*a) := by
    unfold x
    push_cast
    rw [show 2*I*((a:ℂ)+n*Real.pi) = 2*I*↑a + n*(2*Real.pi*I) by ring,
      exp_add,exp_nat_mul,exp_two_pi_mul_I,one_pow,mul_one]
  exact e ▸ eq _ hn

theorem distinct_phases : ∀ t, f t = 0 := by
  have a := sample_phase hf hg eq 0
  have b := sample_phase hf hg eq (Real.pi/2)
  intro t
  have z := congrFun (a.trans b.symm) t
  rw [ofReal_zero,mul_zero,exp_zero,one_mul,ofReal_div,ofReal_ofNat,
    show 2*I*(↑Real.pi/2) = ↑Real.pi*I by ring,exp_pi_mul_I] at z
  linear_combination z / 2

end Duality
end Toroidal
end SingleWave.Physics

import SFF.SplitMatrix
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ} (D : ArrayData N)
  (l : Density N →L[ℂ] ℂ) (zero : ∀ f, l (D.equation f) = 0)
include zero
theorem domination :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ f, ‖l f‖ ≤ C * volume f := by
  obtain ⟨B,b,w⟩ := split_matrix D
  let C := 4 * ‖l‖ * B
  have c : 0 ≤ C := by unfold C;positivity
  have a (n : ℕ) (f : Density N) : ‖l f‖ ≤ C * volume f + (1/2)^n * ‖l‖ * ‖f‖ := by
    induction n generalizing f with
    | zero =>
      rw [pow_zero,one_mul]
      exact (l.le_opNorm f).trans (le_add_of_nonneg_left (mul_nonneg c (volume_pos f)))
    | succ n ih =>
      obtain ⟨g,h,k,e⟩ := w f
      have d : l f = -2*(l (D.boundaryOp f - g) + l g) := by
        have t := zero f
        change l ((1/2:ℂ) • f + D.boundaryOp f) = 0 at t
        rw [map_add,map_smul,smul_eq_mul] at t
        rw [map_sub,sub_add_cancel]
        linear_combination 2 * t
      rw [d,norm_mul,norm_neg,norm_ofNat]
      have u := (l.le_opNorm _).trans (mul_le_mul_of_nonneg_left e (norm_nonneg _))
      refine (mul_le_mul_of_nonneg_left ((norm_add_le ..).trans (add_le_add u (ih g)))
        (by norm_num : (0:ℝ) ≤ 2)).trans ?_
      have i := mul_le_mul_of_nonneg_left k c
      have j := mul_le_mul_of_nonneg_left h (by positivity : (0:ℝ) ≤ (1/2)^n*‖l‖)
      rw [pow_succ]
      unfold C at *
      linarith
  refine ⟨C,c,fun f => ?_⟩
  have e := ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2)
    (by norm_num)).mul_const ‖l‖).mul_const ‖f‖
  have r := tendsto_const_nhds (x:=C * volume f) |>.add e
  simp only [zero_mul,add_zero] at r
  exact ge_of_tendsto r (.of_forall fun n => a n f)

end Duality
end Toroidal
end SingleWave.Physics

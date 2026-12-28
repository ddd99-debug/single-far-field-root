import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import SFF.LocalSeries
noncomputable section
open Set Filter Topology
open scoped Nat
namespace SingleWave.Seed

/-- Power-series coefficients of r j_l(r), prior to multiplication by (2l+1)!!. -/
def coeff : ℕ → ℕ → ℝ
  | 0, m => 1 / ↑((2*m+1)!)
  | n+1, m => coeff n m / (2*n+2*m+3 : ℝ)

lemma coeff_succ (n m : ℕ) : coeff (n+1) m = coeff n m / (2*n+2*m+3 : ℝ) := by
  rw [coeff]

lemma coeff_pos (n m : ℕ) : 0 < coeff n m := by
  induction n with
  | zero => rw [coeff];positivity
  | succ n ih => rw [coeff];positivity

lemma coeff_shift (n m : ℕ) :
    coeff n (m+1) = coeff (n+1) m / (2*m+2 : ℝ) := by
  induction n with
  | zero =>
    rw [coeff,coeff,coeff,show 2*(m+1)+1 = (2*m+1)+1+1 by omega,
      Nat.factorial_succ (2*m+1+1),Nat.factorial_succ (2*m+1)]
    push_cast
    field_simp
    ring
  | succ n h =>
    rw [coeff,h,coeff_succ (n+1) m]
    push_cast
    field_simp
    ring

lemma coeff_zero (n : ℕ) : oddFactor n * coeff n 0 = 1 := by
  induction n with
  | zero => norm_num [coeff,oddFactor]
  | succ n h =>
    rw [coeff,oddFactor]
    simp only [Nat.cast_zero,mul_zero,add_zero]
    field_simp
    exact h

def jt (n : ℕ) (r : ℝ) (m : ℕ) := (-1:ℝ)^m * r^(2*m+n+1) * coeff n m

lemma jt_zero (r : ℝ) : HasSum (jt 0 r) (J 0 r) := by
  simp only [J,F,one_mul,zero_mul,sub_zero]
  exact (Real.hasSum_sin r).congr_fun fun m => by simp [jt,coeff,div_eq_mul_inv]

lemma jt_one {r : ℝ} (hr : 0 < r) : HasSum (jt 1 r) (J 1 r) := by
  have h := (hasSum_nat_add_iff' 1).mpr
    (((Real.hasSum_sin r).div_const r).sub (Real.hasSum_cos r))
  simp only [Finset.sum_range_one,mul_zero,zero_add,Nat.factorial_one,Nat.factorial_zero,
    Nat.cast_one,pow_zero,pow_one,one_mul,div_one,div_self hr.ne',sub_self,sub_zero] at h
  simp only [J,F,one_mul,zero_mul,sub_zero,add_zero]
  apply h.congr_fun
  intro m
  rw [jt,coeff,coeff,show 2*(m+1)+1 = 2*m+1+1+1 by omega,show 2*(m+1) = 2*m+1+1 by omega,
    Nat.factorial_succ (2*m+1+1),Nat.factorial_succ (2*m+1)]
  push_cast
  rw [pow_succ (-1:ℝ) m,pow_succ r (2*m+1+1)]
  field_simp
  ring

lemma jt_step {r : ℝ} (hr : 0 < r) (n m : ℕ) :
    jt (n+2) r m = (2*(n:ℝ)+3)/r * jt (n+1) r (m+1) - jt n r (m+1) := by
  unfold jt
  rw [coeff_shift,coeff_shift,coeff_succ (n+1) m,
    show 2*(m+1)+(n+1)+1 = (2*m+(n+2)+1)+1 by omega,
    show 2*(m+1)+n+1 = 2*m+(n+2)+1 by omega,pow_succ (-1:ℝ) m,
    pow_succ r (2*m+(n+2)+1)]
  push_cast
  field_simp
  ring

/-- Exact connection to the original recurrence, with neither order nor
    power-series cutoff. -/
theorem jt_sum (n : ℕ) {r : ℝ} (hr : 0 < r) : HasSum (jt n r) (J n r) := by
  induction n using Nat.twoStepInduction with
  | zero => exact jt_zero r
  | one => exact jt_one hr
  | more n a b =>
    have h := (hasSum_nat_add_iff' 1).mpr ((b.mul_left ((2*(n:ℝ)+3)/r)).sub a)
    have e : (2*(n:ℝ)+3)/r * jt (n+1) r 0 - jt n r 0 = 0 := by
      simp [jt,coeff]
      field_simp
      ring
    rw [Finset.sum_range_one,e,sub_zero] at h
    exact h.congr_fun (jt_step hr n)

end SingleWave.Seed

import SFF.Target
noncomputable section
open Set Filter Topology Real
namespace SingleWave
namespace Seed

theorem oddFactor_pos (n : ℕ) : 0 < oddFactor n := by
  induction n with
  | zero => exact one_pos
  | succ n h =>
    rw [oddFactor]
    positivity

def scaled (n : ℕ) (r : ℝ) := r^n * J n r

lemma scaled_zero (n : ℕ) : scaled n 0 = 0 := by
  cases n with
  | zero => simp [scaled,J,F]
  | succ n => simp [scaled]

lemma scaled_cont (n : ℕ) : Continuous (scaled n) := by
  induction n using Nat.twoStepInduction with
  | zero =>
    unfold scaled
    simp [J,F]
    fun_prop
  | one =>
    have e : scaled 1 = fun r => sin r - r*cos r := by
      funext r
      by_cases hr : r = 0
      · simp [hr,scaled_zero]
      simp [scaled,J,F]
      field_simp
    rw [e]
    fun_prop
  | more n a b =>
    have e : scaled (n+2) = fun r => (2*(n:ℝ)+3) * scaled (n+1) r - r^2 * scaled n r := by
      funext r
      by_cases hr : r = 0
      · simp [hr,scaled_zero]
      simp only [scaled,J,F]
      field_simp
      ring
    rw [e]
    fun_prop

lemma scaled_diff (n : ℕ) (r : ℝ) (hr : 0 < r) :
    HasDerivAt (scaled (n+1)) (r^(n+1)*J n r) r := by
  have d := ((hasDerivAt_id' r).pow (n+1)).mul (deriv_pair 1 0 n r hr).2
  convert! d using 1
  simp only [J,Pi.pow_apply,Nat.add_sub_cancel,Nat.cast_add,Nat.cast_one]
  field_simp
  ring

def major (n : ℕ) (r : ℝ) : ℝ := r^(2*n+3) / oddFactor (n+1)

lemma major_diff (n : ℕ) (r : ℝ) : HasDerivAt (major n)
    (r^(n+1) * (r^(n+1)/oddFactor n)) r := by
  have d := ((hasDerivAt_id' r).pow (2*n+3)).div_const (oddFactor (n+1))
  convert! d using 1
  rw [show (2*n+3-1) = (n+1)+(n+1) by omega,pow_add,oddFactor]
  push_cast
  have := oddFactor_pos n
  field_simp
  ring

/-- A derivative comparison at the regular endpoint avoids numerical
    cancellation in the upward three-term recurrence. -/
lemma scaled_upper (n : ℕ) (sgn : ℝ) (ih : ∀ r, 0 < r → sgn * J n r ≤ r^(n+1)/oddFactor n)
    (r : ℝ) (hr : 0 ≤ r) : sgn * scaled (n+1) r ≤ major n r := by
  let g := fun t => major n t - sgn * scaled (n+1) t
  have h : MonotoneOn g (Ici 0) := by
    have d (s : ℝ) (hs : 0 < s) := (major_diff n s).sub
      ((scaled_diff n s hs).const_mul sgn)
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · have cc := scaled_cont (n+1)
      unfold g major
      fun_prop
    · intro s hs
      rw [interior_Ici] at hs
      exact (d s hs).differentiableAt.differentiableWithinAt
    · intro s hs
      rw [interior_Ici] at hs
      have hs' : 0 < s := hs
      change 0 ≤ deriv (major n - (fun x => sgn * scaled (n+1) x)) s
      rw [(d s hs).deriv]
      linarith only [mul_le_mul_of_nonneg_left (ih s hs') (pow_nonneg hs'.le (n+1))]
  have hh := h (mem_Ici.mpr le_rfl) (mem_Ici.mpr hr) hr
  have ez : major n 0 = 0 := by simp [major]
  simpa [g,ez,scaled_zero,sub_nonneg] using hh

theorem regular_J_bound (n : ℕ) (r : ℝ) (hr : 0 < r) :
    |J n r| ≤ r^(n+1)/oddFactor n := by
  induction n generalizing r with
  | zero =>
    simp [J,F,oddFactor]
    exact Real.abs_sin_le_abs.trans (abs_of_nonneg hr.le).le
  | succ n ih =>
    have p := scaled_upper n 1 (fun s hs => by
      rw [one_mul]
      exact (le_abs_self (J n s)).trans (ih s hs)) r hr.le
    have q := scaled_upper n (-1) (fun s hs => by
      rw [neg_one_mul]
      exact (neg_le_abs (J n s)).trans (ih s hs)) r hr.le
    apply le_of_mul_le_mul_left _ (pow_pos hr (n+1))
    rw [← abs_of_pos (pow_pos hr (n+1)), ← abs_mul, abs_of_pos (pow_pos hr (n+1))]
    have e : r^(n+1) * (r^(n+1+1)/oddFactor (n+1)) = major n r := by
      rw [← mul_div_assoc,← pow_add, show n+1+(n+1+1)=2*n+3 by omega]
      rfl
    rw [e,abs_le]
    change -major n r ≤ scaled (n+1) r ∧ scaled (n+1) r ≤ major n r
    constructor <;> linarith
end Seed
end SingleWave

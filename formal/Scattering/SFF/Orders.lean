import SFF.Radial
import Mathlib.Analysis.Calculus.Deriv.MeanValue

/-! Riccati–Bessel recurrence and exclusion of all orders ≥ 7. -/
noncomputable section
open Real Set
namespace SingleWave.Seed

/-- F x y n r = r (x jₙ(r) + y yₙ(r)). -/
def F (x y : ℝ) : ℕ → ℝ → ℝ
  | 0, r => x * sin r - y * cos r
  | 1, r => (x * sin r - y * cos r) / r - (x * cos r + y * sin r)
  | n+2, r => (2*(n:ℝ)+3)/r * F x y (n+1) r - F x y n r

def D (x y : ℝ) (n : ℕ) (r : ℝ) :=
  ((n:ℝ)+1)/r * F x y n r - F x y (n+1) r

lemma deriv_pair (x y : ℝ) (n : ℕ) (r : ℝ) (hr : 0 < r) :
    HasDerivAt (F x y n) (D x y n r) r ∧
    HasDerivAt (F x y (n+1)) (F x y n r - ((n:ℝ)+1)/r * F x y (n+1) r) r := by
  induction n with
  | zero =>
    have h := ((Real.hasDerivAt_sin r).const_mul x).sub ((Real.hasDerivAt_cos r).const_mul y)
    have g := ((Real.hasDerivAt_cos r).const_mul x).add ((Real.hasDerivAt_sin r).const_mul y)
    constructor
    · convert! h using 1
      unfold D
      simp only [F, Nat.cast_zero]
      ring
    · convert! (h.div (hasDerivAt_id' r) hr.ne').sub g using 1
      simp only [F,Nat.cast_zero,Pi.sub_apply]
      field_simp
      ring
  | succ n ih =>
    obtain ⟨h,g⟩ := ih
    have t := (hasDerivAt_const r (2*(n:ℝ)+3)).div (hasDerivAt_id' r) hr.ne'
    constructor
    · convert! g using 1
      simp only [D,F,Nat.cast_succ]
      ring
    · convert! (t.mul g).sub h using 1
      simp only [D,F,Nat.cast_succ,Pi.div_apply]
      field_simp
      ring

lemma deriv_D (x y : ℝ) (n : ℕ) (r : ℝ) (hr : 0 < r) :
    HasDerivAt (D x y n) ((n*((n:ℝ)+1)/r^2 - 1)*F x y n r) r := by
  obtain ⟨h,g⟩ := deriv_pair x y n r hr
  have t := (hasDerivAt_const r ((n:ℝ)+1)).div (hasDerivAt_id' r) hr.ne'
  convert! (t.mul h).sub g using 1
  simp only [D,Pi.div_apply]
  field_simp
  ring

lemma initial_unique {x y : ℝ} (n : ℕ) (r : ℝ) (h : F x y n r = 0)
    (g : F x y (n+1) r = 0) : x = 0 ∧ y = 0 := by
  induction n with
  | zero =>
    simp only [F] at h g
    rw [h,zero_div,zero_sub,neg_eq_zero] at g
    constructor
    · linear_combination sin r * h + cos r * g - x * sin_sq_add_cos_sq r
    · linear_combination -cos r * h + sin r * g - y * sin_sq_add_cos_sq r
  | succ n ih =>
    apply ih _ h
    rw [F,h,mul_zero,zero_sub,neg_eq_zero] at g
    exact g

theorem high_no_two_zeros (x y : ℝ) (active : ¬ (x = 0 ∧ y = 0))
    {n : ℕ} (hn : 7 ≤ n) (inner : F x y n a = 0) : F x y n b ≠ 0 := by
  let H := F x y n * D x y n
  have diff (r : ℝ) (hr : 0 < r) := (deriv_pair x y n r hr).1.mul (deriv_D x y n r hr)
  have inc : StrictMonoOn H (Icc a b) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc a b)
    · intro r hr
      exact (diff r (a_pos.trans_le hr.1)).continuousAt.continuousWithinAt
    intro r hr
    have h := interior_subset hr
    have rp := a_pos.trans_le h.1
    have r7 : r < 7 := by linarith [h.2,boundsB.2]
    have n7 : (7:ℝ) ≤ n := by exact_mod_cast hn
    have coeff : 0 < (n:ℝ)*(n+1)/r^2 - 1 := by
      rw [sub_pos,lt_div_iff₀ (sq_pos_of_pos rp)]
      nlinarith
    change 0 < deriv (F x y n * D x y n) r
    rw [(diff r rp).deriv]
    by_cases hz : F x y n r = 0
    · have ne : D x y n r ≠ 0 := by
        rw [D,hz,mul_zero,zero_sub,neg_ne_zero]
        intro hbad
        exact active (initial_unique n r hz hbad)
      rw [hz,zero_mul,add_zero]
      exact mul_self_pos.mpr ne
    · have pos := mul_pos coeff (sq_pos_of_ne_zero hz)
      nlinarith only [pos,sq_nonneg (D x y n r)]
  intro outer
  have impossible := inc (left_mem_Icc.mpr ordered.le) (right_mem_Icc.mpr ordered.le) ordered
  simp [H,inner,outer] at impossible

abbrev J (n : ℕ) := F 1 0 n
abbrev Y (n : ℕ) := F 0 1 n

lemma combination (x y : ℝ) (r : ℝ) (n : ℕ) :
    F x y n r = x * J n r + y * Y n r := by
  induction n using Nat.twoStepInduction with
  | zero => unfold J Y; simp [F,sub_eq_add_neg]
  | one => unfold J Y; simp only [F]; ring
  | more n ih jh =>
    unfold J Y at *
    simp only [F,jh,ih]
    ring

lemma wronskian (n : ℕ) (r : ℝ) :
    J (n+1) r * Y n r - J n r * Y (n+1) r = 1 := by
  induction n with
  | zero =>
    unfold J Y
    simp only [F]
    linear_combination Real.sin_sq_add_cos_sq r
  | succ n ih =>
    unfold J Y at *
    simp only [F]
    linear_combination ih

def test (n : ℕ) := J n b * Y n a - Y n b * J n a

lemma high_nonresonance {n : ℕ} (hn : 7 ≤ n) : test n ≠ 0 := by
  have active : ¬ (Y n a = 0 ∧ -J n a = 0) := by
    rintro ⟨h,g⟩
    have w := wronskian n a
    simp [h,neg_eq_zero.mp g] at w
  have ha : F (Y n a) (-J n a) n a = 0 := by rw [combination]; ring
  have hb := high_no_two_zeros _ _ active hn ha
  rw [combination] at hb
  convert! hb using 1
  unfold test
  ring

end SingleWave.Seed

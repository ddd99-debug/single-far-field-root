import SFF.EntireRadial
noncomputable section
open Set Filter Topology
open scoped Nat
namespace SingleWave.Seed

/-- Homogeneous Legendre polynomial in the axial coordinate and the
    squared radius. This representation also covers isotropic complex x. -/
def solid : ℕ → ℂ → ℂ → ℂ
  | 0, _, _ => 1
  | 1, t, _ => t
  | n+2, t, q =>
    ((2*n+3:ℂ)/(n+2)) * t * solid (n+1) t q - ((n+1:ℂ)/(n+2)) * q * solid n t q

lemma solid_ray (n : ℕ) (z : ℂ) (a : ℝ) :
    solid n (z*a) (z^2) = z^n * leg n a := by
  induction n using Nat.twoStepInduction with
  | zero => simp [solid,leg]
  | one => simp [solid,leg]
  | more n ih jh =>
    rw [solid,ih,jh,leg]
    push_cast
    rw [pow_succ z,pow_succ z]
    have nz : (n:ℂ)+2 ≠ 0 := by exact_mod_cast (by omega : n+2 ≠ 0)
    field_simp
    ring

lemma solid_bound {t q : ℂ} {M : ℝ} (ht : ‖t‖ ≤ M) (hq : ‖q‖ ≤ M^2) (n : ℕ) :
    ‖solid n t q‖ ≤ (3*M)^n := by
  have hp := (norm_nonneg t).trans ht
  induction n using Nat.twoStepInduction with
  | zero => simp [solid]
  | one => rw [solid,pow_one];linarith
  | more n ih jh =>
    have a : ‖(2*n+3:ℂ)/(n+2)‖ ≤ 2 := by
      rw [show (2*n+3:ℂ)/(n+2) = (((2*n+3:ℝ)/(n+2):ℝ):ℂ) by push_cast;rfl,
        Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (by positivity),div_le_iff₀ (by positivity)]
      linarith
    have b : ‖(n+1:ℂ)/(n+2)‖ ≤ 1 := by
      rw [show (n+1:ℂ)/(n+2) = (((n+1:ℝ)/(n+2):ℝ):ℂ) by push_cast;rfl,
        Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (by positivity),div_le_iff₀ (by positivity)]
      linarith
    rw [solid]
    apply (norm_sub_le ..).trans
    simp only [norm_mul]
    apply (add_le_add (mul_le_mul (mul_le_mul a ht (by positivity) (by positivity))
        jh (by positivity) (by positivity))
      (mul_le_mul (mul_le_mul b hq (by positivity) (by positivity)) ih
        (by positivity) (by positivity))).trans
    rw [pow_succ _ (n+1),pow_succ _ n]
    nlinarith only [show 0 ≤ M^2 * (3*M)^n by positivity]

def entireMode (l : ℕ) (t q : ℂ) := solid l t q * profile l q

theorem mode_bound {t q : ℂ} {M : ℝ} (ht : ‖t‖ ≤ M) (hq : ‖q‖ ≤ M^2) (l : ℕ) :
    ‖entireMode l t q‖ ≤ (3*M)^l * Real.exp (M^2/6) := by
  have hp := (norm_nonneg t).trans ht
  rw [entireMode,norm_mul]
  exact mul_le_mul (solid_bound ht hq _) ((profile_bound l q).trans
    (Real.exp_le_exp.mpr (by linarith))) (norm_nonneg _) (by positivity)

theorem mode_real (l : ℕ) (x : Space) :
    entireMode l ((inner ℝ axis.val x:ℝ):ℂ) ((‖x‖:ℂ)^2) = (basis l x:ℂ) := by
  by_cases hx : x = 0
  · subst x
    have e := solid_ray l 0 1
    simp only [ne_eq,OfNat.ofNat_ne_zero,not_false_eq_true,zero_pow,leg_one,
      Complex.ofReal_one,mul_one] at e
    cases l <;> simp [entireMode,profile_zero,e,basis]
  have h := norm_pos_iff.mpr hx
  have a : (inner ℝ axis.val x : ℂ) =
      (‖x‖:ℂ) * ((inner ℝ axis.val x / ‖x‖ : ℝ):ℂ) := by
    exact_mod_cast (mul_div_cancel₀ (inner ℝ axis.val x) h.ne').symm
  rw [entireMode,a,solid_ray,mul_right_comm,profile_real l h,basis,if_neg hx]
  push_cast
  rfl

theorem mode_imaginary (l : ℕ) (r a : ℝ) :
    ∃ b : ℝ, 1 ≤ b ∧ entireMode l (Complex.I*r*a) ((Complex.I*r)^2) =
      (Complex.I*r)^l * b * leg l a := by
  obtain ⟨b,hb,e⟩ := imaginary l r
  refine ⟨b,hb,?_⟩
  rw [entireMode,solid_ray,mul_pow Complex.I _ 2,Complex.I_sq,neg_one_mul,e,mul_right_comm]

end SingleWave.Seed

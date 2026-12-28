import SFF.DiskSharp
import SFF.DiskDerivative
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Disk

/-- Combined-field factor at k = 1, η = 1. -/
def bracket (n : ℕ) : ℂ := ((deriv (cylinder n) h : ℝ):ℂ) - (J n:ℂ) * Complex.I

def multiplier (n : ℕ) : ℂ :=
  ((π*h/2:ℝ):ℂ) * Complex.I * H n * bracket n

lemma mode_norm (n : ℕ) : ‖multiplier n‖ = π*h/2 * ‖H n‖ * ‖bracket n‖ := by
  have a := radius.1
  rw [multiplier,norm_mul,norm_mul,norm_mul,Complex.norm_I,mul_one,Complex.norm_real,
    Real.norm_eq_abs,abs_of_pos (by positivity)]

lemma low : 1/4096 ≤ ‖multiplier 0‖ := by
  have a : 1/2 ≤ ‖H 0‖ := by
    apply first.trans
    apply (le_abs_self _).trans
    simpa [H] using Complex.abs_re_le_norm (H 0)
  have b : 1/2 ≤ ‖bracket 0‖ := by
    apply first.trans
    apply (le_abs_self _).trans
    simpa [bracket] using Complex.abs_im_le_norm (bracket 0)
  rw [mode_norm,radius.2]
  have c : 1/1024 ≤ π*(1/512)/2 := by linarith [pi_gt_three]
  exact le_trans (by norm_num : (1:ℝ)/4096 ≤ 1/1024*(1/2)*(1/2))
    (mul_le_mul (mul_le_mul c a (by norm_num) (by positivity)) b (by norm_num) (by positivity))

lemma high (n : ℕ) : 1/32 ≤ ‖multiplier (n+1)‖ := by
  have hx := pos
  have hp := radius.1
  have a : (↑(n !):ℝ)/(8*x^(n+1)) ≤ ‖H (n+1)‖ := by
    have e := sharp_Y (Nat.succ_pos n)
    apply le_trans e
    simpa [H] using Complex.abs_im_le_norm (H (n+1))
  have b : x^(n+1) / (4*h*↑(n !)) ≤ ‖bracket (n+1)‖ := by
    apply (slope_lower n).trans
    apply (le_abs_self _).trans
    simpa only [bracket,(cylinder_deriv (n+1)).deriv,Complex.sub_re,Complex.ofReal_re,
      Complex.mul_I_re,Complex.ofReal_im,neg_zero,sub_zero] using
      Complex.abs_re_le_norm (bracket (n+1))
  rw [mode_norm]
  apply le_trans _ (mul_le_mul (mul_le_mul_of_nonneg_left a
    (by positivity : 0 ≤ π*h/2)) b (by positivity) (by positivity))
  field_simp
  linarith [pi_gt_three]

theorem separation (n : ℕ) : 1/4096 ≤ ‖multiplier n‖ := by
  cases n with
  | zero => exact low
  | succ n => exact le_trans (by norm_num) (high n)

lemma not_zero (n : ℕ) : multiplier n ≠ 0 :=
  norm_pos_iff.mp (lt_of_lt_of_le (by norm_num) (separation n))

def mode (m : ℤ) := multiplier m.natAbs

theorem division (b : ℤ → ℂ) (m : ℤ) : ‖b m / mode m‖ ≤ 4096*‖b m‖ := by
  rw [mode,norm_div,div_le_iff₀ (norm_pos_iff.mpr (not_zero _))]
  linarith only [mul_le_mul_of_nonneg_left (separation m.natAbs) (norm_nonneg (b m))]

theorem solve (b : ℤ → ℂ) (hb : Summable (fun m => ‖b m‖)) :
    ∃! σ : ℤ → ℂ, (∀ m, mode m * σ m = b m) ∧
    Summable (fun m => ‖σ m‖) ∧ (∑' m, ‖σ m‖) ≤ 4096*(∑' m, ‖b m‖) := by
  have s := hb.mul_left 4096
  have v := s.of_nonneg_of_le (fun m => norm_nonneg (b m / mode m)) (division b)
  refine ⟨fun m => b m / mode m,⟨fun m => mul_div_cancel₀ _ (not_zero _),v,?_⟩,?_⟩
  · simpa only [tsum_mul_left] using v.tsum_le_tsum (division b) s
  · intro σ e
    funext m
    exact (eq_div_iff (not_zero m.natAbs)).mpr ((mul_comm _ _).trans (e.1 m))

end SingleWave.Disk

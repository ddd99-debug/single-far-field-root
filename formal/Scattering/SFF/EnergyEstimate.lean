import SFF.Divergence
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

variable {k t C : ℝ} {w : Wave} {φ : Cut}

lemma shell_zero {x : Space} (h : w x = 0) : shell φ w x = 0 := by
  simp [shell,current,h]

lemma shell_off {x : Space} (h : fderiv ℝ φ x = 0) : shell φ w x = 0 := by
  simp [shell,h]

theorem Test.shell_smooth (b : Test φ w) : Continuous (shell φ w) := by
  rw [continuous_iff_continuousAt]
  intro x
  by_cases hx : x ∈ tsupport (fderiv ℝ φ)
  · unfold shell
    have each (i : Fin 3) : ContinuousAt (fun y => fderiv ℝ φ y (frame i) • current w (frame i) y) x :=
      (((b.smooth.continuous_fderiv one_ne_zero).clm_apply continuous_const).continuousAt).smul
        (current_smooth (b.regular x hx) _).continuousAt
    simp only [Fin.sum_univ_three]
    exact ((each 0).add (each 1)).add (each 2)
  · apply (continuousAt_const (y := (0:ℂ))).congr
    filter_upwards [notMem_tsupport_iff_eventuallyEq.mp hx] with y hy
    exact (shell_off hy).symm

theorem Test.compact (b : Test φ w) : HasCompactSupport (shell φ w) := by
  apply (b.support.fderiv ℝ).mono
  intro x hx
  exact fun hz => hx (shell_off hz)

lemma Test.integrable_shell (b : Test φ w) : Integrable (shell φ w) :=
  b.shell_smooth.integrable_of_hasCompactSupport b.compact

def cost (k : ℝ) (φ : Cut) (w : Wave) (x : Space) :=
  φ x * (k^2 * val2 w x) + ‖shell φ w x‖

lemma cost_integrable (a : Field k w) (b : Test φ w) : Integrable (cost k φ w) := by
  have c : Continuous (val2 w) := a.cont.norm.pow 2
  have h : Continuous (fun x => φ x * (k^2 * val2 w x)) :=
    b.smooth.continuous.mul (continuous_const.mul c)
  exact (h.integrable_of_hasCompactSupport
    (show HasCompactSupport (φ * (fun x => k^2 * val2 w x)) from b.support.mul_right)).add
      b.integrable_shell.norm

lemma kinetic_bound (a : Field k w) (b : Test φ w) (ht : 0 < t)
    (hc : ∀ y, deriv Real.smoothTransition y ≤ C) (x : Space) :
    φ x * step t (val2 w x) * kinetic w x ≤ (div φ (step t) w x).re + cost k φ w x := by
  rw [divergence a b (mask_step ht)]
  simp only [add_re,smul_re,ofReal_re,smul_eq_mul,cost]
  obtain ⟨l,u⟩ := step_bounds t (val2 w x)
  have p := b.positive x
  have hh : 0 ≤ val2 w x := sq_nonneg _
  have y : -(step t (val2 w x) * (shell φ w x).re) ≤ ‖shell φ w x‖ := by
    rw [← mul_neg]
    exact (mul_le_mul_of_nonneg_left
      ((neg_le_abs _).trans (abs_re_le_norm _)) l).trans
        (mul_le_of_le_one_left (norm_nonneg _) u)
  have hd : 0 ≤ deriv (step t) (val2 w x) := by
    rcases hh.eq_or_lt with e | e
    · rw [← e,(mask_step ht).vanish.deriv_eq,deriv_const]
    · exact (step_deriv ht hc e).1
  have cp := cross_pos w x
  linarith only [y,mul_nonneg (mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) p) hd) cp,
    mul_le_mul_of_nonneg_left u (mul_nonneg p (mul_nonneg (sq_nonneg k) hh))]

def part (φ : Cut) (w : Wave) (t : ℝ) (x : Space) :=
  step t (val2 w x)^2 * (shell φ w x).im

theorem estimate (a : Field k w) (b : Test φ w) (ht : 0 < t) (hc₀ : 0 ≤ C)
    (hc : ∀ y, deriv Real.smoothTransition y ≤ C) (x : Space) :
    |(div φ (fun y => step t y ^ 2) w x).im - part φ w t x| ≤
    4*t*C * ((div φ (step t) w x).re + cost k φ w x) := by
  have kb := kinetic_bound a b ht hc x
  have h := b.positive x
  have l := (step_bounds t (val2 w x)).1
  have g : 0 ≤ kinetic w x := Finset.sum_nonneg fun i _ => sq_nonneg _
  refine le_trans ?_ (mul_le_mul_of_nonneg_left kb (by positivity))
  rw [divergence a b (mask_step ht).square]
  simp only [add_im,smul_im,ofReal_im,smul_eq_mul,mul_zero,add_zero,part,
    add_sub_cancel_left]
  have s := (step_smooth ht).differentiable one_ne_zero (val2 w x)
  rw [show (fun y => step t y ^ 2) = step t ^ 2 from rfl, (s.hasDerivAt.pow 2).deriv]
  have hval : 0 ≤ val2 w x := sq_nonneg _
  rcases hval.eq_or_lt with e | e
  · rw [← e, (mask_step ht).vanish.eq_of_nhds]
    norm_num
  obtain ⟨dp,du⟩ := step_deriv ht hc e
  rw [abs_mul,abs_of_nonneg (by positivity)]
  apply (mul_le_mul_of_nonneg_left ((abs_im_le_norm _).trans (cross_bound w x))
    (by positivity)).trans
  norm_num
  linarith only [mul_le_mul_of_nonneg_left du
    (mul_nonneg (mul_nonneg h l) g)]

end SingleWave.Energy

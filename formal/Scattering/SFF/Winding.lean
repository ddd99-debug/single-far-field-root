import SFF.Compatibility
import Mathlib.Analysis.Complex.CoveringMap
import Mathlib.Analysis.SpecialFunctions.Complex.Log

/-! Winding is measured by the change of a continuous complex logarithm on
    the lifted parameter line. In particular the integer is never an input
    attached to a loop by convention. -/
noncomputable section
open Complex
open scoped Real
namespace SingleWave

def Winds (f : ℝ → ℂ) (n : ℤ) : Prop :=
  ∃ l : ℝ → ℂ, Continuous l ∧ (∀ t, exp (l t) = f t) ∧
    ∀ t, l (t + 2*π) = l t + n * (2 * π * I)

namespace Winds
variable {f g : ℝ → ℂ} {m n : ℤ}

lemma ne (h : Winds f n) (t : ℝ) : f t ≠ 0 := by
  obtain ⟨l,_,hl,_⟩ := h
  exact (hl t) ▸ exp_ne_zero _

lemma continuous (h : Winds f n) : Continuous f := by
  obtain ⟨l,hl,he,_⟩ := h
  rw [← funext he]
  exact continuous_exp.comp hl

lemma periodic (h : Winds f n) : Function.Periodic f (2*π) := by
  obtain ⟨l,_,he,hw⟩ := h
  intro t
  rw [← he,hw,exp_add, exp_int_mul_two_pi_mul_I, mul_one,he]

theorem unique (h : Winds f n) (h' : Winds f m) : n = m := by
  obtain ⟨l,hl,e,p⟩ := h
  obtain ⟨v,hv,e',p'⟩ := h'
  let D : ℝ → ℂ := fun t => l t - v t
  have eq : ∀ t, exp (D t) = 1 := fun t => by
    rw [show D t = l t - v t from rfl,exp_sub,e,e',div_self]
    exact (e t) ▸ exp_ne_zero _
  have fixed : D = fun _ => D 0 := by
    apply isCoveringMap_exp.eq_of_comp_eq (hl.sub hv) continuous_const _ (0:ℝ) rfl
    funext t
    exact Subtype.ext ((eq t).trans (eq 0).symm)
  have same : D (0 + 2*π) = D 0 := congrFun fixed _
  unfold D at same
  rw [p,p'] at same
  have hn : (n:ℂ) = m := by
    apply mul_right_cancel₀ (show (2 * (π:ℂ) * I) ≠ 0 from
      mul_ne_zero (mul_ne_zero two_ne_zero (ofReal_ne_zero.mpr Real.pi_ne_zero)) I_ne_zero)
    linear_combination same
  exact_mod_cast hn

theorem mul_const (h : Winds f n) {z : ℂ} (hz : z ≠ 0) :
    Winds (fun t => z * f t) n := by
  obtain ⟨l,hl,e,p⟩ := h
  refine ⟨fun t => log z + l t,continuous_const.add hl,?_,?_⟩
  · intro t
    rw [exp_add,exp_log hz,e]
  · intro t
    dsimp only
    rw [p,add_assoc]

/-- A small error admits a single-valued logarithmic correction. -/
theorem perturb (h : Winds f n) (cont : Continuous g) (per : Function.Periodic g (2*π))
    (small : ∀ t, ‖g t - f t‖ < ‖f t‖) : Winds g n := by
  have c : Continuous (fun t => g t / f t) := cont.div h.continuous h.ne
  have mem : ∀ t, g t / f t ∈ slitPlane := by
    intro t
    apply ball_one_subset_slitPlane
    rw [Metric.mem_ball, dist_eq_norm, div_sub_one (h.ne t), norm_div]
    exact (div_lt_one (norm_pos_iff.mpr (h.ne t))).mpr (small t)
  have periodic := h.periodic
  have nz := h.ne
  obtain ⟨l,hl,e,p⟩ := h
  refine ⟨fun t => l t + log (g t / f t), hl.add ?_, ?_, ?_⟩
  · exact continuous_iff_continuousAt.mpr fun t =>
      ContinuousAt.comp (x := t) (f := fun s => g s / f s) (g := log)
        (continuousAt_clog (mem t)) c.continuousAt
  · intro t
    rw [exp_add,exp_log (slitPlane_ne_zero (mem t)),e,mul_div_cancel₀ _ (nz t)]
  · intro t
    dsimp only
    rw [p,per t,periodic t]
    abel

lemma basic (n : ℤ) : Winds (fun t : ℝ => exp (n * (t:ℂ) * I)) n := by
  refine ⟨fun t => n * (t:ℂ) * I,by fun_prop,fun _ => rfl,?_⟩
  intro t
  push_cast
  ring

end Winds

namespace Mat

def plus (M : Mat) : ℂ := ⟨(M.a + M.d)/2,(M.c - M.b)/2⟩
def minus (M : Mat) : ℂ := ⟨(M.a - M.d)/2,(M.c + M.b)/2⟩

lemma harmonics (M : Mat) (t : ℝ) :
    M.loop t = M.plus * exp ((t:ℂ)*I) + M.minus * exp (((-t:ℝ):ℂ)*I) := by
  apply Complex.ext <;> simp only [loop,plus,minus,add_re,add_im,mul_re,mul_im,
    exp_ofReal_mul_I_re,exp_ofReal_mul_I_im,Real.cos_neg,Real.sin_neg] <;> ring

lemma difference (M : Mat) : ‖M.plus‖^2 - ‖M.minus‖^2 = M.det := by
  rw [Complex.sq_norm,Complex.sq_norm,normSq_apply,normSq_apply]
  unfold plus minus det
  dsimp
  ring

lemma loop_continuous (M : Mat) : Continuous M.loop := by
  simp only [show M.loop = fun t => _ from funext M.harmonics]
  fun_prop

lemma loop_periodic (M : Mat) : Function.Periodic M.loop (2*π) := by
  intro t
  simp [loop]

theorem winds_positive {M : Mat} (p : 0 < M.det) : Winds M.loop 1 := by
  have lt : ‖M.minus‖ < ‖M.plus‖ := by
    nlinarith [M.difference,norm_nonneg M.minus,norm_nonneg M.plus]
  have h : Winds (fun t : ℝ => exp ((t:ℂ)*I)) 1 := by simpa using Winds.basic 1
  have hp := norm_pos_iff.mp ((norm_nonneg _).trans_lt lt)
  apply (h.mul_const hp).perturb M.loop_continuous M.loop_periodic
  intro t
  rw [harmonics,add_sub_cancel_left,norm_mul,norm_mul,
    norm_exp_ofReal_mul_I,norm_exp_ofReal_mul_I,mul_one,mul_one]
  exact lt

theorem winds_negative {M : Mat} (p : M.det < 0) : Winds M.loop (-1) := by
  have lt : ‖M.plus‖ < ‖M.minus‖ := by
    nlinarith [M.difference,norm_nonneg M.minus,norm_nonneg M.plus]
  have h : Winds (fun t : ℝ => exp (((-t:ℝ):ℂ)*I)) (-1) := by
    simpa only [Int.cast_neg,Int.cast_one,neg_one_mul,ofReal_neg] using Winds.basic (-1)
  have hp := norm_pos_iff.mp ((norm_nonneg _).trans_lt lt)
  apply (h.mul_const hp).perturb M.loop_continuous M.loop_periodic
  intro t
  rw [harmonics,add_sub_cancel_right,norm_mul,norm_mul,
    norm_exp_ofReal_mul_I,norm_exp_ofReal_mul_I,mul_one,mul_one]
  exact lt

end Mat
end SingleWave

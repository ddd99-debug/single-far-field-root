import SFF.Radii
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.LinearCombination

/-! Spherical modes of orders 0 and 3. The formulas for j and y here are
    elementary functions, including their denominators. -/
noncomputable section
open Real
namespace SingleWave.Seed

def j₀ (r : ℝ) := sin r / r
def y₀ (r : ℝ) := -cos r / r
def j₃ (r : ℝ) := (A r * sin r + B r * cos r) / r^4
def y₃ (r : ℝ) := (-A r * cos r + B r * sin r) / r^4
def radial (j y : ℝ → ℝ) (r : ℝ) := j r * y a - y r * j a

lemma match₀ : j₀ b = q * j₀ a ∧ y₀ b = q * y₀ a := by
  have ha := a_pos.ne'
  have hb := b_pos.ne'
  have hs : sin b = sin a := sin_add_two_pi a
  have hc : cos b = cos a := cos_add_two_pi a
  unfold j₀ y₀ q
  rw [hs,hc]
  constructor <;> field_simp

lemma match₃ : j₃ b = E * j₃ a ∧ y₃ b = E * y₃ a := by
  have ha := a_pos.ne'
  have hb := b_pos.ne'
  have hp := A_pos.ne'
  have hs : sin b = sin a := sin_add_two_pi a
  have hc : cos b = cos a := cos_add_two_pi a
  have hB : B b = A b * B a / A a := (eq_div_iff hp).mpr cross.symm
  unfold j₃ y₃ E q
  rw [hs,hc,hB]
  constructor <;> field_simp

def RadialIdentity (j y : ℝ → ℝ) :=
  ∀ r : ℝ, 0 < r → ∃ p t : ℝ, HasDerivAt j p r ∧ HasDerivAt y t r ∧
    j r * t - p * y r = (r^2)⁻¹

lemma identity₀ : RadialIdentity j₀ y₀ := by
  intro r hr
  refine ⟨_,_,(Real.hasDerivAt_sin r).div (hasDerivAt_id' r) hr.ne',
    (Real.hasDerivAt_cos r).neg.div (hasDerivAt_id' r) hr.ne', ?_⟩
  unfold j₀ y₀
  dsimp
  field_simp
  linear_combination r * Real.sin_sq_add_cos_sq r

private lemma derivA (r : ℝ) : HasDerivAt A (-12*r) r := by
  have h := (((hasDerivAt_id' r).pow 2).const_mul 6).const_sub 15
  unfold A
  convert! h using 1
  ring

private lemma derivB (r : ℝ) : HasDerivAt B (3*r^2 - 15) r := by
  have h := ((hasDerivAt_id' r).pow 3).sub ((hasDerivAt_id' r).const_mul 15)
  unfold B
  convert! h using 1
  ring

lemma identity₃ : RadialIdentity j₃ y₃ := by
  intro r hr
  have ja := ((derivA r).mul (Real.hasDerivAt_sin r)).add
    ((derivB r).mul (Real.hasDerivAt_cos r))
  have ya := ((derivA r).neg.mul (Real.hasDerivAt_cos r)).add
    ((derivB r).mul (Real.hasDerivAt_sin r))
  have den := (hasDerivAt_id' r).pow 4
  have hn := pow_ne_zero 4 hr.ne'
  refine ⟨_,_,ja.div den hn,ya.div den hn,?_⟩
  unfold j₃ y₃
  dsimp
  field_simp
  unfold A B
  linear_combination r^7 * Real.sin_sq_add_cos_sq r

theorem traces {j y : ℝ → ℝ} {m : ℝ} (h : RadialIdentity j y)
    (e : j b = m * j a ∧ y b = m * y a) (hm : m ≠ 0) :
    radial j y a = 0 ∧ radial j y b = 0 ∧
    HasDerivAt (radial j y) gamma a ∧ HasDerivAt (radial j y) (-(b^2 * m)⁻¹) b := by
  obtain ⟨p,t,hj,hy,w⟩ := h a a_pos
  obtain ⟨p',t',hj',hy',w'⟩ := h b b_pos
  refine ⟨by unfold radial; ring, by unfold radial; rw [e.1,e.2]; ring, ?_, ?_⟩
  · have de : gamma = p*y a - t*j a := by unfold gamma; rw [← w]; ring
    rw [de]
    exact (hj.mul_const _).sub (hy.mul_const _)
  · have de : -(b^2 * m)⁻¹ = p'*y a - t'*j a := by
      rw [e.1,e.2] at w'
      rw [mul_inv,← w']
      field_simp
      ring
    rw [de]
    exact (hj'.mul_const _).sub (hy'.mul_const _)

lemma radial₀ : radial j₀ y₀ a = 0 ∧ radial j₀ y₀ b = 0 ∧
    HasDerivAt (radial j₀ y₀) gamma a ∧ HasDerivAt (radial j₀ y₀) alpha b := by
  have eq : b^2*q = a*b := by
    have h := b_pos.ne'
    unfold q
    field_simp
  have t := traces identity₀ match₀ (ne_of_gt (by linarith [boundsQ.1]))
  rw [eq] at t
  exact t

lemma radial₃ : radial j₃ y₃ a = 0 ∧ radial j₃ y₃ b = 0 ∧
    HasDerivAt (radial j₃ y₃) gamma a ∧ HasDerivAt (radial j₃ y₃) beta b :=
  traces identity₃ match₃ (ne_of_lt (by linarith [boundsE.1]))

end SingleWave.Seed

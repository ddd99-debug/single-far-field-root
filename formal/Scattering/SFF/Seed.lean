import SFF.Radial
import SFF.Geometry

/-! An explicit auxiliary field with two entire spherical zero surfaces.
    This is the starting field, before the prescribed plane illumination. -/
noncomputable section
open Complex
namespace SingleWave.Seed

def P₃ (μ : ℝ) := (5*μ^3 - 3*μ)/2
def phase (χ : ℝ) : ℂ := Complex.exp (I * χ)
def ζ (u : ℝ) : ℂ := ⟨u, 1/10⟩
def weight (u μ : ℝ) := ζ u * (P₃ μ : ℂ)
def H (j y : ℝ → ℝ) (r : ℝ) := (j r : ℂ) + I * y r

def total (u χ μ r : ℝ) : ℂ :=
  phase χ * (↑(radial j₀ y₀ r) + weight u μ * ↑(radial j₃ y₃ r))

def regular (u χ μ r : ℝ) : ℂ :=
  phase χ * (-I * H j₀ y₀ a * j₀ r - I * weight u μ * H j₃ y₃ a * j₃ r)

def scattered (u χ μ r : ℝ) : ℂ :=
  phase χ * (I * j₀ a * H j₀ y₀ r + I * weight u μ * j₃ a * H j₃ y₃ r)

theorem split (u χ μ r : ℝ) : total u χ μ r = regular u χ μ r + scattered u χ μ r := by
  unfold total regular scattered H radial
  push_cast
  linear_combination (phase χ * ((j₀ r:ℂ) * y₀ a - j₀ a * (y₀ r:ℂ) +
    weight u μ * ((j₃ r:ℂ) * y₃ a - j₃ a * (y₃ r:ℂ)))) * Complex.I_sq

theorem two_zeros (u χ μ : ℝ) : total u χ μ a = 0 ∧ total u χ μ b = 0 := by
  simp [total, radial₀.1,radial₀.2.1,radial₃.1,radial₃.2.1]

theorem sphere_zeros (u χ : ℝ) (d : Direction) (x : Space) (hx : ‖x‖ = a ∨ ‖x‖ = b) :
    total u χ (inner ℝ d.val x / ‖x‖) ‖x‖ = 0 := by
  rcases hx with hx | hx <;> rw [hx]
  · exact (two_zeros _ _ _).1
  · exact (two_zeros _ _ _).2

theorem scattered_ne (u χ : ℝ) : scattered u χ 0 a ≠ 0 := by
  have hj : 0 < j₀ a := div_pos (Real.sin_pos_of_pos_of_lt_pi a_pos
    (by linarith [boundsA.2, Real.pi_gt_d2])) a_pos
  have hn : H j₀ y₀ a ≠ 0 := fun he => by
    have h := congrArg Complex.re he
    simp [H] at h
    exact hj.ne' h
  simpa [scattered, weight, P₃, phase] using (mul_ne_zero (Complex.exp_ne_zero (I * χ))
    (mul_ne_zero (mul_ne_zero Complex.I_ne_zero (Complex.ofReal_ne_zero.mpr hj.ne')) hn))

def normal (u χ μ x y : ℝ) : ℂ := phase χ * (↑x + weight u μ * ↑y)

lemma normal_ne {x : ℝ} (hx : x ≠ 0) (u χ μ y : ℝ) : normal u χ μ x y ≠ 0 := by
  apply mul_ne_zero (Complex.exp_ne_zero _)
  intro hz
  have him := congrArg Complex.im hz
  have hre := congrArg Complex.re hz
  simp [weight, ζ] at him hre
  have hp : P₃ μ * y = 0 := mul_eq_zero.mpr him
  exact hx (by linear_combination hre - u * hp)

theorem normal_inner (u χ μ : ℝ) :
    HasDerivAt (total u χ μ) (normal u χ μ gamma gamma) a ∧ normal u χ μ gamma gamma ≠ 0 :=
  ⟨(radial₀.2.2.1.ofReal_comp.add
    (radial₃.2.2.1.ofReal_comp.const_mul (weight u μ))).const_mul (phase χ),
    normal_ne (ne_of_lt (by linarith [boundsGamma])) _ _ _ _⟩

theorem normal_outer (u χ μ : ℝ) :
    HasDerivAt (total u χ μ) (normal u χ μ alpha beta) b ∧ normal u χ μ alpha beta ≠ 0 :=
  ⟨(radial₀.2.2.2.ofReal_comp.add
    (radial₃.2.2.2.ofReal_comp.const_mul (weight u μ))).const_mul (phase χ),
    normal_ne (ne_of_lt (by linarith [boundsAlpha.2])) _ _ _ _⟩

end SingleWave.Seed

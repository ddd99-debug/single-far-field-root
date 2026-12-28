import SFF.Seed
import SFF.Resonance

/-! The two regular controls chosen in the manuscript. -/
noncomputable section
open Complex
open scoped ComplexConjugate
namespace SingleWave.Seed

def hankel (n : ℕ) (r : ℝ) := H (sphJ n) (sphY n) r
def ratio (n : ℕ) := hankel n b / hankel n a
def mismatch (n : ℕ) : ℂ := sphJ n b - ratio n * sphJ n a

theorem hankel_ne (n : ℕ) {r : ℝ} (hr : 0 < r) : hankel n r ≠ 0 := by
  intro h
  have parts := Complex.ext_iff.mp h
  simp [hankel,H,sphJ,sphY,div_eq_zero_iff,hr.ne'] at parts
  have w := wronskian n r
  rw [parts.1,parts.2] at w
  norm_num at w

theorem mismatch_eq (n : ℕ) :
    mismatch n = I * ↑(radial (sphJ n) (sphY n) b) / hankel n a := by
  have hn := hankel_ne n a_pos
  unfold mismatch ratio
  field_simp
  unfold hankel H radial
  push_cast
  ring

theorem mismatch_zero (n : ℕ) : mismatch n = 0 ↔ n = 0 ∨ n = 3 := by
  rw [mismatch_eq]
  simp [div_eq_zero_iff,hankel_ne n a_pos,resonance]

theorem ratio₀ : ratio 0 = ↑q := by
  unfold ratio
  rw [div_eq_iff (hankel_ne _ a_pos)]
  obtain ⟨ja,ya,_,_⟩ := explicit_modes a a_pos
  obtain ⟨jb,yb,_,_⟩ := explicit_modes b b_pos
  unfold hankel H
  rw [ja,ya,jb,yb,match₀.1,match₀.2]
  push_cast
  ring

theorem ratio₃ : ratio 3 = ↑E := by
  unfold ratio
  rw [div_eq_iff (hankel_ne _ a_pos)]
  obtain ⟨_,_,ja,ya⟩ := explicit_modes a a_pos
  obtain ⟨_,_,jb,yb⟩ := explicit_modes b b_pos
  unfold hankel H
  rw [ja,ya,jb,yb,match₃.1,match₃.2]
  push_cast
  ring

theorem row_cancellation : alpha * q = -(b^2)⁻¹ ∧ beta * E = -(b^2)⁻¹ := by
  have ha := a_pos.ne'
  have hb := b_pos.ne'
  have he : E ≠ 0 := ne_of_lt (by linarith [boundsE.1])
  unfold alpha q beta
  constructor <;> field_simp

def controlCoeff (n : ℕ) (u χ : ℝ) : ℂ :=
  (phase χ * gamma * ζ u) / (alpha * (1/10 : ℂ) * mismatch n)

lemma denominators {n : ℕ} (h : n = 1 ∨ n = 2) :
    (alpha : ℂ) * (1/10 : ℂ) * mismatch n ≠ 0 := by
  have ha : alpha ≠ 0 := ne_of_lt (by linarith [boundsAlpha.2])
  have hm : mismatch n ≠ 0 := by rw [Ne, mismatch_zero]; omega
  exact mul_ne_zero (mul_ne_zero (ofReal_ne_zero.mpr ha) (by norm_num)) hm

def Legendre12 (n : ℕ) (μ : ℝ) : ℝ := if n = 1 then μ else (3*μ^2-1)/2

def control (n : ℕ) (u χ μ r : ℝ) : ℂ := controlCoeff n u χ * sphJ n r * Legendre12 n μ

def controlTrace (n : ℕ) (u χ μ : ℝ) : ℂ :=
  (control n u χ μ b - ratio n * control n u χ μ a) / phase χ

theorem control_trace {n : ℕ} (h : n = 1 ∨ n = 2) (u χ μ : ℝ) :
    controlTrace n u χ μ = (gamma:ℂ) * ζ u * Legendre12 n μ / (alpha * (1/10 : ℂ)) := by
  have hp : phase χ ≠ 0 := exp_ne_zero _
  have hd := denominators h
  have hα := left_ne_zero_of_mul hd
  have hm := right_ne_zero_of_mul hd
  have e : controlTrace n u χ μ =
      controlCoeff n u χ * mismatch n * Legendre12 n μ / phase χ := by
    unfold controlTrace control mismatch
    ring
  rw [e,controlCoeff]
  field_simp

def forcing (u μ : ℝ) (z : ℂ) :=
  (conj ((alpha:ℂ) + beta * weight u μ) * z).im / gamma

lemma forcing_identity (u μ p : ℝ) :
    forcing u μ (gamma * ζ u * p / (alpha * (1/10 : ℂ))) = p := by
  have hα : alpha ≠ 0 := ne_of_lt (by linarith [boundsAlpha.2])
  have hγ : gamma ≠ 0 := ne_of_lt (by linarith [boundsGamma])
  have e : (gamma:ℂ) * ζ u * p / (alpha * (1/10 : ℂ)) =
      ((gamma * p * 10 / alpha : ℝ) : ℂ) * ζ u := by
    push_cast
    have hn := ofReal_ne_zero.mpr hα
    field_simp
  rw [e]
  simp [forcing,weight,ζ]
  field_simp
  ring

theorem scalar_forcing {n : ℕ} (h : n = 1 ∨ n = 2) (u χ μ : ℝ) :
    forcing u μ (controlTrace n u χ μ) = Legendre12 n μ := by
  rw [control_trace h, forcing_identity]

end SingleWave.Seed

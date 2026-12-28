import SFF.CoefficientReturn
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

open MeasureTheory Seed

def moment (φ : ℝ → ℂ) (n : ℕ) : ℂ :=
  ((2*(n:ℝ)+1)/2 : ℝ) • ∫ x in Icc (-1:ℝ) 1, φ x * leg n x

/-- The trace φ is the angular function on the imaginary sphere of radius
    4L. This identity must hold for each mode of the actual trace. -/
def ProjectedTrace (L : ℝ) (v : Modes) (φ : ℝ → ℂ) : Prop :=
  ∀ n : ℕ, moment φ n =
    v n * (Complex.I*4)^n * profile n (-((4*L:ℝ):ℂ)^2)

lemma moment_bound {M : ℝ} {φ : ℝ → ℂ} (h : ∀ x ∈ Icc (-1:ℝ) 1, ‖φ x‖ ≤ M) (n : ℕ) :
    ‖moment φ n‖ ≤ (2*n+1:ℝ)*M := by
  have b : ‖∫ x in Icc (-1:ℝ) 1, φ x * leg n x‖ ≤ M*2 := by
    have hh : ∀ x ∈ Icc (-1:ℝ) 1, ‖φ x * leg n x‖ ≤ M := by
      intro x hx
      rw [norm_mul,Complex.norm_real,Real.norm_eq_abs]
      exact (mul_le_of_le_one_right (norm_nonneg _) (leg_bound (abs_le.mpr hx) n)).trans (h x hx)
    have le := norm_setIntegral_le_of_norm_le_const (μ := volume)
      (f := fun x => φ x * leg n x) isCompact_Icc.measure_lt_top hh
    norm_num [Measure.real,Real.volume_Icc] at le
    exact le
  rw [moment,norm_smul,Real.norm_eq_abs,abs_of_nonneg (by positivity)]
  linarith only [mul_le_mul_of_nonneg_left b
    (show 0 ≤ (2*(n:ℝ)+1)/2 by positivity)]

theorem ProjectedTrace.decay {M L : ℝ} {φ : ℝ → ℂ} {v : Modes}
    (p : ProjectedTrace L v φ) (h : ∀ x ∈ Icc (-1:ℝ) 1, ‖φ x‖ ≤ M) :
    Envelope M v := by
  intro i
  obtain ⟨b,hb,e⟩ := imaginary i (4*L)
  have le := moment_bound h i
  rw [p i,e,norm_mul,norm_mul,norm_pow,norm_mul,Complex.norm_I,one_mul,
    Complex.norm_real,Real.norm_eq_abs,abs_of_pos (by linarith : 0 < b)] at le
  norm_num at le
  exact (le_mul_of_one_le_right (by positivity) hb).trans le

/-- Uniform angular information gives a quantitative estimate on every
    mode, on the whole 2L ball, and on every projected tail. -/
theorem trace_estimates {M L : ℝ} {φ : ℝ → ℂ} {v : Modes}
    (p : ProjectedTrace L v φ) (h : ∀ x ∈ Icc (-1:ℝ) 1, ‖φ x‖ ≤ M) :
    ‖v‖ ≤ 6*M ∧ Wide (6*M) v ∧
      ∀ n, ‖v-cut n v‖ ≤ (1/2:ℝ)^(n+1)*(6*M) :=
  ⟨(p.decay h).small,(p.decay h).wide,exact_tail (p.decay h).wide⟩

end SingleWave

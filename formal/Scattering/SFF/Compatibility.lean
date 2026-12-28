import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.LinearCombination

/-! A real 2×2 compatibility matrix acts on the phase circle. -/
noncomputable section
open Set Real
namespace SingleWave

structure Mat where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ

def Mat.det (M : Mat) := M.a*M.d - M.b*M.c

def Mat.loop (M : Mat) (t : ℝ) : ℂ :=
  ⟨M.a*cos t + M.b*sin t, M.c*cos t + M.d*sin t⟩

theorem Mat.zero_iff (M : Mat) : (∃ χ, M.loop χ = 0) ↔ M.det = 0 := by
  constructor
  · rintro ⟨χ,h⟩
    have h₁ : M.a*cos χ + M.b*sin χ = 0 := congrArg Complex.re h
    have h₂ : M.c*cos χ + M.d*sin χ = 0 := congrArg Complex.im h
    unfold det
    linear_combination (M.d*cos χ - M.c*sin χ) * h₁ +
      (M.a*sin χ - M.b*cos χ) * h₂ - (M.a*M.d - M.b*M.c) * sin_sq_add_cos_sq χ
  · intro h
    unfold det at h
    have phase : ∀ z : ℂ, z ≠ 0 → M.a*z.re + M.b*z.im = 0 →
        M.c*z.re + M.d*z.im = 0 → ∃ χ, M.loop χ = 0 := by
      intro z hn ex ey
      refine ⟨z.arg, Complex.ext ?_ ?_⟩
      · change M.a * cos z.arg + M.b * sin z.arg = 0
        rw [Complex.cos_arg hn, Complex.sin_arg, ← mul_div_assoc, ← mul_div_assoc,
          ← add_div, ex, zero_div]
      · change M.c * cos z.arg + M.d * sin z.arg = 0
        rw [Complex.cos_arg hn, Complex.sin_arg, ← mul_div_assoc, ← mul_div_assoc,
          ← add_div, ey, zero_div]
    by_cases ha : (⟨-M.b, M.a⟩ : ℂ) = 0
    · have az : M.a = 0 := congrArg Complex.im ha
      have bz : M.b = 0 := neg_eq_zero.mp (congrArg Complex.re ha)
      by_cases hc : (⟨-M.d, M.c⟩ : ℂ) = 0
      · have cz : M.c = 0 := congrArg Complex.im hc
        exact ⟨0, by apply Complex.ext <;> simp [loop,az,cz]⟩
      · apply phase _ hc <;> simp [az,bz]
        ring
    · apply phase _ ha
      · dsimp; ring
      · dsimp; linear_combination h

lemma Mat.nonvanishing {M : Mat} (h : M.det ≠ 0) (χ : ℝ) : M.loop χ ≠ 0 :=
  fun hz => h (M.zero_iff.mp ⟨χ,hz⟩)

abbrev parameter := Icc (2/25:ℝ) (9/100)

theorem compatible {C : ℝ → Mat} (hc : ContinuousOn (fun u => (C u).det) parameter)
    (hl : 0 < (C (2/25)).det) (hr : (C (9/100)).det < 0) :
    ∃ u ∈ Ioo (2/25:ℝ) (9/100), ∃ χ, (C u).loop χ = 0 := by
  obtain ⟨u,hu,h⟩ := intermediate_value_Icc' (by norm_num : (2/25:ℝ) ≤ 9/100)
    hc (show (0:ℝ) ∈ Icc _ _ from ⟨hr.le,hl.le⟩)
  change (C u).det = 0 at h
  refine ⟨u,⟨hu.1.lt_of_ne ?_,hu.2.lt_of_ne ?_⟩,(C u).zero_iff.mpr h⟩
  · intro he; rw [← he] at h; exact hl.ne' h
  · intro he; rw [he] at h; exact hr.ne h

/-- Straighten the second column continuously to the positive or negative
    quarter-turn of the first. The determinant stays nonzero along the path. -/
def Mat.shear (M : Mat) (σ t : ℝ) : Mat :=
  ⟨M.a,(1-t)*M.b-t*σ*M.c, M.c,(1-t)*M.d+t*σ*M.a⟩

theorem Mat.shear_regular {M : Mat} {σ : ℝ} (h : 0 < σ * M.det)
    {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) (χ : ℝ) : (M.shear σ t).loop χ ≠ 0 := by
  have hσ : σ ≠ 0 := left_ne_zero_of_mul h.ne'
  have nz : 0 < M.a^2 + M.c^2 := by
    by_contra! hn
    have ha : M.a = 0 := by nlinarith [sq_nonneg M.c]
    have hc : M.c = 0 := by nlinarith [sq_nonneg M.a]
    simp [det,ha,hc] at h
  have hd : σ * (M.shear σ t).det =
      (1-t)*(σ*M.det) + t*σ^2*(M.a^2+M.c^2) := by unfold shear det; dsimp; ring
  apply Mat.nonvanishing
  apply right_ne_zero_of_mul (a := σ)
  rw [hd]
  apply ne_of_gt
  rcases ht.1.eq_or_lt with rfl | ht'
  · simpa using h
  · exact add_pos_of_nonneg_of_pos
      (mul_nonneg (sub_nonneg.mpr ht.2) h.le) (mul_pos (mul_pos ht' (sq_pos_of_ne_zero hσ)) nz)

end SingleWave

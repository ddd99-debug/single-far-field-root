import SFF.Orders
import Mathlib.Tactic.IntervalCases

/-! Exact low-order tests. No input intervals from CERT.json occur here. -/
noncomputable section
open Real Set
namespace SingleWave.Seed

def P : ℕ → ℝ → ℝ
  | 0, _ => 1
  | 1, _ => 1
  | 2, r => 3 - r^2
  | 3, r => A r
  | 4, r => 105 + r^2*(r^2-45)
  | 5, r => 945 + r^2*(15*r^2-420)
  | 6, r => 10395 + r^2*((210-r^2)*r^2 - 4725)
  | _, _ => 0

def Q : ℕ → ℝ → ℝ
  | 0, _ => 0
  | 1, r => -r
  | 2, r => -3*r
  | 3, r => B r
  | 4, r => r * (-105 + 10*r^2)
  | 5, r => r * (-945 + (105-r^2)*r^2)
  | 6, r => r * (-10395 + 21*(60-r^2)*r^2)
  | _, _ => 0

set_option maxHeartbeats 1600000 in
lemma poly_modes (x y r : ℝ) (hr : 0 < r) {n : ℕ} (hn : n ≤ 6) :
    r^n * F x y n r = P n r * (x * sin r - y * cos r) + Q n r * (x * cos r + y * sin r) := by
  interval_cases n <;> norm_num [F,P,Q,A,B] <;> field_simp <;> ring

lemma low_test {n : ℕ} (hn : n ≤ 6) :
    test n = 0 ↔ P n b * Q n a - Q n b * P n a = 0 := by
  have eq : b^n * a^n * test n = P n b * Q n a - Q n b * P n a := by
    calc
      _ = (b^n * J n b) * (a^n * Y n a) - (b^n * Y n b) * (a^n * J n a) := by unfold test; ring
      _ = _ := by
        unfold J Y
        rw [poly_modes _ _ _ b_pos hn,poly_modes _ _ _ a_pos hn,
          poly_modes _ _ _ b_pos hn,poly_modes _ _ _ a_pos hn]
        rw [show sin b = sin a from sin_add_two_pi a, show cos b = cos a from cos_add_two_pi a]
        linear_combination (P n b * Q n a - Q n b * P n a) * Real.sin_sq_add_cos_sq a
  rw [← eq,mul_eq_zero]
  exact (or_iff_right (mul_ne_zero (pow_ne_zero _ b_pos.ne') (pow_ne_zero _ a_pos.ne'))).symm

lemma inner_sign (n : ℕ) (h₁ : 4 ≤ n) (h₂ : n ≤ 6) :
    0 < P n a ∧ Q n a < 0 := by
  have l : 0 ≤ a^2 := sq_nonneg _
  have u : a^2 < 1 := by nlinarith [a_pos,boundsA.2]
  have w : (a^2)^2 ≤ 1 := by nlinarith
  have t : (a^2)^3 ≤ 1 := by nlinarith [mul_le_mul_of_nonneg_right w l]
  interval_cases n <;> rw [P,Q] <;> constructor
  all_goals first | apply mul_neg_of_pos_of_neg a_pos | skip
  all_goals linarith [sq_nonneg (a^2),pow_nonneg l 3]

lemma outer_sign (n : ℕ) (h₁ : 4 ≤ n) (h₂ : n ≤ 6) :
    0 < P n b ∧ 0 < Q n b := by
  have l : 48 < b^2 := by nlinarith [boundsB.1]
  have u : b^2 < 49 := by nlinarith [boundsB.2,b_pos]
  have t : 4725 < (210-b^2)*b^2 := by
    nlinarith [mul_pos (by linarith : 0 < 210-b^2) (by linarith : 0 < b^2 - 48)]
  have y : 0 < (b^2-45) := by linarith
  have y' : 0 < (15*b^2-420) := by linarith
  have y'' := sub_pos.mpr t
  have bb := b_pos
  have w := mul_pos (by linarith : 0 < 49-b^2) (by linarith : 0 < b^2-11)
  have v := mul_pos (by linarith : 0 < 105-b^2) (by linarith : 0 < b^2-48)
  interval_cases n <;> rw [P,Q] <;> constructor
  all_goals first | positivity | apply mul_pos bb
  all_goals nlinarith

theorem orders (n : ℕ) : test n = 0 ↔ n = 0 ∨ n = 3 := by
  by_cases h : n ≤ 6
  · rw [low_test h]
    by_cases g : 4 ≤ n
    · obtain ⟨p,q⟩ := inner_sign n g h
      obtain ⟨s,t⟩ := outer_sign n g h
      have hn := sub_neg.mpr ((mul_neg_of_pos_of_neg s q).trans (mul_pos t p))
      exact iff_of_false hn.ne (by omega)
    have h' : n ≤ 3 := by omega
    interval_cases n
    · norm_num [P,Q]
    · norm_num [P,Q]; linarith [ordered]
    · have ne := mul_pos (sub_pos.mpr ordered) (show 0 < 3+a*b from by
        have aa := a_pos
        have bb := b_pos
        positivity)
      norm_num [P,Q]
      linarith
    · simp [P,Q,cross]
  · exact iff_of_false (high_nonresonance (by omega)) (by omega)

def sphJ (n : ℕ) (r : ℝ) := J n r / r
def sphY (n : ℕ) (r : ℝ) := Y n r / r

theorem resonance (n : ℕ) :
    radial (sphJ n) (sphY n) b = 0 ↔ n = 0 ∨ n = 3 := by
  have eq : radial (sphJ n) (sphY n) b = test n / (b*a) := by
    unfold radial sphJ sphY test
    rw [div_mul_div_comm,div_mul_div_comm,sub_div]
  rw [eq,div_eq_zero_iff]
  exact (or_iff_left (mul_ne_zero b_pos.ne' a_pos.ne')).trans (orders n)

lemma explicit_modes (r : ℝ) (hr : 0 < r) :
    sphJ 0 r = j₀ r ∧ sphY 0 r = y₀ r ∧ sphJ 3 r = j₃ r ∧ sphY 3 r = y₃ r := by
  have j := poly_modes 1 0 r hr (n := 3) (by decide)
  have y := poly_modes 0 1 r hr (n := 3) (by decide)
  simp [P,Q] at j y
  refine ⟨by simp [sphJ,J,F,j₀],by simp [sphY,Y,F,y₀],?_,?_⟩
  · unfold sphJ J j₃
    field_simp
    linear_combination j
  · unfold sphY Y y₃
    field_simp
    linear_combination y

end SingleWave.Seed

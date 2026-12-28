import SFF.RegularJ
noncomputable section
open Set Filter Topology Real
namespace SingleWave
namespace Seed

def energy (x p q : ℝ) := (p-x*q)^2 + (1-x^2)*q^2

lemma energy_swap (x p q : ℝ) : energy x p q = energy x q p := by unfold energy;ring

lemma leg_energy (x : ℝ) (n : ℕ) : energy x (leg n x) (leg (n+1) x) ≤ 1-x^2 := by
  induction n with
  | zero =>
    simp only [energy,leg]
    exact le_of_eq (by ring)
  | succ n ih =>
    have e : leg (n+2) x - x * leg (n+1) x =
        -(((n:ℝ)+1)/(n+2)) * (leg n x - x*leg (n+1) x) := by
      rw [leg]
      field_simp
      ring
    have b : (((n:ℝ)+1)/(n+2))^2 ≤ 1 := by
      have h : ((n:ℝ)+1)/(n+2) ≤ 1 := (div_le_one (by positivity)).mpr (by linarith)
      exact pow_le_one₀ (by positivity) h
    rw [energy_swap]
    apply le_trans _ ih
    unfold energy
    rw [e,mul_pow,neg_sq]
    exact add_le_add_left (mul_le_of_le_one_left (sq_nonneg _) b) _

lemma leg_bound {x : ℝ} (hx : |x| ≤ 1) (n : ℕ) : |leg n x| ≤ 1 := by
  have neg (m) : leg m (-1) = (-1:ℝ)^m := by
    induction m using Nat.twoStepInduction with
    | zero => simp [leg]
    | one => simp [leg]
    | more m i j =>
      rw [leg,i,j,pow_succ,pow_succ,pow_succ]
      field_simp
      ring
  rcases abs_le.mp hx with ⟨a,b⟩
  rcases a.eq_or_lt with e|a
  · rw [←e,neg,abs_pow];simp
  rcases b.eq_or_lt with e|b
  · rw [e,leg_one];simp
  have h : 0 < 1-x^2 := by nlinarith
  have e := leg_energy x n
  rw [energy_swap,energy] at e
  have h' := le_trans (le_add_of_nonneg_left (sq_nonneg _)) e
  have sq : leg n x ^ 2 ≤ 1 := le_of_mul_le_mul_left (by simpa using h') h
  exact abs_le.mpr ⟨by nlinarith,by nlinarith⟩

lemma radial_bound (n : ℕ) {r : ℝ} (h : 0 < r) :
    |oddFactor n * sphJ n r| ≤ r^n := by
  rw [abs_mul,abs_of_pos (oddFactor_pos n),sphJ,abs_div,abs_of_pos h,
    ←mul_div_assoc,div_le_iff₀ h,←pow_succ,mul_comm]
  exact (le_div_iff₀ (oddFactor_pos n)).mp (regular_J_bound n r h)

end Seed
open Seed

/-- Uniform for every real point of the whole closed ball, including the origin. -/
theorem basis_bound (l : ℕ) (x : Space) : |basis l x| ≤ ‖x‖^l := by
  by_cases h : x = 0
  · subst x
    cases l <;> simp [basis]
  have hx := norm_pos_iff.mpr h
  have dir : |inner ℝ axis.val x / ‖x‖| ≤ 1 := by
    rw [abs_div,abs_of_pos hx,div_le_one hx]
    simpa [axis.property] using abs_real_inner_le_norm axis.val x
  rw [basis,if_neg h,abs_mul]
  exact (mul_le_of_le_one_right (abs_nonneg _) (leg_bound dir l)).trans (radial_bound l hx)

end SingleWave

import SFF.Matrix
import SFF.TailStep
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

lemma band_row (v : Seq) (n : ℕ) : M v (n+3) =
    up3 n * v n + up1 (n+2:ℕ) * v (n+2) +
    dn1 (n+4:ℕ) * v (n+4) + dn3 (n+6:ℕ) * v (n+6) := by
  simp only [M,if_pos (show 3 ≤ n+3 by omega),if_pos (show 1 ≤ n+3 by omega)]
  rfl

lemma alternate (n k : ℕ) : M (delta n) (n+2*k) = 0 := by
  unfold M delta
  split_ifs <;> first | omega | ring

lemma diag_formula (u : ℝ) (n : ℕ) :
    wallRow u (delta n) (n+3) = up3 n * (
      beta * (-(1/10)*(ratio n).re + u*(ratio n).im) +
      alpha * (1/10*(ratio (n+3)).re + u*(ratio (n+3)).im)) := by
  have z (k) := alternate n k
  have z₀ : M (delta n) n = 0 := by simpa using z 0
  have z₂ : M (delta n) (n+2) = 0 := z 1
  have z₄ : M (delta n) (n+4) = 0 := z 2
  have z₆ : M (delta n) (n+6) = 0 := z 3
  have a : M (delta n) (n+3) = up3 n := by simp [band_row,delta]
  have b : M (Er (delta n)) (n+3) = up3 n * (ratio n).re := by
    simp [band_row,Er,delta]
  have c : M (Ei (delta n)) (n+3) = up3 n * (ratio n).im := by
    simp [band_row,Ei,delta]
  have d : M (Ei (M (delta n))) (n+3) = 0 := by
    rw [band_row]
    simp only [Ei,z₀,z₂,z₄,z₆,mul_zero,add_zero]
  rw [wallRow,b,c,d]
  simp [Er,Ei,a,delta]
  ring

lemma phase_perturb {n : ℕ} (hn : 32 ≤ n) {u : ℝ} (hu : |u| ≤ 1/10) :
    |u*(ratio n).im| ≤ (1/10^20)*(ratio n).re := by
  rw [abs_mul]
  apply le_trans (mul_le_mul hu (compare_real hn).2.2 (abs_nonneg _) (by norm_num))
  exact le_of_eq (by ring)

theorem diag_beta {u : ℝ} (hu : |u| ≤ 1/10) {n : ℕ} (hn : 32 ≤ n) :
    divisor u n ≤ -(0.03124)*(beta*(ratio n).re) := by
  rw [divisor,if_neg hn.not_gt,diag_formula]
  have p := positive_real hn
  have hx := phase_perturb hn hu
  have t : -(1/10)*(ratio n).re + u*(ratio n).im ≤ -0.09999*(ratio n).re :=
    by linarith [(abs_le.mp hx).2]
  have k : 32 ≤ n+3 := by omega
  have s : 0 ≤ 1/10*(ratio (n+3)).re + u*(ratio (n+3)).im :=
    by linarith [(abs_le.mp (phase_perturb k hu)).1,positive_real k]
  have h₁ := mul_nonpos_of_nonpos_of_nonneg (show alpha ≤ 0 by
    linarith [boundsAlpha.2]) s
  have w := mul_le_mul_of_nonneg_left t (show 0 ≤ beta by linarith [boundsBeta.1])
  have e := lower_lead n
  have m := mul_le_mul_of_nonneg_left (add_le_add w h₁) (show 0 ≤ up3 n by linarith)
  have bp : 0 < beta := by linarith [boundsBeta.1]
  have z := mul_le_mul_of_nonneg_right e (mul_pos bp p).le
  linarith only [m,z,mul_pos bp p]

theorem diag_upper {u : ℝ} (hu : |u| ≤ 1/10) {n : ℕ} (hn : 32 ≤ n) :
    divisor u n ≤ -(0.2499)*(ratio n).re := by
  linarith [diag_beta hu hn,mul_lt_mul_of_pos_right boundsBeta.1 (positive_real hn),positive_real hn]

theorem tail_denominator {u : ℝ} (hu : |u| ≤ 1/10) {n : ℕ} (hn : 32 ≤ n) :
    divisor u n ≠ 0 ∧ 0.049*q^(n+1) < |divisor u n| := by
  have pos := positive_real hn
  have e := diag_upper hu hn
  have d : divisor u n < 0 := by linarith
  refine ⟨d.ne,?_⟩
  rw [abs_of_neg d]
  linarith [(transfer_size hn).1]

end SingleWave.Seed

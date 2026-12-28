import SFF.Diagonal
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

lemma factors (n : ℕ) :
    |up3 n| ≤ 1 ∧ |up1 n| ≤ 1 ∧ |dn1 n| ≤ 1 ∧ |dn3 n| ≤ 1 := by
  obtain ⟨p,t,r,s⟩ := column_nonnegative n
  have e := column_sum n
  rw [abs_of_nonneg p,abs_of_nonneg t,abs_of_nonneg r,abs_of_nonneg s]
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

lemma four (x y z w : ℝ) : |x+y+z+w| ≤ |x|+|y|+|z|+|w| := by
  apply (abs_add_le ..).trans
  apply add_le_add_left
  apply (abs_add_le ..).trans
  exact add_le_add_left (abs_add_le ..) _

lemma M_bound (v : Seq) (n : ℕ) :
    |M v (n+3)| ≤ |v n| + |v (n+2)| + |v (n+4)| + |v (n+6)| := by
  rw [band_row]
  apply (four ..).trans
  simp only [abs_mul]
  exact add_le_add (add_le_add (add_le_add
      (mul_le_of_le_one_left (abs_nonneg _) (factors n).1)
      (mul_le_of_le_one_left (abs_nonneg _) (factors (n+2)).2.1))
      (mul_le_of_le_one_left (abs_nonneg _) (factors (n+4)).2.2.1))
      (mul_le_of_le_one_left (abs_nonneg _) (factors (n+6)).2.2.2)

variable {v : Seq} {m : ℝ} {n : ℕ}

lemma m_bound (h : ∀ i, |v i| ≤ m) (i : ℕ) (hi : 3 ≤ i) : |M v i| ≤ 4*m := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hi
  rw [Nat.add_comm]
  linarith only [M_bound v j,h j,h (j+2),h (j+4),h (j+6)]

lemma er_band (hn : 32 ≤ n) (h : ∀ i, |v i| ≤ m) (hz : v n = 0) :
    |M (Er v) (n+3)| ≤ 0.012 * ((ratio n).re*m) := by
  have hp := positive_real hn
  have hm := (abs_nonneg _).trans (h 0)
  have j (k : ℕ) : |Er v (n+k)| ≤ 0.105^k * (ratio n).re*m := by
    rw [Er,abs_mul,abs_of_pos (positive_real (show 32 ≤ n+k by omega))]
    exact mul_le_mul (re_upper hn k) (h _) (abs_nonneg _) (by positivity)
  have e : |Er v n| = 0 := by simp [Er,hz]
  linarith only [M_bound (Er v) n,j 2,j 4,j 6,e,mul_nonneg hp.le hm]

def ι : ℝ := 1/10^18

lemma small_im (hn : 32 ≤ n) (i) (hi : n ≤ i) : |(ratio i).im| ≤ ι * (ratio n).re := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hi
  have le := (re_upper hn k).trans (mul_le_of_le_one_left
    (positive_real hn).le (pow_le_one₀ (by norm_num) (by norm_num)))
  have p := positive_real hn
  have b := (compare_real (show 32 ≤ n+k by omega)).2.2
  unfold ι
  linarith

lemma ei_band (hn : 32 ≤ n) (h : ∀ i, n ≤ i → |v i| ≤ m) :
    |M (Ei v) (n+3)| ≤ 4*ι * ((ratio n).re*m) := by
  have j (k : ℕ) : |Ei v (n+k)| ≤ ι * (ratio n).re*m := by
    rw [Ei,abs_mul]
    exact mul_le_mul (small_im hn _ (by omega)) (h _ (by omega)) (abs_nonneg _)
      (mul_nonneg (by unfold ι;positivity) (positive_real hn).le)
  have h₀ := j 0
  rw [add_zero] at h₀
  linarith only [M_bound (Ei v) n,h₀,j 2,j 4,j 6]

lemma two_bands (hn : 32 ≤ n) (h : ∀ i, |v i| ≤ m) :
    |M (Ei (M v)) (n+3)| ≤ 16*ι*((ratio n).re*m) := by
  have p := ei_band (n := n) (v := M v) (m := 4*m) hn
    (fun i hi => m_bound h i (by omega))
  linarith

end SingleWave.Seed

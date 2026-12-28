import SFF.Verified
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

lemma df_ge_one (n : ℕ) : 1 ≤ df n := by
  induction n with
  | zero => simp [df]
  | succ n h =>
    rw [df]
    exact one_le_mul_of_one_le_of_one_le (by linarith) h

lemma err_bound (n : ℕ) : err n ≤ 28*wt 70 n := by
  have b : (7:ℝ)^(2*n+1) ≤ 7*70^n := by
    rw [pow_succ,pow_mul,mul_comm _ (7:ℝ)]
    gcongr;norm_num
  have c := df_pos n
  have d := df_pos (n+1)
  unfold wt err
  field_simp
  linarith [mul_le_mul_of_nonneg_left (df_ge_one (n+1)) (show (0:ℝ) ≤ 70^n by positivity)]

theorem Region.fast_ratio {x : ℝ} (h : Region x) {n : ℕ} (hn : 32 ≤ n) :
    |smallRatio x n| ≤ 28*wt 70 n := by
  have xp := h.pos
  have dp := df_pos n
  have d := df_pos (n+1)
  rw [smallRatio,abs_div,abs_of_pos (h.irregular_pos hn)]
  apply le_trans _ (err_bound n)
  apply le_trans _ (show (7^n/df (n+1)) / ((1/2)*df n / x^(n+1)) ≤ err n from ?_)
  · rw [div_le_div_iff₀ (h.irregular_pos hn) (by positivity)]
    exact mul_le_mul (j_large h n) (h.irregular_bounds hn).1 (by positivity) (by positivity)
  · rw [div_div_eq_mul_div]
    unfold err
    field_simp
    have b : (7:ℝ)^n*x^(n+1) ≤ 7^(2*n+1) := by
      apply le_trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ xp.le h.small (n+1))
        (show (0:ℝ) ≤ 7^n by positivity))
      rw [←pow_add,show n+(n+1)=2*n+1 by omega]
    nlinarith [show 0 < (7:ℝ)^(2*n+1) by positivity]

theorem imag_fast {n : ℕ} (hn : 35 ≤ n) (i : ℕ) (hi : n ≤ i) :
    |(ratio i).im| ≤ 100*wt 70 n*(ratio n).re := by
  have ht : 32 ≤ i := by omega
  have h : 32 ≤ n := by omega
  have le : (ratio i).re ≤ (ratio n).re := by
    obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hi
    exact (re_upper h k).trans (mul_le_of_le_one_left (positive_real h).le
      (pow_le_one₀ (by norm_num) (by norm_num)))
  have wp := wt_pos (by norm_num : (0:ℝ)<70) n
  have p : principal i ≤ 1.1*(ratio n).re := by linarith [(compare_real ht).1,positive_real h]
  have w := wt_decrease (r := 70) (by norm_num) (n := n)
    (by linarith [show 35 ≤ (n:ℝ) by exact_mod_cast hn]) i hi
  have t : |angleError (smallRatio a i) (smallRatio b i)| ≤ 56*wt 70 n := by
    rw [angleError,abs_div]
    apply (div_le_self (abs_nonneg _) (le_trans (by nlinarith : (1:ℝ) ≤ 1+smallRatio a i ^ 2)
      (le_abs_self _))).trans
    linarith only [w,abs_sub (smallRatio b i) (smallRatio a i),
      inner_region.fast_ratio ht,outer_region.fast_ratio ht]
  rw [(transfer_eq ht).2,abs_mul,abs_of_pos (principal_pos ht)]
  apply (mul_le_mul p t (abs_nonneg _) (by have := positive_real h;positivity)).trans
  linarith only [mul_pos wp (positive_real h)]
end SingleWave.Seed

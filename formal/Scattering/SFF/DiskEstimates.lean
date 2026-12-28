import SFF.DiskSeries
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Disk

lemma psi_term (n m : ℕ) : |psi m + psi (n+m)| ≤ 3*↑(n !)*(2:ℝ)^m := by
  have u : (n:ℝ) ≤ ↑(n !) := by exact_mod_cast Nat.self_le_factorial n
  have v : (1:ℝ) ≤ ↑(n !) := by exact_mod_cast Nat.factorial_pos n
  have t : (m:ℝ)+1 ≤ 2^m := by exact_mod_cast Nat.lt_two_pow_self
  apply (abs_add_le ..).trans
  apply (add_le_add (psi_bound _) (psi_bound _)).trans
  push_cast
  nlinarith only [t,u,v,mul_nonneg (sub_nonneg.mpr v) (Nat.cast_nonneg (α := ℝ) m),
    mul_le_mul_of_nonneg_left t (show (0:ℝ) ≤ ↑(n !) by positivity)]

lemma log_bound (n m : ℕ) : ‖logarithmic n m‖ ≤ 3*(2*x^2)^m := by
  rw [logarithmic,norm_mul]
  apply le_trans (mul_le_mul (psi_term n m) (term_bound n m) (norm_nonneg _)
    (by positivity))
  rw [mul_pow]
  field_simp
  exact le_of_eq (by ring)

lemma log_major (n : ℕ) : Summable (logarithmic n) ∧ |∑' m, logarithmic n m| ≤ 6 := by
  have p := (hasSum_geometric_of_lt_one (by positivity : (0:ℝ) ≤ 2*x^2)
    (by norm_num [x])).mul_left 3
  have a := p.summable.of_norm_bounded (log_bound n)
  have v := (norm_tsum_le_tsum_norm a.norm).trans
    (a.norm.tsum_le_tsum (log_bound n) p.summable)
  rw [p.tsum_eq] at v
  exact ⟨a,v.trans (by norm_num [x])⟩

lemma J_bound (n : ℕ) : 0 ≤ J n ∧ |J n| ≤ 2*x^n := by
  have a := (regular_major n).2
  have p := pow_pos pos n
  rw [J,abs_mul,abs_of_pos p,mul_comm 2]
  exact ⟨mul_nonneg p.le (le_trans (by positivity) a.2),
    mul_le_mul_of_nonneg_left a.1 p.le⟩

lemma principal_min {n : ℕ} (p : 0 < n) : 1 ≤ principal n := by
  unfold principal
  apply le_trans _ (Finset.single_le_sum (f := fun m =>
    (↑((n-m-1)!) : ℝ) / ↑(m !) * (x^2)^m) (fun _ _ => by positivity)
    (Finset.mem_range.mpr p))
  simp only [Nat.sub_zero,Nat.factorial_zero,Nat.cast_one,div_one,pow_zero,mul_one]
  exact_mod_cast Nat.factorial_pos (n-1)

lemma Y_lower {n : ℕ} (p : 0 < n) : 1/(8*x^n) ≤ |Y n| := by
  have hx := pow_pos pos n
  have hi : x^n ≤ x := pow_le_of_le_one pos.le (by norm_num [x]) p.ne'
  have hu : x^n ≤ 1/1024 := hi
  have ln := mul_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonneg_of_nonpos (by norm_num : (0:ℝ) ≤ 2)
      (log_nonpos pos.le (by norm_num [x]))) (J_bound n).1
  have a := mul_le_mul_of_nonneg_left (abs_le.mp (log_major n).2).1 hx.le
  apply le_trans _ (neg_le_abs _)
  rw [Y,←neg_div,div_le_div_iff₀ (by positivity) pi_pos]
  have e : (-principal n / x^n) * x^n = -principal n := div_mul_cancel₀ _ hx.ne'
  nlinarith only [e,principal_min p,pi_lt_four,mul_nonpos_of_nonpos_of_nonneg ln hx.le,
    mul_le_mul_of_nonneg_right a hx.le,
    mul_self_le_mul_self hx.le hu]

lemma log_small : |log x| ≤ 10 := by
  have z : x = ((2:ℝ)^10)⁻¹ := by norm_num [x]
  rw [z,log_inv,abs_neg,log_pow,abs_of_nonneg
    (by exact mul_nonneg (by positivity) (log_nonneg (by norm_num)))]
  norm_num
  linarith [log_le_sub_one_of_pos (by norm_num : (0:ℝ)<2)]

lemma Y_zero : |Y 0| ≤ 46 := by
  have i : principal 0 = 0 := by simp [principal]
  rw [Y,i,neg_zero,zero_div,zero_add,pow_zero,one_mul,abs_div,abs_of_pos pi_pos,
    div_le_iff₀ pi_pos]
  apply (abs_sub ..).trans
  rw [abs_mul,abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 2)]
  have q := (J_bound 0).2
  rw [pow_zero,mul_one] at q
  have m := mul_le_mul (mul_le_mul_of_nonneg_left log_small
    (by norm_num : (0:ℝ) ≤ 2)) q (abs_nonneg _) (by norm_num)
  linarith [(log_major 0).2,pi_gt_three]

end SingleWave.Disk

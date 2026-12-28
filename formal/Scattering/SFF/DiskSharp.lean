import SFF.DiskCoefficient
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Disk

lemma sharp_J (n : ℕ) : x^n/(2*↑(n !)) ≤ J n ∧ J n ≤ 2*x^n / ↑(n !) := by
  have p := pow_pos pos n
  have e := (hasSum_geometric_of_lt_one (sq_nonneg x)
    (by norm_num [x] : x^2 < 1)).div_const (↑(n !):ℝ)
  have s := (regular_major n).1
  have b := s.norm.tsum_le_tsum (term_bound n) e.summable
  rw [e.tsum_eq] at b
  constructor
  · exact le_trans (le_of_eq (by show x^n / (2*↑(n !)) = x^n * ((1/2:ℝ)/↑(n !));ring))
      (mul_le_mul_of_nonneg_left (regular_major n).2.2 p.le)
  have q := (le_abs_self _).trans ((norm_tsum_le_tsum_norm s.norm).trans b)
  have k := q.trans (div_le_div_of_nonneg_right
    (by norm_num [x] : (1-x^2)⁻¹ ≤ 2) (by positivity))
  exact (mul_le_mul_of_nonneg_left k p.le).trans_eq (by ring)

lemma principal_sharp {n : ℕ} (p : 0 < n) : (↑((n-1)!):ℝ) ≤ principal n := by
  unfold principal
  apply le_trans _ (Finset.single_le_sum (f := fun m =>
    (↑((n-m-1)!) : ℝ) / ↑(m !) * (x^2)^m) (fun _ _ => by positivity)
    (Finset.mem_range.mpr p))
  simp only [Nat.sub_zero,Nat.factorial_zero,Nat.cast_one,div_one,pow_zero,mul_one]
  exact le_rfl

lemma sharp_Y {n : ℕ} (p : 0 < n) : (↑((n-1)!):ℝ)/(8*x^n) ≤ |Y n| := by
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
  have f : (1:ℝ) ≤ ↑((n-1)!) := by exact_mod_cast Nat.factorial_pos (n-1)
  have f' := mul_le_mul_of_nonneg_right pi_lt_four.le
    (show (0:ℝ) ≤ ↑((n-1)!) by positivity)
  nlinarith only [e,principal_sharp p,f,f',mul_nonpos_of_nonpos_of_nonneg ln hx.le,
    mul_le_mul_of_nonneg_right a hx.le,
    mul_self_le_mul_self hx.le hu]

lemma slope_lower (n : ℕ) :
    x^(n+1) / (4*h*↑(n !)) ≤ (((n+1:ℕ):ℝ)/h * J (n+1) - J (n+2)) := by
  have h₀ := radius.1
  have x₀ := pos
  have a := mul_le_mul_of_nonneg_left (sharp_J (n+1)).1
    (show 0 ≤ ((n+1:ℕ):ℝ)/h by positivity)
  apply le_trans _ (sub_le_sub a (sharp_J (n+2)).2)
  rw [Nat.factorial_succ (n+1),Nat.factorial_succ n,pow_succ x (n+1)]
  push_cast
  field_simp
  nlinarith [show (0:ℝ) ≤ n by positivity,show x*h ≤ 1/16 by norm_num [x,h]]

end SingleWave.Disk

import SFF.HeadRadial
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def coreReal (n : ℕ) := (jr a n * jr b n + ir a n * ir b n) / (jr a n^2+ir a n^2)

lemma real_ratio (n : ℕ) : (ratio n).re = coreReal n * q^(n+1) := by
  have ha := a_pos
  have hb := b_pos
  have h := df_pos n
  have aa : sphY n a = -(ir a n * df n / a^(n+1)) := by rw [←ir_field ha,neg_neg]
  have bb : sphY n b = -(ir b n * df n / b^(n+1)) := by rw [←ir_field hb,neg_neg]
  simp only [ratio,hankel,H,Complex.div_re,Complex.normSq_apply,Complex.add_re,
    Complex.add_im,Complex.mul_im,Complex.mul_re,Complex.I_re,Complex.I_im,Complex.ofReal_re,
    Complex.ofReal_im,zero_mul,one_mul,mul_zero,sub_zero,add_zero,zero_add]
  rw [aa,bb,jr_field ha,jr_field hb,coreReal,q,div_pow]
  simp only [neg_mul_neg]
  rw [show (jr a n * df n / a^(n+1))*(jr a n * df n / a^(n+1)) +
      (ir a n * df n / a^(n+1))*(ir a n * df n / a^(n+1)) =
      (jr a n ^ 2 + ir a n ^ 2) * (df n / a^(n+1))^2 by ring]
  simp only [div_eq_mul_inv,mul_inv_rev]
  field_simp

lemma core_window {n : ℕ} (h : 1 ≤ n) (k : n ≤ 32) : 0.2 ≤ |coreReal n| ∧ |coreReal n| ≤ 35 := by
  obtain ⟨l,r⟩ := table_a.2 n h k
  obtain ⟨t,u⟩ := table_b.2 n h k
  have e := product_minor h
  have lower : 0.9 ≤ |jr a n * jr b n + ir a n * ir b n| := by
    have j := abs_sub_abs_le_abs_sub (ir a n * ir b n) (-(jr a n*jr b n))
    rw [abs_neg,sub_neg_eq_add,add_comm (ir a n * ir b n),abs_mul (ir a n),
      abs_of_pos (by linarith : 0 < ir a n)] at j
    have s := mul_le_mul l t (by split <;>norm_num) (by linarith)
    split_ifs at t e s <;> linarith
  have upper : |jr a n * jr b n + ir a n * ir b n| ≤ 35 := by
    apply (abs_add_le ..).trans
    rw [abs_mul (ir a n),abs_of_pos (by linarith : 0 < ir a n)]
    have s := mul_le_mul r u (abs_nonneg _) (by norm_num)
    split_ifs at e <;>linarith
  have d : 1 ≤ jr a n^2+ir a n^2 := by nlinarith [sq_nonneg (jr a n)]
  have g : jr a n^2+ir a n^2 ≤ 3 := by
    nlinarith [(abs_le.mp (jr_a n)).1,(abs_le.mp (jr_a n)).2]
  have p : 0 < jr a n^2+ir a n^2 := by linarith
  rw [coreReal,abs_div,abs_of_pos p,le_div_iff₀ p,div_le_iff₀ p]
  constructor <;>linarith

theorem re_all (n : ℕ) : 0.2*q^(n+1) ≤ |(ratio n).re| ∧ |(ratio n).re| ≤ 35*q^(n+1) := by
  have p : 0 < q := by linarith [boundsQ.1]
  rcases le_total 32 n with h|h
  · rw [abs_of_pos (positive_real h)]
    obtain ⟨t,s⟩ := transfer_size h
    exact ⟨t,by linarith [Complex.re_le_norm (ratio n),positive_real h]⟩
  by_cases hn : n = 0
  · rw [hn,ratio₀,Complex.ofReal_re,abs_of_pos p]
    norm_num
    constructor <;>linarith
  rw [real_ratio,abs_mul,abs_of_pos (pow_pos p _)]
  obtain ⟨t,s⟩ := core_window (show 1 ≤ n by omega) h
  exact ⟨mul_le_mul_of_nonneg_right t (by positivity),mul_le_mul_of_nonneg_right s (by positivity)⟩

theorem unshifted (n : ℕ) : wallRow 0 (delta n) (n+3) ≠ 0 := by
  rw [diag_formula]
  apply mul_ne_zero (by linarith [lower_lead n])
  intro e
  have t : beta*(ratio n).re = alpha*(ratio (n+3)).re := by linarith
  have p : 0 < q := by linarith [boundsQ.1]
  have j : q^3 ≤ 0.002 := (pow_le_pow_left₀ p.le boundsQ.2.le 3).trans (by norm_num)
  have a' : |alpha| ≤ 1 := by rw [abs_le];constructor <;> linarith [boundsAlpha.1,boundsAlpha.2]
  have h := mul_le_mul boundsBeta.1.le (re_all n).1 (by positivity) beta_pos.le
  rw [←abs_of_pos beta_pos,←abs_mul,t,abs_mul] at h
  have g := mul_le_mul a' (re_all (n+3)).2 (abs_nonneg _) (by norm_num)
  rw [show n+3+1=n+1+3 by omega,pow_add q] at g
  linarith [mul_le_mul_of_nonneg_left j (pow_pos p (n+1)).le,pow_pos p (n+1)]

theorem divisor_nonzero {u : ℝ} (hu : |u| ≤ 1/10) (n : ℕ) : divisor u n ≠ 0 := by
  by_cases h : n < 32
  · rw [divisor,if_pos h]
    exact unshifted n
  · exact (tail_denominator hu (le_of_not_gt h)).1

end SingleWave.Seed

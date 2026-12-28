import SFF.FullOperator
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def wt (r : ℝ) (n : ℕ) := r^n / df n

lemma wt_pos {r : ℝ} (hr : 0 < r) (n) : 0 < wt r n :=
  div_pos (pow_pos hr _) (df_pos n)

lemma wt_decrease {r : ℝ} (hr : 0 < r) {n : ℕ} (h : r ≤ 2*n+1) (i) (hi : n ≤ i) :
    wt r i ≤ wt r n := by
  induction i, hi using Nat.le_induction with
  | base => exact le_rfl
  | succ i hi ih =>
    apply le_trans _ ih
    have e : r ≤ 2*i+1 := by linarith [show (n:ℝ) ≤ i by exact_mod_cast hi]
    have := df_pos i
    rw [wt,wt,df,pow_succ]
    field_simp
    linarith

lemma j_large {x : ℝ} (h : Region x) (n) : |sphJ n x| ≤ 7^n/df (n+1) := by
  rw [le_div_iff₀ (df_pos _),df_eq,mul_comm,←abs_of_pos (oddFactor_pos n),←abs_mul]
  exact (radial_bound n h.pos).trans (pow_le_pow_left₀ h.pos.le h.small _)

lemma mismatch_size {n : ℕ} (h : 32 ≤ n) : ‖mismatchLoad n‖ ≤ 7*wt 7 n := by
  have jr := j_large inner_region n
  have jj := j_large outer_region n
  have qn : q^(n+1) ≤ 1 := pow_le_one₀ (by linarith [boundsQ.1]) (by linarith [boundsQ.2])
  have jh : ‖ratio n‖ ≤ 6 := by linarith [(transfer_size h).2]
  have t : ‖mismatch n‖ ≤ 7*(7^n / df (n+1)) := by
    rw [mismatch]
    apply (norm_sub_le ..).trans
    rw [norm_mul,Complex.norm_real,Complex.norm_real,Real.norm_eq_abs,Real.norm_eq_abs]
    linarith only [jj,mul_le_mul jh jr (abs_nonneg _) (by norm_num)]
  have c : (2*n+1:ℂ) = ((2*n+1:ℝ):ℂ) := by push_cast;rfl
  rw [mismatchLoad,c,norm_mul,norm_mul,norm_pow,Complex.norm_I,one_pow,mul_one,
    Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (by positivity)]
  apply (mul_le_mul_of_nonneg_left t (by positivity : 0 ≤ (2*n+1:ℝ))).trans
  have := df_pos n
  rw [df,wt]
  field_simp
  exact le_rfl

lemma load_small {n : ℕ} (hn : 32 ≤ n) {z : ℂ} (hz : ‖z‖ = 1) (i) (hi : n ≤ i) :
    |(z*mismatchLoad i).re| ≤ 7*wt 7 n ∧ |(z*mismatchLoad i).im| ≤ 7*wt 7 n := by
  have e : (7:ℝ) ≤ 2*n+1 := by linarith [show (32:ℝ) ≤ n by exact_mod_cast hn]
  have h : ‖z*mismatchLoad i‖ ≤ 7*wt 7 n := by
    rw [norm_mul,hz,one_mul]
    exact (mismatch_size (hn.trans hi)).trans
      (mul_le_mul_of_nonneg_left (wt_decrease (by norm_num) e i hi) (by norm_num))
  exact ⟨(Complex.abs_re_le_norm _).trans h,(Complex.abs_im_le_norm _).trans h⟩

lemma forcing_major {n : ℕ} (hn : 32 ≤ n) {z : ℂ} (hz : ‖z‖ = 1)
    {u : ℝ} (hu : |u| ≤ 1/10) : |rhs u z (n+3)| ≤ 60 * wt 7 n := by
  have wp := wt_pos (by norm_num : (0:ℝ)<7) n
  have m (v : Seq) (h : ∀ i, n ≤ i → |v i| ≤ 7*wt 7 n) : |M v (n+3)| ≤ 28*wt 7 n := by
    linarith only [M_bound v n,h n le_rfl,h (n+2) (by omega),h (n+4) (by omega),h (n+6) (by omega)]
  have l := m (fun i => (z*mismatchLoad i).re) (fun i hi => (load_small hn hz i hi).1)
  have r := m (fun i => (z*mismatchLoad i).im) (fun i hi => (load_small hn hz i hi).2)
  have a := (load_small hn hz (n+3) (by omega)).2
  have g : |gamma⁻¹| ≤ 1 := by
    rw [abs_inv]
    exact inv_le_one_of_one_le₀ (by linarith [neg_le_abs gamma,boundsGamma])
  have x : |alpha| ≤ 1 := by rw [abs_le];constructor <;> linarith [boundsAlpha.1,boundsAlpha.2]
  have b₀ : |beta| ≤ 9 := by rw [abs_of_pos beta_pos];exact boundsBeta.2.le
  rw [rhs,forcingRow,abs_mul]
  apply (mul_le_of_le_one_left (abs_nonneg _) g).trans
  apply (abs_sub ..).trans
  apply (add_le_add_left (abs_add_le ..) _).trans
  simp only [abs_mul,abs_of_pos (by norm_num : (0:ℝ)<1/10)]
  have j := mul_le_mul x a (abs_nonneg _) (by norm_num)
  have k := mul_le_mul (mul_le_mul hu b₀ (abs_nonneg _) (by norm_num)) r (abs_nonneg _) (by norm_num)
  have o := mul_le_mul (mul_le_mul_of_nonneg_left b₀ (by norm_num : (0:ℝ) ≤ 1/10))
    l (abs_nonneg _) (by norm_num)
  linarith only [j,k,o,wp]

end SingleWave.Seed

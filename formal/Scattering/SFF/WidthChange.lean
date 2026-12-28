import SFF.Isomorphism
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

variable {R u : ℝ} {v : Seq}
lemma qpos : 0 < q := by linarith [boundsQ.1]
def outBase (R : ℝ) := R / q^2
lemma out_gt (p : 1 < R) : 1 < outBase R := by
  rw [outBase,lt_div_iff₀ (sq_pos_of_pos qpos)]
  nlinarith [boundsQ.1,boundsQ.2]

lemma width_exp (σ : ℝ) : outBase (exp (2*σ)) = exp (2*(σ + log (1/q))) := by
  rw [outBase,mul_add,exp_add,two_mul (log _),exp_add,Real.exp_log (by have := qpos;positivity)]
  ring

lemma drop_two (p : 1 < R) : Hilbert R v ↔ Hilbert R (fun n => v (n+2)) := by
  unfold Hilbert
  rw [←summable_nat_add_iff 2]
  have w := weight_mild p.le
  have q := zero_lt_one.trans p
  constructor
  · intro s
    apply (s.mul_left 4).of_nonneg_of_le (fun n => mul_nonneg (w.nn n) (sq_nonneg _))
    intro n
    rw [←mul_assoc]
    exact mul_le_mul_of_nonneg_right (w.ratio n 2 (by norm_num)) (sq_nonneg _)
  · intro s
    apply (s.mul_left (R^2)).of_nonneg_of_le (fun n => mul_nonneg (w.nn (n+2)) (sq_nonneg _))
    intro n
    rw [←mul_assoc]
    apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    rw [sqWeight,sqWeight,pow_add,mul_comm (R^n),←mul_div_assoc]
    apply div_le_div_of_nonneg_left (by positivity) (by positivity)
    exact Real.sqrt_le_sqrt (by push_cast;linarith)

lemma upper_divisor (hu : |u| ≤ 1/10) {n : ℕ} (hn : 32 ≤ n) :
    |divisor u n| ≤ 100*q^n := by
  have qp := qpos
  have a : |alpha| ≤ 1 := by rw [abs_le];constructor <;>linarith [boundsAlpha.1,boundsAlpha.2]
  have b : |beta| ≤ 10 := by rw [abs_of_pos beta_pos];linarith [boundsBeta.2]
  have z (i : ℕ) (hi : n ≤ i) : ‖ratio i‖ ≤ 6*q^n :=
    (transfer_size (show 32 ≤ i by omega)).2.trans (mul_le_mul_of_nonneg_left
      (pow_le_pow_of_le_one qp.le (by linarith [boundsQ.2]) (by omega)) (by norm_num))
  have f (x : ℝ) (hx : |x| ≤ 1/10) (i) (hi : n ≤ i) :
      |x*(ratio i).re + u*(ratio i).im| ≤ 2*q^n := by
    apply (abs_add_le ..).trans
    rw [abs_mul,abs_mul]
    have r := mul_le_mul hx ((Complex.abs_re_le_norm _).trans (z i hi)) (abs_nonneg _) (by norm_num)
    have t := mul_le_mul hu ((Complex.abs_im_le_norm _).trans (z i hi)) (abs_nonneg _) (by norm_num)
    linarith [pow_pos qp n]
  rw [divisor,if_neg hn.not_gt,diag_formula,abs_mul]
  apply (mul_le_of_le_one_left (abs_nonneg _) (factors n).1).trans
  apply (abs_add_le ..).trans
  rw [abs_mul,abs_mul]
  have t := mul_le_mul b (f (-(1/10)) (by norm_num) n le_rfl) (abs_nonneg _) (by norm_num)
  have s := mul_le_mul a (f (1/10) (by norm_num) (n+3) (by omega)) (abs_nonneg _) (by norm_num)
  linarith [pow_pos qp n]

lemma weight_ratio (R : ℝ) (n : ℕ) :
    sqWeight (outBase R) n * (q^n)^2 = sqWeight R n := by
  have := qpos
  rw [sqWeight,sqWeight,outBase,div_pow,←pow_mul,←pow_mul,Nat.mul_comm 2 n]
  field_simp

lemma change_width (p : 1 < R) (h : u ∈ parameter) :
    Hilbert (outBase R) (fun n => divisor u n * v n) ↔ Hilbert R v := by
  unfold Hilbert
  rw [←summable_nat_add_iff 32,←summable_nat_add_iff 32 (f := fun n => sqWeight R n * v n^2)]
  have b := weight_mild (out_gt p).le
  have a := weight_mild p.le
  have qp := qpos
  constructor
  · intro s
    apply (s.mul_left (1000^2)).of_nonneg_of_le (fun i => mul_nonneg (a.nn (i+32)) (sq_nonneg _))
    intro i
    have y := (tail_denominator (small_u h) (n := i+32) (by omega)).2
    rw [pow_succ _ (i+32)] at y
    have w : q^(i+32) ≤ 1000 * |divisor u (i+32)| := by
      linarith [mul_lt_mul_of_pos_left boundsQ.1 (pow_pos qp (i+32)),pow_pos qp (i+32)]
    have f := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (pow_pos qp _).le w 2)
        (sq_nonneg (v (i+32)))) (b.nn (i+32))
    rw [←weight_ratio R,mul_pow (divisor u _)]
    rw [mul_pow,sq_abs] at f
    linarith only [f]
  · intro s
    apply (s.mul_left (100^2)).of_nonneg_of_le (fun i => mul_nonneg (b.nn (i+32)) (sq_nonneg _))
    intro i
    have w := upper_divisor (small_u h) (n := i+32) (by omega)
    have f := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (abs_nonneg _) w 2)
        (sq_nonneg (v (i+32)))) (b.nn (i+32))
    rw [←weight_ratio R,mul_pow (divisor u _)]
    rw [mul_pow,sq_abs] at f
    linarith only [f]

end SingleWave.Seed

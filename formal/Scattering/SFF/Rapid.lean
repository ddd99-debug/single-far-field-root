import SFF.Velocity
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def Rapid (v : Seq) := ∀ R : ℝ, 1 ≤ R → Summable (fun i => |v i| * R^i)
variable {v w : Seq}

lemma Factorial.rapid (h : Factorial v) : Rapid v := by
  obtain ⟨C,hc,h⟩ := h
  intro R hr
  have p := zero_lt_one.trans_le hr
  refine ((Real.summable_pow_div_factorial (70*R)).mul_left C).of_nonneg_of_le
    (fun n => by positivity) (fun n => ?_)
  apply (mul_le_mul_of_nonneg_right (h n) (pow_pos p n).le).trans
  rw [mul_pow]
  exact le_of_eq (by ring)

lemma Rapid.mix' (hv : Rapid v) (hw : Rapid w) (x y : ℝ) : Rapid (mix x y v w) := by
  intro R hr
  have p := zero_lt_one.trans_le hr
  refine (((hv R hr).mul_left |x|).add ((hw R hr).mul_left |y|)).of_nonneg_of_le
    (fun i => by positivity) (fun i => ?_)
  unfold mix
  apply (mul_le_mul_of_nonneg_right (abs_add_le ..) (pow_pos p i).le).trans
  rw [abs_mul,abs_mul]
  exact le_of_eq (by ring)

lemma Rapid.bound {C : ℝ} {N : ℕ} (hv : Rapid v) (h : ∀ i, N ≤ i → |w i| ≤ C*|v i|) :
    Rapid w := by
  intro R hr
  have p := zero_lt_one.trans_le hr
  have s := (hv R hr).mul_left C
  rw [←summable_nat_add_iff N] at s ⊢
  refine s.of_nonneg_of_le (fun i => by positivity) (fun i => ?_)
  rw [←mul_assoc]
  exact mul_le_mul_of_nonneg_right (h _ (by omega)) (by positivity)

lemma Rapid.shift (hv : Rapid v) (j : ℕ) : Rapid (fun i => v (i+j)) := by
  intro R hr
  have p := zero_lt_one.trans_le hr
  apply ((summable_nat_add_iff j).mpr (hv R hr)).of_nonneg_of_le (fun i => by positivity)
  intro i
  exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hr (by omega)) (abs_nonneg _)

lemma Rapid.band (hv : Rapid v) : Rapid (M v) := by
  intro R hr
  have p := zero_lt_one.trans_le hr
  rw [←summable_nat_add_iff 3]
  have g := ((((hv R hr).add (hv.shift 2 R hr)).add (hv.shift 4 R hr)).add
    (hv.shift 6 R hr)).mul_right (R^3)
  refine g.of_nonneg_of_le (fun i => by positivity) (fun i => ?_)
  apply (mul_le_mul_of_nonneg_right (M_bound v i) (by positivity : 0 ≤ R^(i+3))).trans
  rw [pow_add]
  exact le_of_eq (by ring)

lemma Rapid.er (hv : Rapid v) : Rapid (Er v) := by
  apply hv.bound (C := 6) (N := 32)
  intro i hi
  rw [Er,abs_mul]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  exact (Complex.abs_re_le_norm _).trans ((transfer_size hi).2.trans
    (mul_le_of_le_one_right (by norm_num) (pow_le_one₀ qpos.le (by linarith [boundsQ.2]))))

lemma Rapid.ei (hv : Rapid v) : Rapid (Ei v) := by
  apply hv.bound (C := 6) (N := 32)
  intro i hi
  rw [Ei,abs_mul]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  exact (Complex.abs_im_le_norm _).trans ((transfer_size hi).2.trans
    (mul_le_of_le_one_right (by norm_num) (pow_le_one₀ qpos.le (by linarith [boundsQ.2]))))

lemma rapid_wt : Rapid (wt 7) := by
  apply Factorial.rapid
  refine ⟨1,zero_le_one,fun n => ?_⟩
  rw [abs_of_pos (wt_pos (by norm_num) n),one_mul,wt]
  exact (div_le_div_of_nonneg_right (pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 7)
    (by norm_num : (7:ℝ) ≤ 70) n) (df_pos n).le).trans
      (div_le_div_of_nonneg_left (by positivity) (by positivity) (df_fac n))

lemma rapid_force {z : ℂ} (hz : ‖z‖ = 1) :
    Rapid (fun i => (z*mismatchLoad i).re) ∧ Rapid (fun i => (z*mismatchLoad i).im) := by
  have t (i) (hi : 32 ≤ i) := load_small hi hz i le_rfl
  constructor
  · apply rapid_wt.bound (C := 7) (N := 32)
    intro i hi
    rw [abs_of_pos (wt_pos (by norm_num) i)]
    exact (t i hi).1
  · apply rapid_wt.bound (C := 7) (N := 32)
    intro i hi
    rw [abs_of_pos (wt_pos (by norm_num) i)]
    exact (t i hi).2

lemma Rapid.entire (h : Rapid v) : Differentiable ℂ (angularField v) := by
  intro z
  let M := ‖z‖+1
  have hp : 1 ≤ M := by unfold M;linarith [norm_nonneg z]
  have t : DifferentiableOn ℂ (angularField v) (Metric.ball z 1) := by
    refine Complex.differentiableOn_tsum_of_summable_norm
      (F := fun n w => (v n:ℂ)*solid n w 1) (h (3*M) (by linarith))
      (fun n => (differentiableOn_const _).mul (solid_diff differentiableOn_id
        (differentiableOn_const _) n)) Metric.isOpen_ball ?_
    intro n w hw
    have a : ‖w‖ ≤ M := by
      rw [Metric.mem_ball,dist_eq_norm] at hw
      unfold M
      linarith [norm_sub_norm_le w z]
    rw [norm_mul,Complex.norm_real,Real.norm_eq_abs]
    exact mul_le_mul_of_nonneg_left
      (solid_bound a (show ‖(1:ℂ)‖ ≤ M^2 by simp;linarith [le_abs_self M]) n)
      (abs_nonneg _)
  exact t.differentiableAt (Metric.isOpen_ball.mem_nhds (by simp))
end SingleWave.Seed

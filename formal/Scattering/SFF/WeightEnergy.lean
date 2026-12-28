import SFF.Absorb
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

lemma df_fac (n : ℕ) : (↑(n !) : ℝ) ≤ df n := by
  induction n with
  | zero => norm_num [df]
  | succ n ih =>
    rw [df,Nat.factorial_succ]
    push_cast
    exact mul_le_mul (by linarith) ih (by positivity) (by positivity)

lemma wt_energy {R : ℝ} (p : 1 ≤ R) : Hilbert R (wt 70) := by
  have pr := zero_lt_one.trans_le p
  apply (Real.summable_pow_div_factorial (R*70^2)).of_nonneg_of_le
    (fun i => mul_nonneg ((weight_mild p).nn i) (sq_nonneg _))
  intro n
  have h : 1 ≤ √((n:ℝ)+1) := Real.one_le_sqrt.mpr (by linarith)
  have b : (↑(n !) : ℝ) ≤ (df n)^2 :=
    (df_fac n).trans (by nlinarith [df_ge_one n])
  unfold wt sqWeight
  rw [div_pow,mul_pow R,←pow_mul,←pow_mul,←mul_div_mul_comm,Nat.mul_comm 2 n]
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  exact b.trans (le_mul_of_one_le_left (sq_nonneg _) h)

variable {R u m : ℝ} {v : Seq}

lemma weight_lower (p : 1 < R) (n : ℕ) : min 1 (R-1) ≤ sqWeight R n := by
  have t := one_add_mul_le_pow (show -2 ≤ R-1 by linarith) n
  rw [show 1+(R-1) = R by ring] at t
  rw [sqWeight,le_div_iff₀ (by positivity)]
  have h : √((n:ℝ)+1) ≤ (n:ℝ)+1 := Real.sqrt_le_iff.mpr ⟨by positivity,by nlinarith⟩
  apply (mul_le_mul_of_nonneg_left h (le_min zero_le_one (by linarith))).trans
  linarith only [min_le_left (1:ℝ) (R-1),t,
    mul_le_mul_of_nonneg_right (min_le_right (1:ℝ) (R-1)) (Nat.cast_nonneg (α := ℝ) n)]

lemma Hilbert.bdd (g : Hilbert R v) (p : 1 < R) : ∃ C : ℝ, ∀ i, |v i| ≤ C := by
  obtain ⟨K,hK⟩ := (Summable.tendsto_atTop_zero g).bddAbove_range
  have t : 0 < min 1 (R-1) := lt_min zero_lt_one (by linarith)
  refine ⟨√(K/min 1 (R-1)),fun i => Real.abs_le_sqrt ?_⟩
  rw [le_div_iff₀ t,mul_comm]
  exact (mul_le_mul_of_nonneg_right (weight_lower p i) (sq_nonneg _)).trans
    (hK (mem_range_self i))

lemma add_energy {f g : Seq} (a : Hilbert R f) (b : Hilbert R g) (x y : ℝ) :
    Summable (fun n => sqWeight R n * (x*f n^2+y*g n^2)) := by
  have m : Summable (fun n => sqWeight R n * f n^2) := a
  have k : Summable (fun n => sqWeight R n * g n^2) := b
  exact ((m.mul_left x).add (k.mul_left y)).congr (fun n => by ring)

lemma has_energy_of_tail {f g : Seq} (hg : Summable (fun i => sqWeight R i * g i))
    (e : ∀ i, 35 ≤ i → f i = g i) : Summable (fun i => sqWeight R i * f i) := by
  rw [←summable_nat_add_iff 35] at hg ⊢
  exact hg.congr (fun n => by rw [e _ (by omega : 35 ≤ n+35)])

lemma quadratic_cost {x y t s : ℝ} (h : |x-y| ≤ 0.04*t + s) :
    x^2 ≤ 4*y^2 + 4*s^2 + 0.01*t^2 := by
  have b : |x| ≤ |y| + s + 0.04*t := by linarith [abs_sub_abs_le_abs_sub x y]
  have a := pow_le_pow_left₀ (abs_nonneg _) b 2
  rw [sq_abs] at a
  nlinarith [sq_nonneg (|y|-s),sq_nonneg (|y|+s-0.04*t),sq_abs y]

end SingleWave.Seed

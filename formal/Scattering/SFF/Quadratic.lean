import SFF.ChooseScale
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

namespace Newton
/-- A = C δ₀⁻⁴⁰ 2⁸⁰. The power b is kept symbolic while proving
    the convergence bounds to avoid expanding enormous numerals. -/
structure Rate (A b : ℝ) (e : ℕ → ℝ) : Prop where
  pos : 0 < A
  width : 1 ≤ b
  nn : ∀ n, 0 ≤ e n
  start : A*e 0 ≤ 1/2
  step : ∀ n, b * e (n+1) ≤ A * b^n * e n ^ 2

namespace Rate
variable {A b : ℝ} {e : ℕ → ℝ} (h : Rate A b e)

include h

lemma rescaled (n : ℕ) :
    A*b^(n+1)*e (n+1) ≤ (A*b^n*e n)^2 := by
  have ha := h.pos
  have hb := zero_lt_one.trans_le h.width
  rw [pow_succ]
  linarith only [mul_le_mul_of_nonneg_left (h.step n)
    (mul_nonneg ha.le (pow_nonneg hb.le n))]

lemma double_exp (n : ℕ) :
    A*b^n*e n ≤ (A*e 0)^(2^n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ (2:ℕ) n, pow_mul]
    have ha := h.pos
    have hb := zero_lt_one.trans_le h.width
    exact (h.rescaled n).trans (pow_le_pow_left₀ (mul_nonneg (by positivity) (h.nn _)) ih _)

lemma half (n : ℕ) : A*b^n*e n ≤ 1/2 := by
  have j := h.start
  apply (h.double_exp n).trans
  exact (pow_le_pow_of_le_one (mul_nonneg h.pos.le (h.nn _))
    (j.trans (by norm_num)) (one_le_pow₀ (by norm_num : (1:ℕ) ≤ 2) : 1 ≤ 2^n)).trans
      (by simpa using j)

lemma contract (n : ℕ) : b * e (n+1) ≤ (1/2)*e n := by
  apply (h.step _).trans
  rw [sq,←mul_assoc]
  exact mul_le_mul_of_nonneg_right (h.half n) (h.nn n)

lemma shifted (k n : ℕ) : b^n * e (n+k) ≤ (1/2:ℝ)^n * e k := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hb := zero_lt_one.trans_le h.width
    rw [pow_succ,pow_succ,show n+1+k=n+k+1 by omega]
    linarith only [ih,mul_le_mul_of_nonneg_left (h.contract (n+k)) (pow_nonneg hb.le n)]

lemma decay (k n : ℕ) : e (n+k) ≤ (1/2:ℝ)^n * e k :=
  (le_mul_of_one_le_left (h.nn _) (one_le_pow₀ h.width)).trans (h.shifted k n)

lemma admissible (n : ℕ) {d : ℝ} (hd : d ≤ b) (hd' : 0 ≤ d) :
    d^n * e n ≤ e 0 := by
  have h₁ : d^n * e n ≤ b^n * e n :=
    mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hd' hd _) (h.nn _)
  apply h₁.trans
  have r := h.shifted 0 n
  rw [add_zero] at r
  exact r.trans (mul_le_of_le_one_left (h.nn _) (pow_le_one₀ (by norm_num) (by norm_num)))

theorem tendsto : Tendsto e atTop (𝓝 0) := by
  have t := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).mul_const (e 0)
  rw [zero_mul] at t
  exact squeeze_zero h.nn (fun n => by simpa using h.decay 0 n) t

variable {Y : Type} [NormedAddCommGroup Y] [CompleteSpace Y]

/-- Includes the width-losing shape increments (d = 2^15) and the
    control increments (d = 1). -/
theorem updates (f : ℕ → Y) {d K : ℝ} (hd : d ≤ b) (hd' : 0 ≤ d) (hp : 0 ≤ K)
    (hf : ∀ n, ‖f n‖ ≤ K * (d^n * e n)) :
    Summable f ∧ ‖∑' n, f n‖ ≤ 2*K*e 0 := by
  have major := ((hasSum_geometric_of_lt_one (r := (1/2:ℝ)) (by norm_num)
    (by norm_num)).mul_right (e 0)).mul_left K
  have bd (n) : ‖f n‖ ≤ K*((1/2:ℝ)^n * e 0) := by
    apply (hf n).trans
    apply mul_le_mul_of_nonneg_left _ hp
    apply (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hd' hd n) (h.nn _)).trans
    simpa using h.shifted 0 n
  have s := major.summable.of_norm_bounded bd
  have sn := major.summable.of_nonneg_of_le (fun i => norm_nonneg (f i)) bd
  refine ⟨s,(norm_tsum_le_tsum_norm sn).trans ?_⟩
  apply (sn.tsum_le_tsum bd major.summable).trans
  rw [major.tsum_eq]
  exact le_of_eq (by ring)

end Rate
end Newton
end SingleWave

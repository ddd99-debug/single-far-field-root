import SFF.DiskEstimates
import SFF.Arrange
noncomputable section
open Set Filter Topology Real
namespace SingleWave.Disk
open RingArray

def H (n : ℕ) : ℂ := J n + (Y n:ℂ)*Complex.I
def quot (n : ℕ) : ℂ := (J n:ℂ)/H n

lemma first : 1/2 ≤ J 0 := by
  have t := (regular_major 0).2.2
  simpa [J] using t

lemma lower {n : ℕ} (p : 0 < n) : 1/(8*x^n) ≤ ‖H n‖ := by
  apply (Y_lower p).trans
  simpa [H] using Complex.abs_im_le_norm (H n)

lemma live (n : ℕ) : H n ≠ 0 := by
  cases n with
  | zero =>
    intro e
    have q := congrArg Complex.re e
    simp [H] at q
    linarith [first]
  | succ n =>
    have hp := pos
    exact norm_pos_iff.mp (lt_of_lt_of_le (by positivity) (lower (Nat.succ_pos n)))

lemma zero_quot : 1/96 ≤ ‖quot 0‖ := by
  have v : ‖H 0‖ ≤ 48 := by
    apply (norm_add_le ..).trans
    rw [norm_mul,Complex.norm_I,mul_one,Complex.norm_real,Complex.norm_real,
      Real.norm_eq_abs,Real.norm_eq_abs]
    have q := (J_bound 0).2
    rw [pow_zero,mul_one] at q
    linarith [Y_zero]
  rw [quot,norm_div,Complex.norm_real,Real.norm_eq_abs,le_div_iff₀ (norm_pos_iff.mpr (live _))]
  linarith [first,le_abs_self (J 0)]

lemma tail_quot {n : ℕ} (p : 0 < n) : ‖quot n‖ ≤ 16*(x^2)^n := by
  have hp := pos
  rw [quot,norm_div,Complex.norm_real,Real.norm_eq_abs]
  apply le_trans (div_le_div₀ (by positivity) (J_bound n).2 (by positivity) (lower p))
  exact le_of_eq (by rw [← pow_mul,mul_comm 2 n,pow_mul];field_simp;ring)

/-- Positive and negative integer orders have identical quotients. -/
def pairTerm (β : ℝ) (m : ℕ) :=
  quot (m+1) * (rot (((m:ℝ)+1)*β) + rot (-(((m:ℝ)+1)*β)))

lemma pair_bound (β : ℝ) (m : ℕ) : ‖pairTerm β m‖ ≤ (32*x^2)*(x^2)^m := by
  have e (a : ℝ) : ‖rot a‖ = 1 := by simp [rot,Complex.norm_exp]
  rw [pairTerm,norm_mul]
  apply le_trans (mul_le_mul (tail_quot (Nat.succ_pos _)) (norm_add_le ..)
    (norm_nonneg _) (by positivity))
  rw [e,e,pow_succ]
  exact le_of_eq (by ring)

theorem tail (β : ℝ) : Summable (pairTerm β) ∧ ‖∑' m, pairTerm β m‖ < 1/96 := by
  have g := (hasSum_geometric_of_lt_one (sq_nonneg x) (by norm_num [x] : x^2 < 1)).mul_left
    (32*x^2)
  have h := g.summable.of_norm_bounded (pair_bound β)
  have b := (norm_tsum_le_tsum_norm h.norm).trans
    (h.norm.tsum_le_tsum (pair_bound β) g.summable)
  rw [g.tsum_eq] at b
  exact ⟨h,b.trans_lt (by norm_num [x])⟩

/-- Full series in the disk formula, for the explicit positive h.
    Identification with a layer potential is a separate assertion. -/
def coefficient (β : ℝ) :=
  2 * Complex.I * (sin β:ℂ) * (quot 0 + ∑' m, pairTerm β m)

theorem nonzero {β : ℝ} (a : β ∈ Ioo 0 π) : coefficient β ≠ 0 := by
  have s := Complex.ofReal_ne_zero.mpr (sin_pos_of_mem_Ioo a).ne'
  apply mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) Complex.I_ne_zero) s)
  intro e
  have t := (tail β).2
  rw [show (∑' m, pairTerm β m) = -quot 0 by linear_combination e,norm_neg] at t
  exact (not_lt.mpr zero_quot) t

theorem place {A B : Body} (a : BallLike A) (b : BallLike B) (wa : Wall A) (wb : Wall B)
    (n : closure A ⊆ B) (m : Gap (frontier A) (frontier B))
    (d : Direction) {β : ℝ} (angle : β ∈ Ioo 0 π) (M : ℝ) :
    ∃ N : ℕ, 0 < N ∧ ∃ r : Fin N → ℂ → ℝ,
      (∀ i, Continuous (r i)) ∧
      (∀ z : ℂ, Shape d A B (group d β h (fun i => r i z))) ∧
      ∀ z : ℂ, ‖z‖ ≤ M → ∑ i, rot ((1-cos β)*r i z)*coefficient β = z := by
  simpa only [one_mul] using arrange a b wa wb n m d angle radius.1
    (show (0:ℝ) < 1 by norm_num) (nonzero angle) M

end SingleWave.Disk

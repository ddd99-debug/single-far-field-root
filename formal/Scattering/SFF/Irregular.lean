import SFF.StartBounds
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

/-- (2n-1)!!, including the convention (-1)!! = 1. -/
def df : ℕ → ℝ
  | 0 => 1
  | n+1 => (2*n+1:ℝ)*df n

lemma df_pos (n : ℕ) : 0 < df n := by
  induction n with
  | zero => exact one_pos
  | succ n ih => rw [df];positivity

lemma df_eq (n) : df (n+1) = oddFactor n := by
  induction n with
  | zero => norm_num [df,oddFactor]
  | succ n ih =>
    rw [df,ih,oddFactor]
    push_cast
    ring

def ir (x : ℝ) (n : ℕ) := -Y n x * x^n / df n

def den (n : ℕ) := (2*n+1:ℝ)*(2*n+3)
lemma den_pos (n) : 0 < den n := by unfold den;positivity

lemma ir_zero (x : ℝ) : ir x 0 = cos x := by simp [ir,Y,F,df]

lemma ir_one {x : ℝ} (hx : 0 < x) : ir x 1 = cos x + x*sin x := by
  simp [ir,Y,F,df]
  field_simp
  ring

lemma ir_step {x : ℝ} (hx : 0 < x) (n) :
    ir x (n+2) = ir x (n+1) - x^2 * ir x n / den n := by
  have := df_pos n
  simp only [ir,Y,F,df,den,Nat.cast_succ]
  rw [show (2:ℝ)*((n:ℝ)+1)+1=2*n+3 by ring]
  field_simp
  ring

lemma ir_field {x : ℝ} (hx : 0 < x) (n : ℕ) :
    -sphY n x = ir x n * df n / x^(n+1) := by
  have := df_pos n
  rw [ir,sphY]
  field_simp
  ring

lemma interval_product {u v z a b r : ℝ}
    (h : u ≤ z ∧ z ≤ v) (hp : 0 ≤ z) (e : a ≤ r ∧ r ≤ b) :
    (if a < 0 then v*a else u*a) ≤ z*r ∧ z*r ≤ (if b < 0 then u*b else v*b) := by
  constructor
  · apply le_trans _ (mul_le_mul_of_nonneg_left e.1 hp)
    split
    · exact mul_le_mul_of_nonpos_right h.2 (by linarith)
    · exact mul_le_mul_of_nonneg_right h.1 (by linarith)
  · apply le_trans (mul_le_mul_of_nonneg_left e.2 hp)
    split
    · exact mul_le_mul_of_nonpos_right h.1 (by linarith)
    · exact mul_le_mul_of_nonneg_right h.2 (by linarith)

lemma enclose {x u v a b c d : ℝ} (hx : 0 < x) (z : u ≤ x^2 ∧ x^2 ≤ v)
    (n : ℕ) (e : a ≤ ir x n ∧ ir x n ≤ b)
    (f : c ≤ ir x (n+1) ∧ ir x (n+1) ≤ d) (l r : ℝ)
    (h : l ≤ c - (if b < 0 then u*b else v*b) / den n)
    (j : d - (if a < 0 then v*a else u*a) / den n ≤ r) :
    l ≤ ir x (n+2) ∧ ir x (n+2) ≤ r := by
  rw [ir_step hx]
  obtain ⟨p,q⟩ := interval_product z (sq_nonneg _) e
  have hs := (den_pos n).le
  exact ⟨h.trans (sub_le_sub f.1 (div_le_div_of_nonneg_right q hs)),
    (sub_le_sub f.2 (div_le_div_of_nonneg_right p hs)).trans j⟩

end SingleWave.Seed

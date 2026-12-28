import SFF.MatrixFamily
open Set
namespace SingleWave.Box

open Seed Finset
abbrev IntSeq := ℕ → ℤ
def moved (r : IntSeq) (i : ℕ) := isum (fun k => diff tab preInt i k * r k) 41
def impact (e : IntSeq) (i : ℕ) := isum (fun j => |preInt i j| * e j) 32
abbrev Dominates (r e : IntSeq) (i : ℕ) :=
  moved r i + impact e i*S ≤ r i*(S*S)
noncomputable section
def P : Square := matrix preInt

lemma prop_error {u : ℝ} (h : u ∈ parameter) {r : IntSeq}
    (hr : ∀ k : Fin 41, 0 ≤ r k) (i : Fin 32) :
    (∑ k : Fin 41, |residualEntry u P i k| * val (r k)) * (S*S*S) ≤ (moved r i:ℝ) := by
  rw [moved,cast_sum,sum_mul]
  apply sum_le_sum
  intro k _
  have b : (0:ℝ) ≤ r k := by exact_mod_cast hr k
  rw [Int.cast_mul]
  apply le_trans _ (mul_le_mul_of_nonneg_right (diff_bound (protected_rows h) preInt i k) b)
  have t := sp
  rw [val,P]
  field_simp
  exact le_rfl

lemma prop_load {e : IntSeq} {g : Head} (hg : ∀ j : Fin 32, |g j| ≤ val (e j)) (i : Fin 32) :
    |asCore P g i| * (S*S) ≤ (impact e i:ℝ) := by
  change |∑ j, P i j * g j| * _ ≤ _
  apply (mul_le_mul_of_nonneg_right (abs_sum_le_sum_abs ..) (mul_pos sp sp).le).trans
  rw [impact,cast_sum,sum_mul]
  apply sum_le_sum
  intro j _
  rw [abs_mul,Int.cast_mul,Int.cast_abs]
  apply le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (hg j) (abs_nonneg _)) (mul_pos sp sp).le)
  rw [P,matrix,val,val,abs_div,abs_of_pos sp]
  have := sp
  field_simp
  exact le_rfl

lemma prop_total {u : ℝ} (h : u ∈ parameter) {r e : IntSeq}
    (hr : ∀ k : Fin 41, 0 ≤ r k) {g : Head} (hg : ∀ j : Fin 32, |g j| ≤ val (e j))
    (i : Fin 32) (yes : Dominates r e i) :
    (∑ k : Fin 41, |residualEntry u P i k| * val (r k)) + |asCore P g i| ≤ val (r i) := by
  have t := sp
  have l : (moved r i:ℝ) + impact e i * S ≤ r i * ((S:ℝ)*S) := by
    unfold Dominates at yes
    exact_mod_cast yes
  apply le_of_mul_le_mul_right _ (mul_pos (mul_pos t t) t)
  rw [add_mul,←mul_assoc |asCore P g i|,val]
  apply (add_le_add (prop_error h hr i) (mul_le_mul_of_nonneg_right (prop_load hg i) t.le)).trans
  apply l.trans
  field_simp
  exact le_rfl

end
end SingleWave.Box

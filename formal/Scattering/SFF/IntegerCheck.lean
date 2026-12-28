import SFF.BoxRow
open Set
namespace SingleWave.Box

open Seed Finset
abbrev Pmat := ℕ → ℕ → ℤ
abbrev Grid := ℕ → ℕ → B

def isum (f : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | n+1 => isum f n + f n

lemma cast_sum (f : ℕ → ℤ) (n : ℕ) :
    (isum f n : ℝ) = ∑ i : Fin n, (f i.val:ℝ) := by
  induction n with
  | zero => simp [isum]
  | succ n ih =>
    rw [isum,Int.cast_add,ih,Fin.sum_univ_castSucc]
    rfl

def low (p : ℤ) (a : B) := min (p*a.lo) (p*a.hi)
def high (p : ℤ) (a : B) := max (p*a.lo) (p*a.hi)
def target (i k : ℕ) := if i = k then S*S else 0
def diff (m : Grid) (p : Pmat) (i k : ℕ) :=
  max (target i k - isum (fun j => low (p i j) (m j k)) 32)
    (isum (fun j => high (p i j) (m j k)) 32 - target i k)

def size (p : Pmat) (i : ℕ) := isum (fun j => |p i j|) 32
def error (m : Grid) (p : Pmat) (i : ℕ) := isum (diff m p i) 41

abbrev Pass (m : Grid) (p : Pmat) (i : ℕ) :=
  size p i * 1000 ≤ 5623 * S ∧ error m p i * 1000000 ≤ 288140 * (S*S)

noncomputable def matrix (p : Pmat) : Square := fun i j => val (p i.val j.val)

theorem one_interval {x : ℝ} {a : B} (h : Has a x) (v : a.ok = true) (p : ℤ) :
    (low p a:ℝ) ≤ val p * x * (S*S) ∧ val p * x * (S*S) ≤ (high p a:ℝ) := by
  have e := h.scaled v
  have q : val p * x * (S*S) = (p:ℝ)*(x*S) := by
    have := sp
    rw [val]
    field_simp
  rw [q,low,high,Int.cast_min,Int.cast_max,Int.cast_mul,Int.cast_mul]
  rcases le_total (0:ℝ) (p:ℝ) with l|l
  · exact ⟨min_le_of_left_le (mul_le_mul_of_nonneg_left e.1 l),
      le_max_of_le_right (mul_le_mul_of_nonneg_left e.2 l)⟩
  · exact ⟨min_le_of_right_le (mul_le_mul_of_nonpos_left e.2 l),
      le_max_of_le_left (mul_le_mul_of_nonpos_left e.1 l)⟩

variable {m : Grid} {u : ℝ} {p : Pmat}
def Covers (m : Grid) (u : ℝ) := ∀ (i : Fin 32) (k : Fin 41),
  Has (m i k) (entry u i k) ∧ (m i k).ok = true

lemma diff_bound (h : Covers m u) (p : Pmat) (i : Fin 32) (k : Fin 41) :
    |residualEntry u (matrix p) i k| * (S*S) ≤ (diff m p i k:ℝ) := by
  have e (j : Fin 32) := one_interval (h j k).1 (h j k).2 (p i j)
  have lo := sum_le_sum (s := univ) (fun j _ => (e j).1)
  have hi := sum_le_sum (s := univ) (fun j _ => (e j).2)
  rw [diff,Int.cast_max,Int.cast_sub,Int.cast_sub,cast_sum,cast_sum,←abs_of_pos (mul_pos sp sp),
    ←abs_mul,residualEntry,sub_mul,sum_mul]
  have q : ((if i.val = k.val then (1:ℝ) else 0)*(S*S)) = (target i k:ℝ) := by
    simp [target]
  rw [q,abs_le]
  unfold matrix
  constructor
  · exact neg_le.mpr (by rw [neg_sub];exact le_max_of_le_right (sub_le_sub_right hi _))
  · exact le_max_of_le_left (sub_le_sub_left lo _)

theorem certificate (h : Covers m u) (v : ∀ i : Fin 32, Pass m p i) :
    RowSums u (matrix p) := by
  have t := sp
  constructor
  · intro i
    have l : (size p i:ℝ)*1000 ≤ 5623 * (S:ℝ) := by exact_mod_cast (v i).1
    rw [size,cast_sum] at l
    simp only [Int.cast_abs] at l
    simp only [matrix,val,abs_div,abs_of_pos sp,←sum_div]
    rw [div_le_div_iff₀ t (by norm_num)]
    exact l
  intro i
  have l : (error m p i:ℝ)*1000000 ≤ 288140*((S:ℝ)*S) := by exact_mod_cast (v i).2
  rw [error,cast_sum] at l
  have y := sum_le_sum (s := univ) (fun k _ => diff_bound h p i k)
  rw [←sum_mul] at y
  apply le_of_mul_le_mul_right _ (mul_pos t t)
  linarith only [l,y]

end SingleWave.Box

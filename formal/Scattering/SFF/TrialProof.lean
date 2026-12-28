import SFF.Trial
import SFF.Deviation
open Set
namespace SingleWave.Box

open Seed
noncomputable section

lemma enclosed {w : B} {x : ℝ} {d : ℤ} (hw : Has w x) (c : envelope d w = true) :
    |x| ≤ val d := by
  simp only [envelope,Bool.and_eq_true,decide_eq_true_eq] at c
  obtain ⟨l,r⟩ := hw.scaled c.1
  have p : -(d:ℝ) ≤ w.lo := by exact_mod_cast c.2.1
  have t : (w.hi:ℝ) ≤ d := by exact_mod_cast c.2.2
  rw [val,le_div_iff₀ sp,←abs_of_pos sp,←abs_mul,abs_le]
  exact ⟨p.trans l,r.trans t⟩

lemma bracketed {w : B} {x : ℝ} {a b : ℤ} (hw : Has w x) (c : bracket a b w = true) :
    (a:ℝ) ≤ x ∧ x ≤ (b:ℝ) := by
  simp only [bracket,Bool.and_eq_true,decide_eq_true_eq] at c
  obtain ⟨l,r⟩ := hw.scaled c.1
  have p : (a:ℝ)*S ≤ w.lo := by exact_mod_cast c.2.1
  have t : (w.hi:ℝ) ≤ b*S := by exact_mod_cast c.2.2
  exact ⟨le_of_mul_le_mul_right (p.trans l) sp,le_of_mul_le_mul_right (r.trans t) sp⟩

lemma val_prod (n : ℤ) : val (n*S) = (n:ℝ) := by
  rw [val,Int.cast_mul,mul_div_cancel_right₀ _ sp.ne']

def center (v : IntSeq) : Window := fun k => val (pointVal v k)

lemma trial_good (v : IntSeq) : good (trial v) (pad (center v)) := by
  intro k _
  change val (pointVal v k) ≤ _ ∧ _ ≤ val (pointVal v k)
  unfold pad
  split
  · exact ⟨le_rfl,le_rfl⟩
  · simp [pointVal,show ¬k<32 by omega,val]

lemma denom_head (u : ℝ) (i : Fin 32) : Has (baseRow i) (divisor u i) := by
  rw [divisor,if_pos i.isLt]
  exact block_sound n0 (unit_good _) _

lemma entry_checked {U : B} {u : ℝ} (g : Has U u) {ph v} (i : Fin 32)
    (pass : rowTest U ph v i = true) :
    |loadRow u (column ph) i| ≤ 10^21 ∧
    |loadRow u (column ph) i - upper u (center v) i| ≤ val (noise i) := by
  simp only [rowTest,Bool.and_eq_true] at pass
  have l := force_ok g ph (i.val+3)
  have a := denom_head u i
  constructor
  · have t := enclosed (l.div a) pass.1
    rw [val_prod] at t
    norm_num at t ⊢
    exact t
  · rw [loadRow,upper,←sub_div]
    exact enclosed ((l.sub (block_sound g (trial_good v) _)).div a) pass.2

lemma enclosed_answer {U : B} {u : ℝ} (g : Has U u) (h : u ∈ parameter) {ph v}
    (tests : all (rowTest U ph v) 32 = true) :
    good (cover v) (readRow (answer (column ph) (column_norm ph) u)) := by
  let y := answer (column ph) (column_norm ph) u
  let z := first y - center v
  have hr (k : Fin 41) : 0 ≤ radii k := of_decide_eq_true (holds radii_ok _ k.isLt)
  have rowcheck (i : Fin 32) := entry_checked g i (holds tests _ i.isLt)
  have tail : ‖y‖ ≤ 10^22 := load_limit h _ (fun i => (rowcheck i).1)
  have t (k : Fin 41) (hk : 32 ≤ k.val) : |z k| ≤ val (radii k) := by
    have a : 32 ≤ k.val → 10^22*S ≤ radii k := of_decide_eq_true (holds radii_tail _ k.isLt)
    have b : val (10^22*S) ≤ val (radii k) := div_le_div_of_nonneg_right
      (show (((10:ℤ)^22*S:ℤ):ℝ) ≤ radii k by exact_mod_cast a hk) sp.le
    rw [val_prod] at b
    norm_num at b tail
    have e : center v k = 0 := by simp [center,pointVal,not_lt_of_ge hk,val]
    simpa [z,e,first] using (read_bound y k).trans (tail.trans b)
  have f (i : Fin 32) : |upper u z i| ≤ val (noise i) := by
    have m : upper u z = upper u (first y) - upper u (center v) :=
      map_sub (topLinear u) _ _
    rw [m,Pi.sub_apply,head_eq h]
    exact (rowcheck i).2
  have p := local_error h hr t f (fun i => dominates _ i.isLt)
  intro k
  rw [cover]
  split
  · intro _
    have l := abs_le.mp (p ⟨k,by omega⟩)
    change -(val (radii k)) ≤ readRow y k - val (pointVal v k) ∧
      readRow y k - val (pointVal v k) ≤ val (radii k) at l
    change val (pointVal v k - radii k) ≤ readRow y k ∧ readRow y k ≤ val (pointVal v k + radii k)
    unfold val at *
    rw [Int.cast_sub,Int.cast_add,sub_div,add_div]
    constructor <;>linarith only [l.1,l.2]
  · exact fun a => False.elim (Bool.false_ne_true a)

theorem entry_intervals {U : B} {u : ℝ} (g : Has U u) (h : u ∈ parameter)
    {ph v a b c d} (tests : Tests U ph v a b c d) :
    let f := response (column ph) (column_norm ph)
    ((a:ℝ) ≤ f 1 u ∧ f 1 u ≤ b) ∧ ((c:ℝ) ≤ f 2 u ∧ f 2 u ≤ d) := by
  have t := enclosed_answer g h tests.1
  exact ⟨bracketed ((block_sound g t _).sub (force_ok g ph _)) tests.2.1,
    bracketed ((block_sound g t _).sub (force_ok g ph _)) tests.2.2⟩

end
end SingleWave.Box

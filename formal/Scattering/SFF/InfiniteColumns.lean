import SFF.ForcingBound
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def loadRow (u : ℝ) (z : ℂ) (n : ℕ) := rhs u z (n+3)/divisor u n

lemma forcing_tail {n : ℕ} (hn : 32 ≤ n) {z : ℂ} (hz : ‖z‖ = 1)
    {u : ℝ} (hu : |u| ≤ 1/10) : |loadRow u z n| ≤ 20000 * wt 70 n := by
  have b : (1:ℝ)/10 ≤ q := by linarith [boundsQ.1]
  have p := pow_le_pow_left₀ (by norm_num) b (n+1)
  have hd := tail_denominator hu hn
  have g := wt_pos (by norm_num : (0:ℝ)<70) n
  rw [loadRow,abs_div,div_le_iff₀ (abs_pos.mpr hd.1)]
  apply (forcing_major hn hz hu).trans
  apply le_trans _ (mul_le_mul_of_nonneg_left
    (show 0.049*(1/10:ℝ)^(n+1) ≤ |divisor u n| by linarith [hd.2])
    (show 0 ≤ 20000*wt 70 n by positivity))
  have t : (70:ℝ)^n * (1/10)^n = 7^n := by rw [←mul_pow];norm_num
  have d := df_pos n
  rw [wt,wt,pow_succ _ n]
  field_simp
  nlinarith [show 0 < (7:ℝ)^n by positivity]

def cap := ∑ i ∈ Finset.range 36, 20000 * wt 70 i

lemma cap_bound (n : ℕ) : 20000 * wt 70 n ≤ cap := by
  have t (k) (h : k ≤ 35) : 20000 * wt 70 k ≤ cap := by
    apply Finset.single_le_sum (f := fun i => 20000 * wt 70 i) _ (Finset.mem_range.mpr
      (show k < 36 by omega))
    exact fun i _ => mul_nonneg (by norm_num) (wt_pos (by norm_num) i).le
  rcases le_total n 35 with h|h
  · exact t _ h
  exact (mul_le_mul_of_nonneg_left (wt_decrease (r := 70) (by norm_num)
    (n := 35) (by norm_num) n h) (by norm_num)).trans (t _ le_rfl)

def actualLoad {u : ℝ} (hu : |u| ≤ 1/10) {z : ℂ} (hz : ‖z‖ = 1) : Rows :=
  pack (loadRow u z) cap (fun i hi => (forcing_tail hi hz hu).trans (cap_bound i))

theorem actual_load {u : ℝ} (hu : |u| ≤ 1/10) {z : ℂ} (hz : ‖z‖ = 1) (n) :
    readRow (actualLoad hu hz) n = rhs u z (n+3)/divisor u n :=
  pack_read (loadRow u z) cap (fun i hi => (forcing_tail hi hz hu).trans (cap_bound i)) n

/-- Every full-system object is now obtained from a finite block test. -/
def HeadTest.columns {u : ℝ} (f : HeadTest u) (hu : |u| ≤ 1/10) : Columns u where
  toShifted := f.shifted hu
  f := actualLoad hu (z := 1) (by simp)
  g := actualLoad hu (z := -Complex.I) (by simp)
  cos_load := actual_load hu (by simp)
  sin_load := actual_load hu (by simp)

theorem inverse_from_head {u : ℝ} (f : HeadTest u) (hu : |u| ≤ 1/10) :
    IsUnit (actual hu) ∧ ‖Ring.inverse (actual hu)‖ ≤ 79/10 :=
  ⟨(f.shifted hu).bounds.unit,(f.shifted hu).bounds.inverse_bound⟩

end SingleWave.Seed

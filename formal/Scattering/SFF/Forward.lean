import SFF.ImagDecay
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

variable {u m : ℝ} {n : ℕ} {v : Seq}

lemma back_term (hu : |u| ≤ 1/10) (hn : 35 ≤ n) (hv : ∀ i, |v i| ≤ m)
    (z : ∀ i, n ≤ i → v i = 0) :
    |wallRow u v (n+3) / divisor u n| ≤ 2000 * wt 70 n * m := by
  have t : 32 ≤ n := by omega
  have h : 0 ≤ m := (abs_nonneg _).trans (hv n)
  have e : |u^2+(1/10)^2| ≤ 0.02 := by
    rw [abs_of_nonneg (by positivity)]
    nlinarith [(abs_le.mp hu).1,(abs_le.mp hu).2]
  have w := wt_pos (by norm_num : (0:ℝ)<70) n
  have p := positive_real t
  have q (j : ℕ) : |Ei (M v) (n+j)| ≤ (100*wt 70 n*(ratio n).re)*(4*m) := by
    rw [Ei,abs_mul]
    exact mul_le_mul (imag_fast hn _ (by omega)) (m_bound hv _ (by omega))
      (abs_nonneg _) (by positivity)
  have q₀ := q 0
  rw [add_zero] at q₀
  have b : |M (Ei (M v)) (n+3)| ≤ 1600*(wt 70 n*m)*(ratio n).re := by
    linarith only [M_bound (Ei (M v)) n,q₀,q 2,q 4,q 6]
  have e₀ : wallRow u v (n+3) = (u^2+(1/10)^2)*beta*M (Ei (M v)) (n+3) := by
    simp [wallRow,Er,Ei,band_row,z n le_rfl,z _ (by omega : n ≤ n+2),z _ (by omega : n ≤ n+3),
      z _ (by omega : n ≤ n+4),z _ (by omega : n ≤ n+6)]
  have d := diag_beta hu t
  have bp := beta_pos
  rw [e₀,abs_div,div_le_iff₀ (abs_pos.mpr (divisor_nonzero hu n)),mul_assoc _ beta,abs_mul]
  apply (mul_le_mul e (beta_term b) (abs_nonneg _) (by norm_num)).trans
  have s : 0 ≤ wt 70 n*m := mul_nonneg w.le h
  have lt := mul_le_mul_of_nonneg_right ((neg_le_abs (divisor u n))) s
  linarith only [lt,mul_le_mul_of_nonneg_right d s,mul_nonneg (mul_pos bp p).le s]

def peak (v : Seq) (n : ℕ) := (Finset.range 10).sup' (by simp) (fun j => |v (n+j)|)

lemma peak_get (v : Seq) (n j : ℕ) (hj : j < 10) : |v (n+j)| ≤ peak v n :=
  Finset.le_sup' (f := fun j => |v (n+j)|) (Finset.mem_range.mpr hj)

lemma peak_ge (v : Seq) (n : ℕ) : |v n| ≤ peak v n := by simpa using peak_get v n 0 (by norm_num)

lemma peak_eq (v : Seq) (n : ℕ) : ∃ j < 10, peak v n = |v (n+j)| := by
  obtain ⟨j,h,e⟩ := Finset.exists_mem_eq_sup' (show (Finset.range 10).Nonempty by simp) (fun j => |v (n+j)|)
  exact ⟨j,Finset.mem_range.mp h,e⟩

def shiftedRow (u : ℝ) (v : Seq) (n : ℕ) := wallRow u v (n+3) / divisor u n

theorem forward (hu : |u| ≤ 1/10) (hn : 35 ≤ n) (hv : ∀ i, |v i| ≤ m) :
    |shiftedRow u v n - v n| ≤ 0.04*peak v n + 2000*wt 70 n*m := by
  let past (k : ℕ) := if k < n then v k else 0
  let now (k : ℕ) := if n ≤ k ∧ k ≤ n+9 then v k else 0
  have h : |wallRow u past (n+3) / divisor u n| ≤ 2000*wt 70 n*m := by
    apply back_term hu hn _ (fun i hi => if_neg hi.not_gt)
    intro i
    split
    · exact hv i
    simpa using (abs_nonneg _).trans (hv i)
  have a : ∀ k, |now k| ≤ peak v n := by
    intro k
    unfold now
    split
    · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (show n ≤ k by omega)
      exact peak_get v n j (by omega)
    · simpa using (abs_nonneg _).trans (peak_ge v n)
  have b := shifted_bound (n := n) (by omega) hu a
  rw [show now n = v n by simp [now]] at b
  have t : wallRow u v (n+3) = wallRow u (mix 1 1 now past) (n+3) := by
    apply wall_agree
    intro i hi
    by_cases hi' : i < n
    · simp [mix,now,past,hi',not_le_of_gt hi']
    · simp [mix,now,past,hi',le_of_not_gt hi',show i ≤ n+9 by omega]
  rw [shiftedRow,t,wall_mix]
  simp only [mix,one_mul,add_div,add_sub_right_comm _ _ (v n)]
  exact (abs_add_le ..).trans (add_le_add b h)
end SingleWave.Seed

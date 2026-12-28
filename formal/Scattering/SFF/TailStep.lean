import SFF.Transfer
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

lemma principal_step {n : ℕ} (hn : 32 ≤ n) :
    0.097 * principal n ≤ principal (n+1) ∧ principal (n+1) ≤ 0.1042 * principal n := by
  obtain ⟨ap,al,_,ad,au⟩ := inner_region.propagate n (by omega)
  obtain ⟨bp,bl,_,bd,bu⟩ := outer_region.propagate n (by omega)
  have ax : 0 < ir a (n+1) := by linarith
  have bx : 0 < ir b (n+1) := by linarith
  have lo : 0.097 * (ir b n/ir a n) ≤ (ir b (n+1)/ir a (n+1))*q := by
    have p : 0.97 * (ir b n/ir a n) ≤ ir b (n+1)/ir a (n+1) := by
      rw [←mul_div_assoc,div_le_div_iff₀ ap ax]
      exact mul_le_mul bd au ax.le (by linarith)
    have le := mul_le_mul p boundsQ.1.le (by norm_num) (by positivity)
    linarith [show 0 < ir b n/ir a n by positivity]
  have hi : (ir b (n+1)/ir a (n+1))*q ≤ 0.1042 * (ir b n/ir a n) := by
    have p : ir b (n+1)/ir a (n+1) ≤ ir b n/(0.97*ir a n) := by
      rw [div_le_div_iff₀ ax (by positivity)]
      exact mul_le_mul bu ad (by positivity) bp.le
    have le := mul_le_mul p boundsQ.2.le (by linarith [boundsQ.1]) (by positivity)
    apply le.trans
    field_simp
    norm_num
  unfold principal
  rw [pow_succ _ (n+1),mul_comm (q^(n+1)),←mul_assoc,←mul_assoc,←mul_assoc]
  have q0 : 0 ≤ q := by linarith [boundsQ.1]
  exact ⟨mul_le_mul_of_nonneg_right lo (by positivity),mul_le_mul_of_nonneg_right hi (by positivity)⟩

theorem transfer_step {n : ℕ} (hn : 32 ≤ n) :
    0.096 ≤ (ratio (n+1)).re / (ratio n).re ∧
    (ratio (n+1)).re / (ratio n).re ≤ 0.105 := by
  rw [le_div_iff₀ (positive_real hn),div_le_iff₀ (positive_real hn)]
  obtain ⟨p,s,_⟩ := compare_real hn
  obtain ⟨p',s',_⟩ := compare_real (show 32 ≤ n+1 by omega)
  obtain ⟨l,u⟩ := principal_step hn
  constructor <;> linarith [principal_pos hn]

theorem re_upper {n : ℕ} (hn : 32 ≤ n) (k : ℕ) :
    (ratio (n+k)).re ≤ 0.105^k * (ratio n).re := by
  induction k with
  | zero => simp
  | succ k h =>
    have m : 32 ≤ n+k := by omega
    have j := (div_le_iff₀ (positive_real m)).mp (transfer_step m).2
    rw [pow_succ,←Nat.add_assoc]
    linarith

/-- The radial tail from the actual functions, with no input certificates. -/
theorem transfer_tail (n : ℕ) (hn : 32 ≤ n) :
    0.096 ≤ (ratio (n+1)).re / (ratio n).re ∧
    (ratio (n+1)).re / (ratio n).re ≤ 0.105 ∧
    0.2*q^(n+1) ≤ (ratio n).re ∧ ‖ratio n‖ ≤ 6*q^(n+1) ∧
    |(ratio n).im| / (ratio n).re < 1/10^18 := by
  obtain ⟨l,r⟩ := transfer_step hn
  obtain ⟨t,u⟩ := transfer_size hn
  refine ⟨l,r,t,u,?_⟩
  have e := (compare_real hn).2.2
  rw [div_lt_iff₀ (positive_real hn)]
  linarith [positive_real hn]

end SingleWave.Seed

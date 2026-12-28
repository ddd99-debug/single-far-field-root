import SFF.Propagation
open Set
namespace SingleWave.Box

open Seed Finset
noncomputable section

/-- A maximum principle with different tolerances for different modes. -/
theorem local_error {u : ℝ} (h : u ∈ parameter) {r e : IntSeq}
    (hr : ∀ k : Fin 41, 0 ≤ r k) {z : Window}
    (ht : ∀ k : Fin 41, 32 ≤ k.val → |z k| ≤ val (r k))
    (hg : ∀ j : Fin 32, |upper u z j| ≤ val (e j))
    (yes : ∀ i : Fin 32, Dominates r e i) :
    ∀ k : Fin 41, |z k| ≤ val (r k) := by
  let s (k : Fin 41) := |z k| - val (r k)
  obtain ⟨k,_,hk⟩ := exists_max_image (univ : Finset (Fin 41)) s univ_nonempty
  suffices a : s k ≤ 0 from fun j => sub_nonpos.mp ((hk j (mem_univ _)).trans a)
  by_cases hz : 32 ≤ k.val
  · exact sub_nonpos.mpr (ht k hz)
  by_contra! bad
  let i : Fin 32 := ⟨k.val,by omega⟩
  have valk : (⟨i.val,by omega⟩ : Fin 41) = k := rfl
  have mx (j : Fin 41) : |z j| ≤ val (r j) + s k := by
    linarith only [show |z j| - val (r j) ≤ s k from hk j (mem_univ _)]
  have q := residual_eval u P i z
  rw [valk] at q
  have d := abs_sum_le_sum_abs (fun j => residualEntry u P i j*z j) univ
  have c := sum_le_sum (s := univ) (fun j _ =>
    mul_le_mul_of_nonneg_left (mx j) (abs_nonneg (residualEntry u P i j)))
  simp only [abs_mul] at d
  rw [←q] at d
  simp only [mul_add,sum_add_distrib,←sum_mul] at c
  have p := prop_total h hr hg i (yes i)
  have t : ∑ j, |residualEntry u P i j| ≤ 288140/1000000 := (exact_sums h).error i
  have sm := mul_le_mul_of_nonneg_right t bad.le
  have l : |z k| ≤ |z k-asCore P (upper u z) i| + |asCore P (upper u z) i| :=
    by simpa using abs_add_le (z k-asCore P (upper u z) i) (asCore P (upper u z) i)
  have e₁ : val (r i) = val (r k) := rfl
  rw [e₁] at p
  have e₂ : s k = |z k| - val (r k) := rfl
  linarith only [d,c,p,sm,l,e₂,bad]

lemma loose_tail (n : ℕ) (hn : 32 ≤ n) : 20000 * wt 70 n ≤ 10^21 := by
  by_cases h : n ≤ 35
  · interval_cases n <;> norm_num [wt,df]
  apply (mul_le_mul_of_nonneg_left (wt_decrease (r := 70) (by norm_num)
    (n := 35) (by norm_num) n (by omega)) (by norm_num : (0:ℝ) ≤ 20000)).trans
  norm_num [wt,df]

lemma load_limit {u : ℝ} (h : u ∈ parameter) {z : ℂ} (hz : ‖z‖ = 1)
    (head : ∀ n : Fin 32, |loadRow u z n| ≤ 10^21) : ‖answer z hz u‖ ≤ 10^22 := by
  rw [answer,fullOp_eq u (small_u h),fullLoad_eq hz u (small_u h)]
  have b : ‖actualLoad (small_u h) hz‖ ≤ 10^21 := by
    apply row_norm_le (by norm_num)
    intro n
    rw [actual_load]
    by_cases t : n < 32
    · exact head ⟨n,t⟩
    exact (forcing_tail (by omega) hz (small_u h)).trans (loose_tail n (by omega))
  apply (ContinuousLinearMap.le_opNorm ..).trans
  exact (mul_le_mul (actual_inverse h).2 b (norm_nonneg _) (by norm_num)).trans (by norm_num)

lemma head_eq {u : ℝ} (h : u ∈ parameter) {z : ℂ} (hz : ‖z‖ = 1) (i : Fin 32) :
    upper u (first (answer z hz u)) i = loadRow u z i := by
  rw [upper_eq,← actual_read (small_u h),answer,fullOp_eq u (small_u h),
    fullLoad_eq hz u (small_u h)]
  have v := DFunLike.congr_fun (Ring.mul_inverse_cancel _ (actual_inverse h).1)
    (actualLoad (small_u h) hz)
  change actual (small_u h) (Ring.inverse (actual (small_u h)) (actualLoad (small_u h) hz)) =
    actualLoad (small_u h) hz at v
  rw [v,actual_load]
  rfl
end
end SingleWave.Box

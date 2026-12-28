import SFF.Preconditioner
open Set
namespace SingleWave.Box

open Seed

lemma protected_rows {u : ℝ} (hu : u ∈ parameter) : Covers tab u := by
  intro i k
  have e : component i k = tab i k := of_decide_eq_true (holds (tab_ok i.val i.isLt) k k.isLt)
  refine ⟨?_,holds (holds tab_valid i i.isLt) k k.isLt⟩
  rw [←e]
  exact component_sound hu i k

theorem exact_sums {u : ℝ} (hu : u ∈ parameter) : RowSums u (matrix preInt) :=
  certificate (protected_rows hu) (fun i => passed i i.isLt)

end SingleWave.Box

noncomputable section
namespace SingleWave.Seed

lemma small_u {u : ℝ} (h : u ∈ parameter) : |u| ≤ 1/10 := by
  rw [abs_le]
  constructor <;>linarith [h.1,h.2]

/-- The actual inverse estimate on every u in the closed parameter interval.
    All finite data and all infinite rows have been included. -/
theorem actual_inverse {u : ℝ} (hu : u ∈ parameter) :
    IsUnit (actual (small_u hu)) ∧ ‖Ring.inverse (actual (small_u hu))‖ ≤ 79/10 :=
  full_inverse (Box.exact_sums hu) (small_u hu)

def checkedColumns (u : ℝ) (hu : u ∈ parameter) : Columns u :=
  (Box.exact_sums hu).columns (small_u hu)

theorem actual_series {u : ℝ} (hu : u ∈ parameter) :
    HasSum (fun j : ℕ =>
      (1-pre (asCore (Box.matrix Box.preInt)) * actual (small_u hu))^j * pre (asCore (Box.matrix Box.preInt)))
      (Ring.inverse (actual (small_u hu))) :=
  (checkedColumns u hu).bounds.series

end SingleWave.Seed

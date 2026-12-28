import SFF.RadialTable
open Set
namespace SingleWave.Box

def A₁ := useTable ai (i ra)
def A₂ := useTable aj (j ra)
def B₁ := useTable bi (i rb)
def B₂ := useTable bj (j rb)
def denom (n : ℕ) := A₂ n * A₂ n + A₁ n * A₁ n
def realPart (n : ℕ) := (A₂ n * B₂ n + A₁ n * B₁ n) / denom n * power rq (n+1)
def imagPart (n : ℕ) := (A₁ n * B₂ n - A₂ n * B₁ n) / denom n * power rq (n+1)

theorem fast_ok (n : ℕ) :
    Has (realPart n) (Seed.ratio n).re ∧ Has (imagPart n) (Seed.ratio n).im := by
  unfold realPart imagPart denom A₁ A₂ B₁ B₂ i j
  rw [table_eq ai_cert,table_eq aj_cert,table_eq bi_cert,table_eq bj_cert]
  exact ratio_box n

abbrev Equal41 (u v : ℕ → B) := all (fun n => decide (u n = v n)) 41 = true

theorem use_eq {u v : ℕ → B} (h : Equal41 u v) : useTable u v = v := by
  funext n
  unfold useTable
  split
  · exact of_decide_eq_true (holds h n ‹_›)
  · rfl

end SingleWave.Box

import SFF.BoxRadial
open Set
namespace SingleWave.Box

deriving instance DecidableEq for B

def all (f : ℕ → Bool) : ℕ → Bool
  | 0 => true
  | n+1 => all f n && f n

lemma holds {f : ℕ → Bool} {N : ℕ} (h : all f N = true) (n) (hn : n < N) :
    f n = true := by
  induction N with
  | zero => omega
  | succ N ih =>
    rw [all,Bool.and_eq_true] at h
    by_cases e : n = N
    · exact e.symm ▸ h.2
    exact ih h.1 (by omega)

def step (x : B) (v : ℕ → B) (n : ℕ) :=
  v (n+1) - x*x*v n/((2*lit n+1)*(2*lit n+3))

abbrev Checked (x t u : B) (v : ℕ → B) : Prop :=
  v 0 = t ∧ v 1 = u ∧ all (fun n => decide (v (n+2) = step x v n)) 39 = true

def useTable (v slow : ℕ → B) (n : ℕ) := if n < 41 then v n else slow n

theorem table_eq {x t u : B} {v : ℕ → B} (h : Checked x t u v) :
    useTable v (rr x t u) = rr x t u := by
  have hv (n) (hn : n < 41) : v n = rr x t u n := by
    induction n using Nat.twoStepInduction with
    | zero => exact h.1
    | one => exact h.2.1
    | more n a b =>
      have e : v (n+2) = step x v n := of_decide_eq_true (holds h.2.2 n (by omega))
      rw [e,step,a (by omega),b (by omega)]
      rfl
  funext n
  exact if h : n < 41 then (if_pos h).trans (hv n h) else if_neg h

end SingleWave.Box

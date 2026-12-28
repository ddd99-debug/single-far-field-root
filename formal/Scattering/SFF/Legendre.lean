import SFF.Controls

/-! Exact multiplication by P₃ in the unnormalized Legendre basis. -/
noncomputable section
namespace SingleWave.Seed

def leg : ℕ → ℝ → ℝ
  | 0, _ => 1
  | 1, x => x
  | n+2, x => ((2*(n:ℝ)+3)*x*leg (n+1) x - ((n:ℝ)+1)*leg n x) / ((n:ℝ)+2)

lemma leg_one (n : ℕ) : leg n 1 = 1 := by
  induction n using Nat.twoStepInduction with
  | zero => rfl
  | one => rfl
  | more n ih jh =>
    rw [leg,jh,ih]
    field_simp
    ring

lemma low_modes (x : ℝ) :
    leg 1 x = Legendre12 1 x ∧ leg 2 x = Legendre12 2 x ∧ leg 3 x = P₃ x := by
  norm_num [leg,Legendre12,P₃]
  constructor <;> ring

def up3 (l : ℝ) := 5*(l+1)*(l+2)*(l+3)/(2*(2*l+1)*(2*l+3)*(2*l+5))
def up1 (l : ℝ) := 3*l*(l+1)*(l+2)/(2*(2*l-1)*(2*l+1)*(2*l+5))
def dn1 (l : ℝ) := 3*(l-1)*l*(l+1)/(2*(2*l-3)*(2*l+1)*(2*l+3))
def dn3 (l : ℝ) := 5*l*(l-1)*(l-2)/(2*(2*l-3)*(2*l-1)*(2*l+1))

lemma leg_step (x : ℝ) (n : ℕ) :
    x * leg (n+1) x = ((n:ℝ)+2)/(2*n+3) * leg (n+2) x +
      ((n:ℝ)+1)/(2*n+3) * leg n x := by
  rw [leg]
  field_simp
  ring

private lemma distribute (x a b r s : ℝ) :
    x * (a*r + b*s) = a*(x*r) + b*(x*s) := by ring

set_option maxHeartbeats 1600000 in
theorem product_column (x : ℝ) (n : ℕ) :
    P₃ x * leg n x = up3 n * leg (n+3) x + up1 n * leg (n+1) x +
      dn1 n * leg (n-1) x + dn3 n * leg (n-3) x := by
  match n with
  | 0 | 1 | 2 =>
    norm_num [P₃,leg,up3,up1,dn1,dn3]
    ring
  | m+3 =>
    rw [show P₃ x * leg (m+3) x =
      (5*(x*(x*(x*leg (m+3) x)))-3*(x*leg (m+3) x))/2 by unfold P₃; ring]
    rw [leg_step x (m+2)]
    rw [distribute x,leg_step x (m+3),leg_step x (m+1)]
    rw [distribute x,distribute x,distribute x,leg_step x (m+4),leg_step x (m+2),leg_step x m]
    rw [show m+3-1=m+2 by omega, show m+3-3=m by omega]
    unfold up3 up1 dn1 dn3
    push_cast
    ring_nf
    field_simp
    ring

theorem column_sum (n : ℕ) :
    up3 n + up1 n + dn1 n + dn3 n = 1 := by
  have h := product_column 1 n
  simp only [leg_one,mul_one] at h
  rw [← h]
  norm_num [P₃]

theorem lower_lead (n : ℕ) : 5/16 ≤ up3 n := by
  unfold up3
  field_simp
  have a : (0:ℝ) ≤ n := by positivity
  nlinarith [sq_nonneg (n:ℝ)]

theorem column_nonnegative (n : ℕ) :
    0 ≤ up3 n ∧ 0 ≤ up1 n ∧ 0 ≤ dn1 n ∧ 0 ≤ dn3 n := by
  by_cases h : n ≤ 2
  · interval_cases n <;> norm_num [up3,up1,dn1,dn3]
  have hn : (3:ℝ) ≤ n := by exact_mod_cast (show 3 ≤ n by omega)
  have e₁ : 0 < 2*(n:ℝ)-1 := by linarith
  have e₂ : 0 < 2*(n:ℝ)-3 := by linarith
  have e₃ : 0 < (n:ℝ)-1 := by linarith
  have e₄ : 0 < (n:ℝ)-2 := by linarith
  unfold up3 up1 dn1 dn3
  exact ⟨by positivity,by positivity,by positivity,by positivity⟩

end SingleWave.Seed

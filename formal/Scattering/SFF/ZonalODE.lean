import SFF.AngularRecovery
noncomputable section
open Set Filter Topology MeasureTheory
namespace SingleWave.Zonal
open Seed

def slope : ℕ → ℝ → ℝ
  | 0, _ => 0
  | n+1, x => x*slope n x + ((n:ℝ)+1)*leg n x

set_option maxHeartbeats 1000000 in
lemma differentiate (x : ℝ) (n : ℕ) :
    HasDerivAt (leg n) (slope n x) x ∧
    HasDerivAt (leg (n+1)) (slope (n+1) x) x ∧
    x*slope (n+1) x - slope n x = ((n:ℝ)+1)*leg (n+1) x := by
  induction n with
  | zero =>
    refine ⟨hasDerivAt_const x _,?_,?_⟩
    · simpa [slope,leg] using hasDerivAt_id' x
    · simp [slope,leg]
  | succ n h =>
    obtain ⟨a,b,e⟩ := h
    refine ⟨b,?_,?_⟩
    · have d := (((hasDerivAt_id' x).const_mul (2*(n:ℝ)+3) |>.mul b).sub
        (a.const_mul ((n:ℝ)+1))).div_const ((n:ℝ)+2)
      convert! d using 1
      · rw [slope]
        push_cast
        field_simp
        linear_combination -((n:ℝ)+1)*e
    · rw [slope,leg]
      have u : slope (n+1) x = x*slope n x + ((n:ℝ)+1)*leg n x := by rw [slope]
      push_cast
      field_simp
      linear_combination ((n:ℝ)+2)*x*e - ((n:ℝ)+2)*u

def flux (n : ℕ) (x : ℝ) := ((n:ℝ)+1)*(x*leg n x - leg (n+1) x)
def ev (n : ℕ) : ℝ := n*((n:ℝ)+1)

lemma weight (n : ℕ) (x : ℝ) : flux n x = (1-x^2)*slope n x := by
  have e := (differentiate x n).2.2
  rw [slope] at e
  unfold flux
  linear_combination e

lemma flux_deriv (n : ℕ) (x : ℝ) : HasDerivAt (flux n) (-ev n * leg n x) x := by
  obtain ⟨a,b,_⟩ := differentiate x n
  convert! ((((hasDerivAt_id' x).mul a).sub b).const_mul ((n:ℝ)+1)) using 1
  rw [slope,ev]
  ring

def pair (n m : ℕ) := ∫ x in Icc (-1:ℝ) 1, leg n x * leg m x

lemma ortho {n m : ℕ} (ne : n ≠ m) : pair n m = 0 := by
  let F (x : ℝ) := leg n x * flux m x - flux n x * leg m x
  have d (x : ℝ) : HasDerivAt F ((ev n - ev m)*(leg n x * leg m x)) x := by
    convert! (((differentiate x n).1.mul (flux_deriv m x)).sub
      ((flux_deriv n x).mul (differentiate x m).1)) using 1
    rw [weight,weight]
    ring
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := F) (a := -1) (b := 1) (f' := fun x => (ev n - ev m)*(leg n x * leg m x))
    (fun x _ => d x) ((continuous_const.mul ((leg_cont n).mul (leg_cont m))).intervalIntegrable _ _)
  rw [intervalIntegral.integral_of_le (by norm_num),← integral_Icc_eq_integral_Ioc,
    integral_const_mul] at h
  have nz : ev n - ev m ≠ 0 := by
    have w : (n:ℝ) ≠ m := by exact_mod_cast ne
    rw [show ev n - ev m = ((n:ℝ)-m)*(n+m+1:ℝ) by unfold ev;ring]
    exact mul_ne_zero (sub_ne_zero.mpr w) (by positivity)
  exact (mul_eq_zero.mp (show (ev n - ev m)*pair n m = 0 by
    rw [pair,h];norm_num [F,weight])).resolve_left nz

end SingleWave.Zonal

import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr

/-! The exact radii used for the double resonance. These bounds are proved
    from mathlib's bounds for π, without reading a floating-point certificate. -/
noncomputable section
open Real
namespace SingleWave.Seed

def T : ℝ := (-15 + √(160 * π^2 - 375)) / 4
def a : ℝ := -π + √(π^2 + T)
def b : ℝ := a + 2*π
def q : ℝ := a/b
def alpha : ℝ := -(a*b)⁻¹
def gamma : ℝ := -(a^2)⁻¹
def A (r : ℝ) := 15 - 6*r^2
def B (r : ℝ) := r^3 - 15*r
def E : ℝ := q^4 * (A b / A a)
def beta : ℝ := -(b^2 * E)⁻¹

lemma pi_bounds : 3.141592^2 < π^2 ∧ π^2 < 3.141593^2 := by
  constructor <;> gcongr
  all_goals first | exact pi_gt_d6 | exact pi_lt_d6

lemma disc : 0 < 160 * π^2 - 375 := by linarith [pi_bounds.1]

lemma boundsT : 4.9251 < T ∧ T < 4.9252 := by
  have h := Real.sq_sqrt disc.le
  have l := Real.sqrt_nonneg (160 * π^2 - 375)
  unfold T
  constructor
  · nlinarith [pi_bounds.1]
  · nlinarith [pi_bounds.2]

lemma quadratic : 2*T^2 + 15*T + 75 - 20*π^2 = 0 := by
  unfold T
  nlinarith [Real.sq_sqrt disc.le]

lemma sqrt_sq : (√(π^2 + T))^2 = π^2 + T :=
  Real.sq_sqrt (by linarith [sq_nonneg π, boundsT.1])

lemma product : a*b = T := by
  unfold b a
  nlinarith [sqrt_sq]

lemma boundsA : 0.7047 < a ∧ a < 0.7049 := by
  have h := sqrt_sq
  have l := Real.sqrt_nonneg (π^2 + T)
  have h₁ : 3.8463 < √(π^2 + T) := by nlinarith [pi_bounds.1,boundsT.1]
  have h₂ : √(π^2 + T) < 3.84649 := by nlinarith [pi_bounds.2,boundsT.2]
  unfold a
  constructor <;> linarith [pi_lt_d6,pi_gt_d6]

lemma boundsB : 6.987 < b ∧ b < 6.989 := by
  unfold b
  constructor <;> linarith [boundsA.1,boundsA.2,pi_lt_d6,pi_gt_d6]

lemma a_pos : 0 < a := by linarith [boundsA.1]
lemma b_pos : 0 < b := by linarith [boundsB.1]
lemma ordered : a < b := by unfold b; linarith [pi_pos]

lemma boundsQ : 0.1008 < q ∧ q < 0.101 := by
  rw [q, lt_div_iff₀ b_pos, div_lt_iff₀ b_pos]
  constructor <;> linarith [boundsA.1,boundsA.2,boundsB.1,boundsB.2]

lemma boundsAlpha : -0.21 < alpha ∧ alpha < -0.20 := by
  have hp : 0 < T := by linarith [boundsT.1]
  rw [alpha, product, ← one_div, neg_lt_neg_iff, neg_lt_neg_iff,
    div_lt_iff₀ hp, lt_div_iff₀ hp]
  constructor <;> linarith [boundsT.1,boundsT.2]

lemma boundsGamma : gamma < -2 := by
  rw [gamma, neg_lt_neg_iff, ← one_div, lt_div_iff₀ (sq_pos_of_pos a_pos)]
  nlinarith [a_pos,boundsA.2]

lemma A_inner : 12 < A a ∧ A a < 12.1 := by
  unfold A
  constructor <;> nlinarith [a_pos,boundsA.1,boundsA.2]

lemma A_outer : 277 < -A b ∧ -A b < 279 := by
  unfold A
  constructor <;> nlinarith [b_pos,boundsB.1,boundsB.2]

lemma A_pos : 0 < A a := by linarith [A_inner.1]

lemma boundsE : 0.0023 < -E ∧ -E < 0.0025 := by
  have hp : 0 < -A b := by linarith [A_outer.1]
  have hq : 0 < q := by linarith [boundsQ.1]
  have ha := A_pos
  rw [E, ← mul_neg, ← neg_div]
  constructor
  · calc
      _ < (0.1008:ℝ)^4 * (277 / 12.1) := by norm_num
      _ ≤ _ := by gcongr <;> linarith [boundsQ.1,A_outer.1,A_inner.2]
  · calc
      _ ≤ (0.101:ℝ)^4 * (279 / 12) := by gcongr <;> linarith [boundsQ.2,A_outer.2,A_inner.1]
      _ < _ := by norm_num

lemma boundsBeta : 8 < beta ∧ beta < 9 := by
  have he : 0 < -E := by linarith [boundsE.1]
  have h := b_pos
  have hp : 0 < b^2 * (-E) := by positivity
  rw [beta, ← inv_neg, ← mul_neg, ← one_div, lt_div_iff₀ hp, div_lt_iff₀ hp]
  constructor
  · calc
      _ ≤ 8 * ((6.989:ℝ)^2 * 0.0025) := by gcongr <;> linarith [boundsB.2,boundsE.2]
      _ < _ := by norm_num
  · calc
      _ < 9 * ((6.987:ℝ)^2 * 0.0023) := by norm_num
      _ ≤ _ := by gcongr <;> linarith [boundsB.1,boundsE.1]

lemma cross : A b * B a = B b * A a := by
  have h : a^2 + b^2 = 2*T + 4*π^2 := by
    rw [← product]
    unfold b
    ring
  have e : 15*(a^2 + b^2) - 75*(a*b) - 225 - 6*(a*b)^2 = 0 := by
    rw [h,product]
    linarith [quadratic]
  apply sub_eq_zero.mp
  calc
    _ = (a-b) * (15*(a^2 + b^2) - 75*(a*b) - 225 - 6*(a*b)^2) := by unfold A B; ring
    _ = _ := by rw [e, mul_zero]

end SingleWave.Seed

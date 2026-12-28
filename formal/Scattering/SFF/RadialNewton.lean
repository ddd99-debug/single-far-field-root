import SFF.DoubleSphere
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central

def component (y : Space) (θ : Direction) := inner ℝ θ.val y
def discriminant (s : ℝ) (y : Space) (θ : Direction) :=
  s^2 - ‖y‖^2 + component y θ ^ 2
def radius (s : ℝ) (y : Space) (θ : Direction) :=
  component y θ + Real.sqrt (discriminant s y θ)

def solveRadius (s D : ℝ) : ℕ → ℝ
  | 0 => s
  | n+1 => (solveRadius s D n + D / solveRadius s D n)/2

def stepRadius (s : ℝ) (y : Space) (θ : Direction) (n : ℕ) :=
  component y θ + solveRadius s (discriminant s y θ) n

variable {y : Space} {s : ℝ}

lemma component_bound (y : Space) (θ : Direction) : |component y θ| ≤ ‖y‖ := by
  simpa [component,θ.property] using abs_real_inner_le_norm θ.val y

lemma limits (h : ‖y‖ < s/2) (θ : Direction) :
    s/2 < Real.sqrt (discriminant s y θ) ∧ Real.sqrt (discriminant s y θ) ≤ s := by
  have p := norm_nonneg y
  have hs : 0 < s := by linarith
  have k := component_bound y θ
  have b : component y θ ^2 ≤ ‖y‖^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) k 2
  have q : (s/2)^2 < discriminant s y θ := by
    unfold discriminant
    nlinarith [sq_nonneg (component y θ)]
  have j := Real.sq_sqrt (le_trans (sq_nonneg _) q.le)
  have u : discriminant s y θ ≤ s^2 := by unfold discriminant;linarith
  constructor <;> nlinarith [Real.sqrt_nonneg (discriminant s y θ)]

lemma error_square {D : ℝ} (p : 0 < D) (n : ℕ) (hq : 0 < solveRadius s D n) :
    solveRadius s D (n+1) - Real.sqrt D =
      (solveRadius s D n - Real.sqrt D)^2 / (2*solveRadius s D n) := by
  rw [solveRadius]
  field_simp
  nlinarith [Real.sq_sqrt p.le]

theorem radius_estimate (h : ‖y‖ < s/2) (θ : Direction) (n : ℕ) :
    0 ≤ stepRadius s y θ n - radius s y θ ∧
    stepRadius s y θ n - radius s y θ ≤ s*(1/2:ℝ)^(2^n) := by
  have hs : 0 < s := by linarith [norm_nonneg y]
  let D := discriminant s y θ
  have b : s/2 < Real.sqrt D ∧ Real.sqrt D ≤ s := limits h θ
  have p : 0 < D := Real.sqrt_pos.mp (by linarith)
  simp only [stepRadius,radius,add_sub_add_left_eq_sub]
  change 0 ≤ solveRadius s D n - Real.sqrt D ∧ _ ≤ _
  induction n with
  | zero =>
    simp only [solveRadius,pow_zero,pow_one]
    constructor <;> linarith
  | succ n ih =>
    have hn : 0 < solveRadius s D n := by linarith [ih.1,b.1]
    rw [error_square p n hn,pow_succ (2:ℕ),pow_mul]
    refine ⟨by positivity,(div_le_iff₀ (by positivity : 0 < 2*solveRadius s D n)).mpr ?_⟩
    apply (pow_le_pow_left₀ ih.1 ih.2 2).trans
    rw [mul_pow]
    have j : s ≤ 2*solveRadius s D n := by linarith [ih.1,b.1]
    apply le_trans _ (mul_le_mul_of_nonneg_left j (by positivity))
    exact le_of_eq (by ring)

end Central
end SingleWave.Physics

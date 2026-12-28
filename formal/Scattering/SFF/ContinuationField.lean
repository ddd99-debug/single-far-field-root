import SFF.Solid
noncomputable section
open Set Filter Topology
open scoped Nat
namespace SingleWave.Seed

def modeTerm (L : ℝ) (v : Modes) (t q : ℂ) (i : ℕ) :=
  v i * (entireMode i t q / (L:ℂ)^i)
def localField (L : ℝ) (v : Modes) (t q : ℂ) := ∑' i, modeTerm L v t q i

theorem agrees (L : ℝ) (v : Modes) (x : Space) :
    localField L v ((inner ℝ axis.val x:ℝ):ℂ) ((‖x‖:ℂ)^2) = evaluate L v x := by
  apply tsum_congr
  intro i
  rw [modeTerm,mode_real,term]
  push_cast
  rfl

variable {L M : ℝ} (hL : 0 < L) (hl : 3*M ≤ L)

lemma term_estimate (v : Modes) {t q : ℂ} (ht : ‖t‖ ≤ M) (hq : ‖q‖ ≤ M^2)
    (hL : 0 < L) (hl : 3*M ≤ L) (i : ℕ) :
    ‖modeTerm L v t q i‖ ≤ ‖v i‖ * Real.exp (M^2/6) := by
  rw [modeTerm,norm_mul,norm_div,norm_pow,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hL]
  apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
  rw [div_le_iff₀ (pow_pos hL i),mul_comm]
  exact (mode_bound ht hq i).trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (mul_nonneg (by norm_num) ((norm_nonneg _).trans ht)) hl i)
    (Real.exp_pos _).le)

include hL hl in
theorem ball_estimate (v : Modes) {t q : ℂ} (ht : ‖t‖ ≤ M) (hq : ‖q‖ ≤ M^2) :
    Summable (modeTerm L v t q) ∧
    ‖localField L v t q‖ ≤ ‖v‖ * Real.exp (M^2/6) := by
  have p := term_estimate v ht hq hL hl
  have b := (mode_sum v).mul_right (Real.exp (M^2/6))
  have a := b.of_norm_bounded p
  refine ⟨a,?_⟩
  rw [norm_one,←tsum_mul_right]
  exact (norm_tsum_le_tsum_norm a.norm).trans (a.norm.tsum_le_tsum p b)

lemma solid_diff {t q : ℂ → ℂ} {U : Set ℂ} (a : DifferentiableOn ℂ t U)
    (b : DifferentiableOn ℂ q U) (i : ℕ) :
    DifferentiableOn ℂ (fun z => solid i (t z) (q z)) U := by
  induction i using Nat.twoStepInduction with
  | zero => exact differentiableOn_const _
  | one => exact a
  | more n h j =>
    simp only [solid]
    exact (((differentiableOn_const _).mul a).mul j).sub (((differentiableOn_const _).mul b).mul h)

include hL hl in
/-- Holomorphic along every holomorphic curve in the indicated region.
    The same normal convergence estimate applies to all such curves. -/
theorem curve (v : Modes) {t q : ℂ → ℂ} {U : Set ℂ} (hu : IsOpen U)
    (a : DifferentiableOn ℂ t U) (b : DifferentiableOn ℂ q U)
    (ht : ∀ z ∈ U, ‖t z‖ ≤ M) (hq : ∀ z ∈ U, ‖q z‖ ≤ M^2) :
    DifferentiableOn ℂ (fun z => localField L v (t z) (q z)) U := by
  refine Complex.differentiableOn_tsum_of_summable_norm
    (F := fun i z => modeTerm L v (t z) (q z) i)
    ((mode_sum v).mul_right (Real.exp (M^2/6))) ?_ hu
    (fun i z hz => term_estimate v (ht z hz) (hq z hz) hL hl i)
  intro i
  exact (differentiableOn_const _).mul (((solid_diff a b i).mul
    ((entire i).comp_differentiableOn b)).div_const _)

end SingleWave.Seed

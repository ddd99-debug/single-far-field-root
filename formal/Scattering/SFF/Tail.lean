import Mathlib.Analysis.Normed.Lp.lpSpace
import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Appendix D. Store xᵢ = aᵢ Lⁱ, so the X_L norm is the usual complex ℓ¹ norm.
    The same coefficients at 2L have coordinates yᵢ with xᵢ = 2⁻ⁱ yᵢ. -/
noncomputable section
open Set Filter Topology
namespace SingleWave

abbrev Modes := lp (fun _ : ℕ => ℂ) 1

def Wide (K : ℝ) (x : Modes) : Prop :=
  ∃ y : Modes, ‖y‖ ≤ K ∧ ∀ i : ℕ, x i = ((1 / 2 : ℝ) ^ i) • y i

lemma norm_one (x : Modes) : ‖x‖ = ∑' i, ‖x i‖ := by
  simpa using lp.norm_eq_tsum_rpow (p := 1) (by simp) x

def cut (n : ℕ) (x : Modes) : Modes :=
  ⟨fun i => if i ≤ n then x i else 0, by
    apply (memℓp_gen_iff (p := 1) (by simp)).2
    apply summable_of_ne_finset_zero (s := Finset.range (n+1))
    intro i hi
    simp only [Finset.mem_range, not_lt] at hi
    simp [show ¬ i ≤ n by omega]⟩

@[simp] lemma cut_apply (n : ℕ) (x : Modes) (i : ℕ) :
    cut n x i = if i ≤ n then x i else 0 := rfl

lemma norm_cut_le (n : ℕ) (x : Modes) : ‖cut n x‖ ≤ ‖x‖ := by
  apply lp.norm_mono one_ne_zero
  intro i
  by_cases hi : i ≤ n <;> simp [hi]

lemma cut_dist_le (n : ℕ) (x y : Modes) : dist (cut n x) (cut n y) ≤ dist x y := by
  simp only [dist_eq_norm]
  apply lp.norm_mono one_ne_zero
  intro i
  by_cases hi : i ≤ n <;> simp [hi]

lemma continuous_cut (n : ℕ) : Continuous (cut n) :=
  (LipschitzWith.of_dist_le_mul (K := 1) (by simpa using cut_dist_le n)).continuous

theorem exact_tail {K : ℝ} {x : Modes} (hx : Wide K x) (n : ℕ) :
    ‖x - cut n x‖ ≤ (1 / 2 : ℝ) ^ (n+1) * K := by
  obtain ⟨y, hy, e⟩ := hx
  have bound : ‖x - cut n x‖ ≤ ‖((1 / 2 : ℝ) ^ (n+1)) • y‖ := by
    apply lp.norm_mono one_ne_zero
    intro i
    by_cases hi : i ≤ n
    · simp [hi]
    · simp only [lp.coeFn_sub, Pi.sub_apply, cut_apply, if_neg hi, sub_zero,
        lp.coeFn_smul, Pi.smul_apply, e, norm_smul, Real.norm_eq_abs, abs_of_nonneg
          (pow_nonneg (by norm_num : (0:ℝ) ≤ 1/2) _)]
      exact mul_le_mul_of_nonneg_right
        (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)) (norm_nonneg _)
  rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (by positivity)] at bound
  exact bound.trans (mul_le_mul_of_nonneg_left hy (by positivity))

lemma Wide.coeff {K : ℝ} {x : Modes} (hx : Wide K x) (i : ℕ) :
    ‖x i‖ ≤ (1 / 2 : ℝ) ^ i * K := by
  obtain ⟨y, hy, e⟩ := hx
  rw [e, norm_smul, Real.norm_eq_abs, abs_of_nonneg (by positivity)]
  exact mul_le_mul_of_nonneg_left ((lp.norm_apply_le_norm one_ne_zero y i).trans hy)
    (by positivity)

/-- A subsequence converging in ℓ¹, not just coordinatewise. -/
theorem wide_subseq {K : ℝ} (x : ℕ → Modes) (hx : ∀ n, Wide K (x n)) :
    ∃ y : Modes, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Tendsto (x ∘ φ) atTop (𝓝 y) := by
  let b := fun i : ℕ => (1/2 : ℝ)^i * K
  let box := fun i : ℕ => Metric.closedBall (0 : ℂ) (b i)
  have hsum : Summable b :=
    (summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).mul_right K
  have hin : ∀ n, (fun i => x n i) ∈ {v : ℕ → ℂ | ∀ i, v i ∈ box i} := by
    intro n i
    simpa [box, b, Metric.mem_closedBall] using (hx n).coeff i
  obtain ⟨y, hy, φ, hφ, hpt⟩ :=
    (isCompact_pi_infinite (s := box) (fun i => isCompact_closedBall _ _)).tendsto_subseq hin
  have bound : ∀ i, ‖y i‖ ≤ b i := by
    intro i
    simpa [box, Metric.mem_closedBall] using hy i
  have ym : Memℓp y 1 := by
    apply (memℓp_gen_iff (p := 1) (by simp)).2
    simpa using hsum.of_nonneg_of_le (fun i => norm_nonneg (y i)) bound
  let z : Modes := ⟨y, ym⟩
  refine ⟨z, φ, hφ, tendsto_iff_norm_sub_tendsto_zero.mpr ?_⟩
  have cv : Tendsto (fun n => ∑' i, ‖x (φ n) i - y i‖) atTop
      (𝓝 (∑' _ : ℕ, (0:ℝ))) := by
    apply tendsto_tsum_of_dominated_convergence
      (f := fun n i => ‖x (φ n) i - y i‖) (g := fun _ => 0) (hsum.add hsum)
    · intro i
      have h : Tendsto (fun n => x (φ n) i) atTop (𝓝 (y i)) := tendsto_pi_nhds.mp hpt i
      simpa using (h.sub (tendsto_const_nhds (x := y i))).norm
    · exact Eventually.of_forall fun n i => by
        rw [norm_norm]
        exact (norm_sub_le _ _).trans (add_le_add ((hx (φ n)).coeff i) (bound i))
  simp only [tsum_zero] at cv
  simp only [norm_one, lp.coeFn_sub, Pi.sub_apply, Function.comp_apply]
  exact cv

end SingleWave

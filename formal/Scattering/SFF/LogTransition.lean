import Mathlib.Analysis.SpecialFunctions.SmoothTransition
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Topology.MetricSpace.Bounded
import Mathlib.Tactic.Linarith

/-! Logarithmically slow cutoff in the squared modulus. -/
noncomputable section
open Real Filter Set Topology
namespace SingleWave.Energy

def step (t x : ℝ) := if 0 < x then smoothTransition (2 + t * log x) else 0

lemma step_small {t : ℝ} (ht : 0 < t) {x : ℝ} (hx : x ≤ exp (-2/t)) : step t x = 0 := by
  unfold step
  split
  next h =>
    have a := (Real.log_le_iff_le_exp h).mpr hx
    exact smoothTransition.zero_of_nonpos (by linarith [(le_div_iff₀' ht).mp a])
  next => rfl

lemma step_bounds (t x : ℝ) : step t x ∈ Icc (0:ℝ) 1 := by
  unfold step
  split
  · exact ⟨smoothTransition.nonneg _,smoothTransition.le_one _⟩
  · exact ⟨le_rfl,zero_le_one⟩

lemma step_eventually {x : ℝ} (hx : 0 < x) : ∀ᶠ t in 𝓝[>] (0:ℝ), step t x = 1 := by
  have h : Tendsto (fun t : ℝ => 2 + t * log x) (𝓝[>] 0) (𝓝 2) := by
    have h₀ : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := tendsto_id.mono_left nhdsWithin_le_nhds
    simpa using (h₀.mul_const (log x)).const_add (2:ℝ)
  filter_upwards [h.eventually (lt_mem_nhds (by norm_num : (1:ℝ) < 2))] with t ht
  rw [step, if_pos hx, smoothTransition.one_of_one_le (le_of_lt ht)]

lemma step_smooth {t : ℝ} (ht : 0 < t) : ContDiff ℝ 1 (step t) := by
  rw [contDiff_iff_contDiffAt]
  intro x
  by_cases hx : 0 < x
  · have eq : step t =ᶠ[𝓝 x] fun y => smoothTransition (2 + t * log y) := by
      filter_upwards [lt_mem_nhds hx] with y hy
      exact if_pos hy
    apply ContDiffAt.congr_of_eventuallyEq _ eq
    apply (smoothTransition.contDiff (n := 1)).contDiffAt.comp
    exact contDiffAt_const.add (contDiffAt_const.mul (Real.contDiffAt_log.mpr hx.ne'))
  · apply (contDiffAt_const (c := (0:ℝ))).congr_of_eventuallyEq
    filter_upwards [gt_mem_nhds ((not_lt.mp hx).trans_lt (Real.exp_pos (-2/t)))] with y hy
    exact step_small ht (le_of_lt hy)

lemma slope_bound : ∃ C : ℝ, 0 ≤ C ∧ ∀ y : ℝ, deriv smoothTransition y ≤ C := by
  have c : Continuous (deriv smoothTransition) :=
    (smoothTransition.contDiff (n := 1)).continuous_deriv (by norm_num)
  obtain ⟨C,h⟩ := isCompact_Icc.exists_bound_of_continuousOn
    (s := Icc (0:ℝ) 1) c.continuousOn
  refine ⟨max C 0,le_max_right _ _,?_⟩
  intro y
  by_cases hy : y ∈ Icc (0:ℝ) 1
  · exact (le_abs_self _).trans ((h y hy).trans (le_max_left _ _))
  have eq : smoothTransition =ᶠ[𝓝 y] fun _ => smoothTransition y := by
    rcases not_and_or.mp hy with hy | hy
    · filter_upwards [gt_mem_nhds (lt_of_not_ge hy)] with x hx
      exact (smoothTransition.zero_of_nonpos (le_of_lt hx)).trans
        (smoothTransition.zero_of_nonpos (le_of_not_ge hy)).symm
    · filter_upwards [lt_mem_nhds (lt_of_not_ge hy)] with x hx
      exact (smoothTransition.one_of_one_le (le_of_lt hx)).trans
        (smoothTransition.one_of_one_le (le_of_not_ge hy)).symm
  rw [eq.deriv_eq,deriv_const]
  exact le_max_right _ _

lemma step_deriv {t C x : ℝ} (ht : 0 < t) (hc : ∀ y, deriv smoothTransition y ≤ C)
    (hx : 0 < x) : 0 ≤ deriv (step t) x ∧ x * deriv (step t) x ≤ t * C := by
  have eq : step t =ᶠ[𝓝 x] fun y => smoothTransition (2 + t * log y) := by
    filter_upwards [lt_mem_nhds hx] with y hy
    exact if_pos hy
  have hd := ((smoothTransition.contDiff (n := 1)).differentiable (by norm_num)
    (2 + t * log x)).hasDerivAt
  have d := hd.comp x (((Real.hasDerivAt_log hx.ne').const_mul t).const_add 2)
  rw [eq.deriv_eq]
  change 0 ≤ deriv (smoothTransition ∘ (fun y => 2 + t * log y)) x ∧
    x * deriv (smoothTransition ∘ (fun y => 2 + t * log y)) x ≤ t * C
  rw [d.deriv]
  constructor
  · exact mul_nonneg (smoothTransition.monotone.deriv_nonneg) (by positivity)
  · rw [mul_comm x, mul_assoc, mul_assoc, inv_mul_cancel₀ hx.ne',mul_one,mul_comm]
    exact mul_le_mul_of_nonneg_left (hc _) ht.le

end SingleWave.Energy

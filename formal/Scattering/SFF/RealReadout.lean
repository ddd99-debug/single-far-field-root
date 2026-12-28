import SFF.RadialProjection
noncomputable section
open Set Filter Topology Metric MeasureTheory
namespace SingleWave.Zonal
open Seed

def amplitudes (L : ℝ) (v : Modes) (r : ℝ) (n : ℕ) :=
  v n * (wave n r / (L:ℂ)^n)

lemma absolute {L : ℝ} (p : 0 < L) (v : Modes) {r : ℝ} (hr : r ∈ Icc 0 L) :
    Summable (fun i => ‖amplitudes L v r i‖) := by
  apply ((mode_sum v).mul_right (Real.exp ‖((r:ℂ)^2)‖)).of_nonneg_of_le (fun _ => norm_nonneg _)
  intro n
  rw [amplitudes,wave,norm_mul,norm_div,norm_mul,norm_pow,norm_pow,
    Complex.norm_real,Complex.norm_real,Real.norm_eq_abs,Real.norm_eq_abs,
    abs_of_nonneg hr.1,abs_of_pos p]
  apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
  rw [div_le_iff₀ (pow_pos p n),mul_comm (Real.exp _)]
  exact mul_le_mul (pow_le_pow_left₀ hr.1 hr.2 n)
    ((profile_bound n _).trans (Real.exp_le_exp.mpr (by linarith [norm_nonneg ((r:ℂ)^2)])))
    (norm_nonneg _) (by positivity)

def angle (x : Space) := inner ℝ axis.val x / ‖x‖

lemma angle_range (x : Space) : angle x ∈ unit := by
  by_cases a : x = 0
  · simp [angle,a,unit]
  have p := norm_pos_iff.mpr a
  apply abs_le.mp
  rw [angle,abs_div,abs_of_pos p,div_le_one p]
  simpa [axis.property] using abs_real_inner_le_norm axis.val x

lemma on_ray (x : Space) : (‖x‖:ℂ) * (angle x:ℂ) = (inner ℝ axis.val x:ℂ) := by
  by_cases a : x = 0
  · simp [a]
  exact_mod_cast mul_div_cancel₀ (inner ℝ axis.val x) (norm_ne_zero_iff.mpr a)

lemma synth_real (L : ℝ) (v : Modes) (x : Space) :
    synth (amplitudes L v ‖x‖) (angle x) = evaluate L v x := by
  apply tsum_congr
  intro n
  rw [term,Complex.ofReal_div,←mode_real,←on_ray x,entireMode,solid_ray,amplitudes,wave]
  push_cast
  ring

namespace Regular
variable {L : ℝ} (U : Regular (6*L))

def realField (x : Space) := U.F ‖x‖ (angle x)
def trace := U.F (node L)

theorem ray (p : 0 < L) {v : Modes} (t : ProjectedTrace L v U.trace)
    {r : ℝ} (hr : r ∈ Icc 0 L) :
    EqOn (U.F r) (synth (amplitudes L v r)) unit := by
  have mr : (r:ℂ) ∈ ball (0:ℂ) (6*L) := by
    simp only [mem_ball,dist_zero_right,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hr.1]
    linarith [hr.2]
  refine reconstruct (absolute p v hr) (U.cf.slice mr) (fun n => ?_)
  have val : U.radial n (node L) = v n * divisorAt L n := by
    change moment U.trace n = _
    rw [t n,mul_assoc];rfl
  exact recover_radial p (U.radial_analytic n) (U.radial_ode n) val mr

/-- Recovery on the entire closed real ball, also at the origin. -/
theorem readout (p : 0 < L) {v : Modes} (t : ProjectedTrace L v U.trace)
    (x : Space) (hx : ‖x‖ ≤ L) : evaluate L v x = U.realField x := by
  rw [← synth_real]
  exact (U.ray p t (show ‖x‖ ∈ Icc 0 L from ⟨norm_nonneg _,hx⟩) (angle_range x)).symm

theorem unique_expansion (p : 0 < L) :
    ∃! v : Modes, ProjectedTrace L v U.trace ∧
      ∀ x : Space, ‖x‖ ≤ L → evaluate L v x = U.realField x := by
  obtain ⟨M,hM⟩ := isCompact_Icc.exists_bound_of_continuousOn (U.cf.slice (node_in p))
  obtain ⟨v,e,t⟩ := recover L hM
  exact ⟨v,⟨e,U.readout p e⟩,fun w hw => t w hw.1⟩

end Regular
end SingleWave.Zonal

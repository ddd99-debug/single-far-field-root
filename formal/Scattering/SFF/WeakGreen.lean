import SFF.EnergyEstimate
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

variable {k t C : ℝ} {w : Wave} {φ : Cut}

lemma part_bound (t : ℝ) (φ : Cut) (w : Wave) (x : Space) :
    ‖part φ w t x‖ ≤ ‖shell φ w x‖ := by
  rw [part,norm_mul,Real.norm_eq_abs,Real.norm_eq_abs,abs_of_nonneg (sq_nonneg _)]
  obtain ⟨l,u⟩ := step_bounds t (val2 w x)
  exact (mul_le_of_le_one_left (abs_nonneg _) (by nlinarith : step t (val2 w x)^2 ≤ 1)).trans
    (abs_im_le_norm _)

lemma part_integrable (a : Field k w) (b : Test φ w) (ht : 0 < t) :
    Integrable (part φ w t) := by
  have c : Continuous (val2 w) := a.cont.norm.pow 2
  have d : Continuous (part φ w t) :=
    (((step_smooth ht).continuous.comp c).pow 2).mul (continuous_im.comp b.shell_smooth)
  exact b.integrable_shell.norm.mono' d.aestronglyMeasurable
    (Eventually.of_forall (part_bound _ φ w))

lemma int_bound (a : Field k w) (b : Test φ w) (ht : 0 < t) (hc₀ : 0 ≤ C)
    (hc : ∀ y, deriv Real.smoothTransition y ≤ C) :
    ‖∫ x, part φ w t x‖ ≤ 4*t*C * ∫ x, cost k φ w x := by
  let d := div φ (step t) w
  let g := div φ (fun y => step t y ^ 2) w
  have hd : Integrable d ∧ ∫ x, d x = 0 := div_integral a b (mask_step ht)
  have hg : Integrable g ∧ ∫ x, g x = 0 := div_integral a b (mask_step ht).square
  have dr : Integrable (fun x => (d x).re) := hd.1.re
  have gi : Integrable (fun x => (g x).im) := hg.1.im
  have zr : (∫ x, (d x).re) = 0 := by
    exact (integral_re hd.1).trans (by rw [hd.2]; rfl)
  have zi : (∫ x, (g x).im) = 0 := by
    exact (integral_im hg.1).trans (by rw [hg.2]; rfl)
  have h := norm_integral_le_of_norm_le
    (f := fun x => (g x).im - part φ w t x)
    ((dr.add (cost_integrable a b)).const_mul (4*t*C))
    (Eventually.of_forall fun x => (Real.norm_eq_abs _).le.trans (estimate a b ht hc₀ hc x))
  rw [integral_sub gi (part_integrable a b ht), zi,zero_sub,norm_neg,integral_const_mul] at h
  simp only [Pi.add_apply,integral_add dr (cost_integrable a b),zr,zero_add] at h
  exact h

/-- Imaginary weak Green identity, obtained without boundary derivative traces.
    The only regularity used on the zero set is continuity of the extension. -/
theorem weak_green (a : Field k w) (b : Test φ w) : (∫ x, (shell φ w x).im) = 0 := by
  have pt (x : Space) : Tendsto (fun t => part φ w t x) (𝓝[>] (0:ℝ)) (𝓝 (shell φ w x).im) := by
    apply tendsto_const_nhds.congr'
    by_cases hx : w x = 0
    · exact Eventually.of_forall fun t => by simp [part,shell_zero hx]
    filter_upwards [step_eventually (show 0 < val2 w x from sq_pos_of_pos (norm_pos_iff.mpr hx))]
      with t ht
    simp [part,ht]
  have ev : ∀ᶠ t in 𝓝[>] (0:ℝ), 0 < t := eventually_mem_nhdsWithin
  have lim := tendsto_integral_filter_of_dominated_convergence
    (F := part φ w) (f := fun x => (shell φ w x).im) (fun x => ‖shell φ w x‖)
    (ev.mono fun _ ht => (part_integrable a b ht).aestronglyMeasurable)
    (ev.mono fun _ ht => Eventually.of_forall (part_bound _ φ w))
    b.integrable_shell.norm (Eventually.of_forall pt)
  obtain ⟨C,hc₀,hc⟩ := slope_bound
  have ht : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := tendsto_id.mono_left nhdsWithin_le_nhds
  have zero : Tendsto (fun t : ℝ => 4*t*C * ∫ x, cost k φ w x) (𝓝[>] 0) (𝓝 0) := by
    simpa using (((ht.const_mul 4).mul_const C).mul_const (∫ x, cost k φ w x))
  have le := le_of_tendsto_of_tendsto lim.norm zero
    (ev.mono fun _ ht' => int_bound a b ht' hc₀ hc)
  exact norm_le_zero_iff.mp le

end SingleWave.Energy

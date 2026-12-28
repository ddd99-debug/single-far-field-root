import SFF.LegendreReadout
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

/-- Sum the coefficient identities obtained by eliminating the outer velocity. -/
theorem real_wall {u : ℝ} {z : ℂ} {v : Seq} (hz : ‖z‖ = 1)
    (hv : Rapid v) (h : ∀ i, wallRow u v i = rhs u z i) {x : ℝ} (hx : |x| ≤ 1) :
    (readLeg (realF u z v) x : ℂ) + Complex.I*readLeg (imagF u z v) x =
      -((alpha:ℂ)+beta*weight u x)*readLeg (outerVelocity u z v) x := by
  let w := outerVelocity u z v
  have t := (trace_rapid u hz hv).2.2
  have r : realF u z v = mix (-alpha) (-(u*beta)) w (M w) :=
    funext fun i => by rw [(outer_coefficients h i).1];simp [mix,w,sub_eq_add_neg]
  have s : imagF u z v = mix 0 (-(1/10)*beta) w (M w) :=
    funext fun i => by rw [(outer_coefficients h i).2];simp [mix,w]
  rw [r,s,readMix t t.band hx,readMix t t.band hx,read_M t hx]
  apply Complex.ext <;>simp [weight,ζ,Complex.mul_re,Complex.mul_im] <;>ring

lemma phase_unit (χ : ℝ) : ‖phase χ‖ = 1 := by
  rw [phase,mul_comm,Complex.norm_exp_ofReal_mul_I]

/-- An unconditional statement about both analytic real velocities in the
    linearized problem. This theorem does not solve the nonlinear trace map. -/
theorem linear_walls :
    ∃ u ∈ Ioo (2/25:ℝ) (9/100), ∃ χ : ℝ, ∃ h : Seq,
      let z := phase (-χ)
      let g := outerVelocity u z h
      (∀ i, wallRow u h i = rhs u z i) ∧ Factorial h ∧
      Differentiable ℂ (angularField h) ∧ Differentiable ℂ (angularField g) ∧
      (∀ x : ℝ, (angularField h x).im = 0 ∧ (angularField g x).im = 0) ∧
      ∀ x : ℝ, |x| ≤ 1 →
        (readLeg (realF u z h) x:ℂ) + Complex.I*readLeg (imagF u z h) x =
          -((alpha:ℂ)+beta*weight u x)*angularField g x := by
  obtain ⟨u,hu,χ,v,t⟩ := compatible_full
  have p := phase_unit (-χ)
  have r := decay_velocity (Ioo_subset_Icc_self hu) p v
    (fun n => by rw [shiftedRow,t,loadRow])
  have w := (trace_rapid u p r.rapid).2.2
  refine ⟨u,hu,χ,readRow v,t,r,r.entire,w.entire,fun x => ?_,fun x hx => ?_⟩
  · simp [angular_real]
  · rw [angular_real]
    exact real_wall p r.rapid t hx

end SingleWave.Seed

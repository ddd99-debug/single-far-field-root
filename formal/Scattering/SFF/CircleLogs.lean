import SFF.Annulus
noncomputable section
open Set Filter Topology Complex
open scoped Real ComplexConjugate
namespace SingleWave.CircleModel

lemma nonzero {z : ℂ} (hz : z ∈ annulus) : z ≠ 0 :=
  norm_pos_iff.mp (lt_of_lt_of_le (by norm_num : (0:ℝ) < 2/25) hz.1)

/-- A periodic logarithmic error descends to the circle. The proof uses
    continuity of the angle in the quotient, even on the negative real axis. -/
lemma descent {f : ℝ → ℂ} (hc : Continuous f) (hp : Function.Periodic f (2*π)) :
    ContinuousOn (fun z => f (arg z)) annulus := by
  have c : Continuous (hp.lift : Real.Angle → ℂ) := by
    apply (QuotientAddGroup.isQuotientMap_mk (AddSubgroup.zmultiples (2*π))).continuous_iff.mpr
    exact hc
  intro z hz
  exact (c.continuousAt.comp (continuousAt_arg_coe_angle (nonzero hz))).continuousWithinAt

variable {g : ℂ → ℂ}

def spiral (n : ℤ) (z : ℂ) : ℂ := ‖z‖ * exp (n * (arg z : ℂ) * I)

lemma correction {u : ↥parameter} {n : ℤ} (h : Winds (g ∘ point u) n) :
    ∃ p : ℂ → ℂ, ContinuousOn p annulus ∧
      ∀ z, ‖z‖ = u.val → g z = spiral n z * exp (p z) := by
  obtain ⟨l,hl,e,per⟩ := h
  let f (t : ℝ) : ℂ := l t - (log (u.val:ℂ) + n * (t:ℂ) * I)
  have pf : Function.Periodic f (2*π) := by
    intro t
    unfold f
    rw [per]
    push_cast
    ring
  refine ⟨fun z => f (arg z),descent (by unfold f; fun_prop) pf,?_⟩
  intro z hz
  have hv : (u.val:ℂ) ≠ 0 := ofReal_ne_zero.mpr
    (lt_of_lt_of_le (by norm_num : (0:ℝ) < 2/25) u.property.1).ne'
  have ep : point u (arg z) = z := by
    rw [point,←hz,norm_mul_exp_arg_mul_I]
  unfold f
  rw [spiral,hz,exp_sub,exp_add,exp_log hv,e,Function.comp_apply,ep,
    mul_div_cancel₀ _ (mul_ne_zero hv (exp_ne_zero _))]

lemma boundary (h : Edges g) :
    ∃ p : ℂ → ℂ, ContinuousOn p annulus ∧
      (∀ z, ‖z‖ = 2/25 → g z = z * exp (p z)) ∧
      (∀ z, ‖z‖ = 9/100 → g z = conj z * exp (p z)) := by
  obtain ⟨l,hl,el⟩ := correction h.1
  obtain ⟨r,hr,er⟩ := correction h.2
  let p (z : ℂ) := ((9-100*‖z‖:ℝ):ℂ) * l z + ((100*‖z‖-8:ℝ):ℂ) * r z
  refine ⟨p,by unfold p; fun_prop,?_,?_⟩
  · intro z hz
    have e : spiral 1 z = z := by simp [spiral,norm_mul_exp_arg_mul_I]
    rw [el _ hz,e]
    norm_num [p,hz]
  intro z hz
  have e : spiral (-1) z = conj z := by
    conv => rhs; rw [←norm_mul_exp_arg_mul_I z]
    rw [map_mul,conj_ofReal,←exp_conj,map_mul,conj_ofReal,conj_I]
    simp [spiral]
  rw [er _ hz,e]
  norm_num [p,hz]

end SingleWave.CircleModel

import SFF.RadialTest
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

variable {L U k : ℝ} {b : ℝ → ℝ} {w : Wave}

/-- Localize with the negative part of the spherical average itself.
    This upgrades weak radial testing to a statement at every radius. -/
theorem Band.zero_average (h : Band L U b) (p : Field k w)
    (a : ∀ x : Space, L ≤ ‖x‖^2 → ContDiffAt ℝ 2 w x) :
    ∀ r : ℝ, 0 ≤ r → avg (slice U b w) r = 0 := by
  let F := slice U b w
  let g (s : ℝ) := max 0 (-avg F (Real.sqrt s))
  have cf := h.slice_cont a
  have cg : Continuous g :=
    continuous_const.max (((continuous_avg cf).comp Real.continuous_sqrt).neg)
  have pg (s) : 0 ≤ g s := le_max_left _ _
  let G := slice U (fun s => g s * b s) w
  have hm := h.weighted cg pg
  have rel (r : ℝ) (hr : 0 ≤ r) : avg G r = max 0 (-avg F r) * avg F r := by
    rw [show avg G r = _ from h.avg_weighted cg pg w hr]
    simp only [g,Real.sqrt_sq hr,F]
  have neg (r : ℝ) (hr : 0 ≤ r) : avg G r ≤ 0 := by
    rw [rel r hr]
    rcases le_total (avg F r) 0 with e|e
    · exact mul_nonpos_of_nonneg_of_nonpos (le_max_left _ _) e
    · rw [max_eq_left (neg_nonpos.mpr e),zero_mul]
  have eq := avg_zero (hm.slice_cont a) (hm.slice_compact a) (weak_green p (hm.test a)) neg
  have pos (r : ℝ) (hr : 0 ≤ r) : 0 ≤ avg F r := by
    by_contra! bad
    have hz := eq r hr
    rw [rel r hr,max_eq_right (neg_nonneg.mpr bad.le)] at hz
    exact (mul_neg_of_pos_of_neg (neg_pos.mpr bad) bad).ne hz
  have rev (r : ℝ) : avg (-F) r = -avg F r := by simp [avg,integral_neg]
  have hz : (∫ x, (-F) x) = 0 := by
    rw [show -F = fun x => -F x from rfl,integral_neg]
    exact neg_eq_zero.mpr (weak_green p (h.test a))
  intro r hr
  have h₀ := avg_zero (f := -F) cf.neg (h.slice_compact a).neg hz
    (fun t ht => by rw [rev]; exact neg_nonpos.mpr (pos t ht)) r hr
  rw [rev,neg_eq_zero] at h₀
  exact h₀

theorem sphere_identity (p : Field k w)
    (a : ∀ x : Space, L ≤ ‖x‖^2 → ContDiffAt ℝ 2 w x)
    {r : ℝ} (hr : 0 < r) (hl : L < r^2) :
    avg (fun x => (through w x).im) r = 0 := by
  let U := r^2 + 1
  let b (s : ℝ) := max 0 (s-L) * max 0 (U-s)
  have h : Band L U b := by
    refine ⟨by unfold b; fun_prop,fun s => mul_nonneg (le_max_left _ _) (le_max_left _ _),?_,?_⟩
    · intro s hs
      simp [b,max_eq_left (sub_nonpos.mpr hs)]
    · intro s hs
      simp [b,max_eq_left (sub_nonpos.mpr hs)]
  have hb : 0 < b (r^2) :=
    mul_pos (lt_max_of_lt_right (sub_pos.mpr hl))
      (lt_max_of_lt_right (sub_pos.mpr (by unfold U; linarith)))
  have hv := h.zero_average p a r hr.le
  have hz (z : UnitSphere) : slice U b w (r • z.val) = (-2*b (r^2)) * (through w (r • z.val)).im := by
    rw [slice,h.shell_formula,norm_ray hr.le,smul_im,smul_eq_mul]
  unfold avg at hv
  simp only [hz,integral_const_mul] at hv
  exact (mul_eq_zero.mp hv).resolve_left (by exact mul_ne_zero (by norm_num) hb.ne')

end SingleWave.Energy

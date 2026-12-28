import SFF.SphereAverage
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

open Metric

/-- b is a weight on squared radii. Above U and below L it vanishes. -/
structure Band (L U : ℝ) (b : ℝ → ℝ) : Prop where
  cont : Continuous b
  nn : ∀ s, 0 ≤ b s
  left : ∀ s, s ≤ L → b s = 0
  right : ∀ s, U ≤ s → b s = 0

def primitive (U : ℝ) (b : ℝ → ℝ) (s : ℝ) := ∫ t in s..U, b t
def ramp (U : ℝ) (b : ℝ → ℝ) : Cut := fun x => primitive U b (‖x‖^2)

variable {L U : ℝ} {b : ℝ → ℝ} {w : Wave}

lemma Band.dprim (h : Band L U b) (s : ℝ) : HasDerivAt (primitive U b) (-b s) s :=
  intervalIntegral.integral_hasDerivAt_left (h.cont.intervalIntegrable _ _)
    h.cont.stronglyMeasurable.stronglyMeasurableAtFilter h.cont.continuousAt

lemma Band.dcut (h : Band L U b) (x : Space) :
    fderiv ℝ (ramp U b) x = (-b (‖x‖^2)) • (2 • innerSL ℝ x) :=
  ((h.dprim _).comp_hasFDerivAt (f := fun y : Space => ‖y‖^2) x
    (hasStrictFDerivAt_norm_sq x).hasFDerivAt).fderiv

lemma Band.off (h : Band L U b) {s : ℝ} (hs : U ≤ s) : primitive U b s = 0 := by
  unfold primitive
  rw [← intervalIntegral.integral_zero (a := s) (b := U) (μ := volume) (E := ℝ)]
  apply intervalIntegral.integral_congr
  rw [uIcc_of_ge hs]
  exact fun x hx => h.right _ hx.1

lemma Band.test (h : Band L U b) (a : ∀ x : Space, L ≤ ‖x‖^2 → ContDiffAt ℝ 2 w x) :
    Test (ramp U b) w := by
  refine ⟨?_,?_,?_,?_⟩
  · have hc : ContDiff ℝ 1 (primitive U b) := by
      rw [contDiff_one_iff_deriv]
      refine ⟨fun x => (h.dprim x).differentiableAt,?_⟩
      rw [show deriv (primitive U b) = fun x => -b x from funext fun x => (h.dprim x).deriv]
      exact h.cont.neg
    exact hc.comp (contDiff_norm_sq ℝ)
  · apply HasCompactSupport.of_support_subset_isCompact
      (isCompact_closedBall (0:Space) (Real.sqrt U))
    intro x hx
    rw [mem_closedBall,dist_zero_right]
    by_contra! bad
    apply hx
    apply h.off
    rcases le_total U 0 with hu | hu
    · exact hu.trans (sq_nonneg _)
    · nlinarith [Real.sq_sqrt hu,Real.sqrt_nonneg U]
  · intro x
    unfold ramp
    rcases le_total (‖x‖^2) U with u | u
    · exact intervalIntegral.integral_nonneg u (fun t _ => h.nn t)
    · rw [h.off u]
  · intro x hx
    apply a x
    by_contra! bad
    refine (notMem_tsupport_iff_eventuallyEq.mpr ?_) hx
    filter_upwards [((continuous_norm.pow 2).continuousAt (x := x)).eventually_lt
      (continuousAt_const (y := L)) bad] with y hy
    rw [h.dcut,h.left (‖y‖^2) (le_of_lt hy),neg_zero,zero_smul]
    rfl

def through (w : Wave) (x : Space) : ℂ := conj (w x) * fderiv ℝ w x x

theorem Band.shell_formula (h : Band L U b) (w : Wave) (x : Space) :
    shell (ramp U b) w x = (-2*b (‖x‖^2)) • through w x := by
  have repr : ∑ i, inner ℝ x (frame i) • current w (frame i) x = through w x := by
    calc
      _ = conj (w x) * fderiv ℝ w x (∑ i, inner ℝ (frame i) x • frame i) := by
        rw [map_sum,Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro i _
        rw [map_smul,real_inner_comm x,current,slope,mul_smul_comm]
      _ = _ := by rw [frame.sum_repr'];rfl
  rw [← repr,Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [h.dcut,smul_smul]
  simp only [smul_apply,smul_eq_mul,two_smul,add_apply,innerSL_apply_apply]
  congr 1
  ring

def slice (U : ℝ) (b : ℝ → ℝ) (w : Wave) (x : Space) :=
  (shell (ramp U b) w x).im

lemma Band.slice_cont (h : Band L U b) (a : ∀ x : Space, L ≤ ‖x‖^2 → ContDiffAt ℝ 2 w x) :
    Continuous (slice U b w) :=
  Complex.continuous_im.comp (h.test a).shell_smooth

lemma Band.slice_compact (h : Band L U b) (a : ∀ x : Space, L ≤ ‖x‖^2 → ContDiffAt ℝ 2 w x) :
    HasCompactSupport (slice U b w) :=
  ((h.test a).compact).mono (fun _ hx hz => hx (by simp [slice,hz]))

lemma Band.weighted (h : Band L U b) {f : ℝ → ℝ} (cf : Continuous f) (pf : ∀ x, 0 ≤ f x) :
    Band L U (fun y => f y * b y) :=
  ⟨cf.mul h.cont,fun t => mul_nonneg (pf t) (h.nn t),
    fun t ht => by rw [h.left _ ht,mul_zero],fun t ht => by rw [h.right _ ht,mul_zero]⟩

theorem Band.avg_weighted (h : Band L U b) {f : ℝ → ℝ} (cf : Continuous f)
    (pf : ∀ x, 0 ≤ f x) (w : Wave) {r : ℝ} (hr : 0 ≤ r) :
    avg (slice U (fun y => f y * b y) w) r = f (r^2) * avg (slice U b w) r := by
  unfold avg
  rw [← integral_const_mul]
  apply integral_congr_ae
  filter_upwards with z
  rw [slice,slice,(h.weighted cf pf).shell_formula,h.shell_formula,norm_ray hr,
    smul_im,smul_im,smul_eq_mul,smul_eq_mul]
  ring

end SingleWave.Energy

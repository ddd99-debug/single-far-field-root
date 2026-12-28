import SFF.RadialSolve
import SFF.ZonalSeries
import Mathlib.Analysis.Calculus.ParametricIntegral
noncomputable section
open Set Filter Topology Metric MeasureTheory
namespace SingleWave.Zonal
open Seed

abbrev Field := ℂ → ℝ → ℂ
def joint (R : ℝ) (F : Field) : Prop :=
  ContinuousOn (Function.uncurry F) ((ball (0:ℂ) R) ×ˢ unit)

lemma joint.slice {R : ℝ} {F : Field} (h : joint R F) {z : ℂ} (hz : z ∈ ball (0:ℂ) R) :
    ContinuousOn (F z) unit :=
  h.comp (continuousOn_const.prodMk continuousOn_id) (fun _ hx => ⟨hz,hx⟩)

def raw (F : Field) (n : ℕ) (z : ℂ) := ∫ x in unit, F z x * leg n x

lemma raw_diff {R : ℝ} {F G : Field} (a : joint R F) (b : joint R G)
    (d : ∀ z ∈ ball (0:ℂ) R, ∀ x ∈ unit, HasDerivAt (fun y => F y x) (G z x) z)
    (n : ℕ) {z : ℂ} (hz : z ∈ ball (0:ℂ) R) :
    HasDerivAt (raw F n) (raw G n z) z := by
  obtain ⟨ε,p,m⟩ := Metric.nhds_basis_closedBall.mem_iff.mp (isOpen_ball.mem_nhds hz)
  have c := (isCompact_closedBall z ε).prod (isCompact_Icc (a := (-1:ℝ)) (b := 1))
  obtain ⟨M,e⟩ := c.exists_bound_of_continuousOn
    (b.mono (fun y hy => ⟨m hy.1,hy.2⟩))
  have localF (y) (hy : y ∈ ball (0:ℂ) R) (H : Field) (q : joint R H) :
      Integrable (fun x => H y x * leg n x) (volume.restrict unit) :=
    ((q.slice hy).mul (Complex.continuous_ofReal.comp (leg_cont n)).continuousOn).integrableOn_Icc
  refine (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (μ := volume.restrict unit) (F := fun y x => F y x * leg n x)
    (F' := fun y x => G y x * leg n x) (bound := fun _ => M)
    (closedBall_mem_nhds z p) ?_ (localF z hz F a)
    (localF z hz G b).aestronglyMeasurable ?_ ?_ ?_).2
  · filter_upwards [isOpen_ball.mem_nhds hz] with y hy
    exact (localF y hy F a).aestronglyMeasurable
  · filter_upwards [ae_restrict_mem measurableSet_Icc] with x hx
    intro y hy
    exact (term_le _ n hx).trans (e (y,x) ⟨hy,hx⟩)
  · exact integrableOn_const isCompact_Icc.measure_lt_top.ne
  · filter_upwards [ae_restrict_mem measurableSet_Icc] with x hx
    exact fun y hy => (d y (m hy) x hx).mul_const _

/-- Angular equation in divergence form, including regularity at both poles. -/
structure AngularEquation (r : ℝ) (f g : ℝ → ℂ) where
  slopeF : ℝ → ℂ
  diff : ∀ x ∈ unit, HasDerivAt f (slopeF x) x
  divergence : ∀ x ∈ unit, HasDerivAt (fun y => ((1-y^2:ℝ):ℂ) * slopeF y)
    (-((r:ℂ)^2)*g x) x

lemma angular_projection {r : ℝ} {f g : ℝ → ℂ} (a : AngularEquation r f g)
    (cf : ContinuousOn f unit) (cg : ContinuousOn g unit) (n : ℕ) :
    (r:ℂ)^2 * (∫ x in unit, g x * leg n x) =
      (ev n:ℂ) * (∫ x in unit, f x * leg n x) := by
  let F (x : ℝ) := f x * (flux n x:ℂ) - (((1-x^2:ℝ):ℂ)*a.slopeF x) * leg n x
  let G (x : ℝ) := (r:ℂ)^2 * (g x * leg n x) - (ev n:ℂ) * (f x * leg n x)
  have d (x) (hx : x ∈ unit) : HasDerivAt F (G x) x := by
    convert! (((a.diff x hx).mul (flux_deriv n x).ofReal_comp).sub
      ((a.divergence x hx).mul (differentiate x n).1.ofReal_comp)) using 1
    unfold G
    rw [weight]
    push_cast
    ring
  have k := (Complex.continuous_ofReal.comp (leg_cont n)).continuousOn (s := unit)
  have co : ContinuousOn G unit :=
    (continuousOn_const.mul (cg.mul k)).sub (continuousOn_const.mul (cf.mul k))
  have s : uIcc (-1:ℝ) 1 = unit := uIcc_of_le (by norm_num)
  have t := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := F) (f' := G) (a := -1) (b := 1)
    (fun x hx => d x (s ▸ hx)) (ContinuousOn.intervalIntegrable (s.symm ▸ co))
  rw [intervalIntegral.integral_of_le (by norm_num),← integral_Icc_eq_integral_Ioc] at t
  change (∫ x in unit, G x) = _ at t
  unfold G at t
  rw [integral_sub,integral_const_mul,integral_const_mul] at t
  · exact sub_eq_zero.mp (t.trans (by norm_num [F,weight]))
  · exact (continuousOn_const.mul (cg.mul k)).integrableOn_Icc
  · exact (continuousOn_const.mul (cf.mul k)).integrableOn_Icc

end SingleWave.Zonal

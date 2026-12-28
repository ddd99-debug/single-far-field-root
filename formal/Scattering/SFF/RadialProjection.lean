import SFF.AngularEquation
noncomputable section
open Set Filter Topology Metric MeasureTheory
namespace SingleWave.Zonal
open Seed

/-- A regular axisymmetric solution in spherical variables. At positive
    radius the angular divergence equals −r²(Fᵣᵣ + 2Fᵣ/r + F). -/
structure Regular (R : ℝ) where
  F : Field
  G : Field
  H : Field
  cf : joint R F
  cg : joint R G
  ch : joint R H
  fg : ∀ z ∈ ball (0:ℂ) R, ∀ x ∈ unit, HasDerivAt (fun y => F y x) (G z x) z
  gh : ∀ z ∈ ball (0:ℂ) R, ∀ x ∈ unit, HasDerivAt (fun y => G y x) (H z x) z
  pde : ∀ r ∈ Ioo (0:ℝ) R, AngularEquation r (F r)
    (fun x => H r x + 2/(r:ℂ) * G r x + F r x)

namespace Regular
variable {R : ℝ} (U : Regular R)

lemma projection (n : ℕ) {r} (p : r ∈ Ioo (0:ℝ) R) :
    (r:ℂ)^2 * (raw U.H n r + 2/(r:ℂ)*raw U.G n r + raw U.F n r) =
    (ev n:ℂ) * raw U.F n r := by
  have mr : (r:ℂ) ∈ ball (0:ℂ) R := by simpa [mem_ball,abs_of_pos p.1] using p.2
  have a := U.cf.slice mr
  have b := U.cg.slice mr
  have c := U.ch.slice mr
  have t := angular_projection (U.pde r p) a
    ((c.add (continuousOn_const.mul b)).add a) n
  simp_rw [add_mul,mul_assoc] at t
  have k := (Complex.continuous_ofReal.comp (leg_cont n)).continuousOn (s := unit)
  rw [integral_add, integral_add, integral_const_mul] at t
  · exact t
  · exact (c.mul k).integrableOn_Icc
  · exact (continuousOn_const.mul (b.mul k)).integrableOn_Icc
  · exact ((c.mul k).add (continuousOn_const.mul (b.mul k))).integrableOn_Icc
  · exact (a.mul k).integrableOn_Icc

def radial (n : ℕ) (z : ℂ) := moment (U.F z) n
def scale (n : ℕ) : ℂ := (((2*(n:ℝ)+1)/2:ℝ):ℂ)

lemma radial_eq (n : ℕ) (z : ℂ) : U.radial n z = scale n * raw U.F n z := by
  rw [radial,moment,Complex.real_smul]
  rfl

lemma radial_diff (n : ℕ) {z : ℂ} (hz : z ∈ ball (0:ℂ) R) :
    HasDerivAt (U.radial n) (scale n * raw U.G n z) z := by
  rw [show U.radial n = fun z => scale n * raw U.F n z by funext z; exact U.radial_eq n z]
  exact (raw_diff U.cf U.cg U.fg n hz).const_mul _

lemma radial_analytic (n : ℕ) : AnalyticOnNhd ℂ (U.radial n) (ball 0 R) :=
  DifferentiableOn.analyticOnNhd
    (fun _ hz => (U.radial_diff n hz).differentiableAt.differentiableWithinAt) isOpen_ball

lemma first (n : ℕ) {z : ℂ} (hz : z ∈ ball (0:ℂ) R) :
    deriv (timesR (U.radial n)) z = U.radial n z + z*(scale n * raw U.G n z) := by
  convert! ((hasDerivAt_id' z).mul (U.radial_diff n hz)).deriv using 1
  simp

lemma second (n : ℕ) {z : ℂ} (hz : z ∈ ball (0:ℂ) R) :
    deriv (deriv (timesR (U.radial n))) z =
      2*(scale n * raw U.G n z) + z*(scale n * raw U.H n z) := by
  have t := (U.radial_diff n hz).add
    ((hasDerivAt_id' z).mul ((raw_diff U.cg U.ch U.gh n hz).const_mul (scale n)))
  have j : deriv (timesR (U.radial n)) =ᶠ[𝓝 z]
      fun y => U.radial n y + y * (scale n * raw U.G n y) := by
    filter_upwards [isOpen_ball.mem_nhds hz] with y hy
    exact U.first n hy
  rw [(t.congr_of_eventuallyEq j).deriv]
  ring

theorem radial_ode (n : ℕ) : ODE n (U.radial n) R := by
  intro r p
  have mr : (r:ℂ) ∈ ball (0:ℂ) R := by simpa [mem_ball,abs_of_pos p.1] using p.2
  rw [U.second n mr,timesR,U.radial_eq]
  have e := U.projection n p
  have := Complex.ofReal_ne_zero.mpr p.1.ne'
  field_simp at e
  linear_combination (r:ℂ) * scale n * e

end Regular
end SingleWave.Zonal

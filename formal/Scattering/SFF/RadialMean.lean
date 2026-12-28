import SFF.BeamAverage
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex Metric MeasureTheory
namespace SingleWave.Physics
namespace Spherical
open Superposition
open Central.Deform (dir dir_con dir_val)
local instance : MeasurableSpace Direction := borel Direction
local instance : BorelSpace Direction := ⟨rfl⟩
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _

def line (t : ℝ) := spherical (t • axis.val)
def times (t : ℝ) := (t:ℂ)*line t
def speed (t : ℝ) := line t + (t:ℂ)*deriv line t
lemma line_diff : ContDiff ℝ 2 line := by
  apply contDiff_iff_contDiffAt.mpr
  intro x
  exact (sphere_pde _).1.comp x (contDiffAt_id.smul contDiffAt_const)

lemma first (x : ℝ) : HasDerivAt line (deriv line x) x :=
  (line_diff.differentiable (by norm_num) x).hasDerivAt
lemma second (x : ℝ) : HasDerivAt (deriv line) (deriv (deriv line) x) x :=
  (((line_diff.contDiffAt (x:=x)).derivWithin (m:=1) (by norm_num)).differentiableAt
    (by norm_num)).hasDerivAt

lemma line_radial : lift 0 line = spherical := by
  funext x
  obtain ⟨Q,t⟩ := align axis (dir x)
  change spherical (‖x-(0:Space)‖ • axis.val) = _
  rw [sub_zero,← invariant Q,map_smul,t,Central.Deform.polar]

lemma scalar_line : Scalar line (deriv line) (deriv (deriv line)) :=
  ⟨fun _ _ => line_diff.contDiffAt,fun _ _ => first _,fun _ _ => second _⟩

lemma mean_eq {r : ℝ} (hr : 0 < r) :
    2 * deriv line r + (r:ℂ)*deriv (deriv line) r = -times r := by
  have h : ‖r • axis.val‖ = r := by simp [norm_smul,axis.property,abs_of_pos hr]
  have a := scalar_line.laplacian (show r • axis.val ≠ 0 from
    norm_ne_zero_iff.mp (h.trans_ne hr.ne'))
  rw [line_radial,R,sub_zero,h,radial,R,sub_zero,h] at a
  have q := (sphere_pde (r • axis.val)).2
  rw [a,one_pow,one_smul] at q
  have ne := ofReal_ne_zero.mpr hr.ne'
  change _ + line r = 0 at q
  unfold times
  field_simp at q
  linear_combination q

lemma time_d (r : ℝ) : HasDerivAt times (speed r) r := by
  simpa [times,speed] using! (hasDerivAt_id' r).ofReal_comp.mul (first r)

lemma speed_d {r : ℝ} (h : 0 < r) : HasDerivAt speed (-times r) r := by
  rw [← mean_eq h]
  convert! (first r).add ((hasDerivAt_id' r).ofReal_comp.mul (second r)) using 1
  push_cast
  ring

lemma zero_speed : speed 0 = (mass:ℂ) := by
  simp [speed,line,expr,beam,mass,integral_const,real_smul]

end Spherical
end SingleWave.Physics

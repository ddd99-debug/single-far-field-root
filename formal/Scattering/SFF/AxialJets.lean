import SFF.ShiftedMode
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

def dipole := axialZ D * mode D 1
def quad := axialZ D * axialZ D * mode D 2 - mode D 1
def cubic := axialZ D * axialZ D * axialZ D * mode D 3 - (3:ℂ) • (axialZ D * mode D 2)

lemma dipole_d (x : ℝ) (p : Param N) :
    HasDerivAt (fun t => dipole D t p) (quad D x p) x := by
  convert! (axialZ_d D p x).mul (mode_d D p x 1) using 1
  simp only [quad,ContinuousMap.mul_apply,ContinuousMap.sub_apply]
  ring

lemma quad_d (x : ℝ) (p : Param N) :
    HasDerivAt (fun t => quad D t p) (cubic D x p) x := by
  have h := axialZ_d D p x
  convert! ((h.mul h).mul (mode_d D p x 2)).sub (mode_d D p x 1) using 1
  simp only [cubic,Pi.mul_apply,ContinuousMap.mul_apply,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
    smul_eq_mul]
  ring

lemma base_mode (x : ℝ) : mode D 0 x = (-I) • nearby D x I := by
  apply ContinuousMap.ext
  intro p
  change radialMode 0 (distFlow D x p) = -I *
    (exp (I*↑(dist (x • axis.val) (D.surface p))) / ↑(dist (x • axis.val) (D.surface p)))
  rw [show dist (x • axis.val) (D.surface p) = distFlow D x p from dist_eq_norm ..,
    radialMode,ric_wave,blade,pow_one]
  ring

lemma jets (x : ℝ) :
    orbit (mode D 0 x) ∈ attainable D ∧ orbit (dipole D x) ∈ attainable D ∧
    orbit (quad D x) ∈ attainable D ∧ orbit (cubic D x) ∈ attainable D := by
  have a (t) : orbit (mode D 0 t) ∈ attainable D := by
    rw [base_mode,map_smul]
    exact (attainable D).smul_mem _ (monopoles_attainable D _)
  have b := derive D (mode D 0) (dipole D) (fun x p => mode_d D p x 0) a
  have c := derive D _ _ (dipole_d D) b
  exact ⟨a x,b x,c x,derive D _ _ (quad_d D) c x⟩

end Duality
end Toroidal
end SingleWave.Physics

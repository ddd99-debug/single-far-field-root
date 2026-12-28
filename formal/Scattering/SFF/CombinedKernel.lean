import SFF.Superpose
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

def fourPi : ℂ := 4 * Real.pi
def phi (x y : Space) : ℂ := exp (I*radial y x)/(fourPi*radial y x)
def combined (y ν : Space) : Wave := (I/fourPi) • multipole y 1 (axial y ν)
  + fourPi⁻¹ • multipole y 0 unitMode
def combinedChart (y ν : Space) := (I/fourPi) • profile y 1 (axial 0 ν)
  + fourPi⁻¹ • profile y 0 unitMode

lemma phi_mono (x y : Space) : phi x y = (I/fourPi) * multipole y 0 unitMode x := by
  simp only [phi,radial,multipole,unitMode,lift,Function.comp_apply,Pi.mul_apply,
    radialMode,ric_wave,blade]
  simp only [one_mul,Nat.zero_add,pow_one]
  linear_combination exp (I*R y x)/(fourPi*R y x)*I_sq

lemma phi_eq (x : Space) : phi x = (I/fourPi) • lift x (radialMode 0) := by
  funext y
  rw [show phi x y = phi y x by simp [phi,radial,R,norm_sub_rev x y],phi_mono]
  simp [multipole,unitMode]

lemma phi_normal {x y : Space} (hx : x ≠ y) (ν : Space) :
    fderiv ℝ (phi x) y ν = (I/fourPi)*multipole y 1 (axial y ν) x := by
  rw [phi_eq,fderiv_const_smul (((polar 0).regular hx.symm).differentiableAt (by norm_num)),
    smul_apply,smul_eq_mul]
  change (I/fourPi) * slope _ _ _ = _
  rw [lift_slope hx.symm ((polar 0).first _ (rn hx.symm)),radial_d hx.symm]
  have t : R x y = R y x := norm_sub_rev y x
  simp only [radial,t,modeD,multipole,lift,Function.comp_apply,Pi.mul_apply,
    axial,radialMode,← neg_sub x y,inner_neg_right,real_inner_comm ν,ofReal_neg]
  ring

theorem kernel_eq {x y : Space} (hx : x ≠ y) (ν : Space) :
    combined y ν x = fderiv ℝ (phi x) y ν - I*phi x y := by
  simp only [combined,Pi.add_apply,Pi.smul_apply,smul_eq_mul,phi_normal hx,phi_mono]
  linear_combination (multipole y 0 unitMode x/fourPi)*I_sq

theorem kernel_pde {x y : Space} (hx : x ≠ y) (ν : Space) :
    Helmholtz 1 (combined y ν) x :=
  pde_lin (multipole_pde (solid_linear y ν) hx) (multipole_pde (solid_zero y) hx) _ _

theorem kernel_chart {y : Space} {B : ℝ} (b : ‖y‖ ≤ B) (ν : Space) :
    Chart (combined y ν) (combinedChart y ν) (scale B) :=
  ((zonal₁ y ν).chart b).lin ((zonal₀ y).chart b) _ _

theorem kernel_wave (y ν : Space) :
    ExteriorWave 1 {y} (combined y ν) (patternAt (combinedChart y ν)) :=
  off_source (fun _ hx => kernel_pde hx ν) (kernel_chart (le_refl _) ν)

end SingleWave.Physics

import SFF.TorusArray
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal

def cyl (r t : ℝ) (a : Turn) := r • edir a + t • axis.val

lemma edir_dot (a b : Turn) :
    inner ℝ (edir a) (edir b) = cs a*cs b+sn a*sn b := by
  simp only [edir,inner_add_left,real_inner_smul_left,EuclideanSpace.inner_single_left]
  simp

lemma edir_rot (a b u : Turn) :
    inner ℝ (edir (a+u)) (edir (b+u)) = inner ℝ (edir a) (edir b) := by
  rw [edir_dot,edir_dot]
  have h := circle_id u
  simp only [cs,sn,AddCircle.toCircle_add,Circle.coe_mul,mul_re,mul_im] at h ⊢
  linear_combination (((AddCircle.toCircle a:ℂ).re) * ((AddCircle.toCircle b:ℂ).re) +
    ((AddCircle.toCircle a:ℂ).im) * ((AddCircle.toCircle b:ℂ).im)) * h

lemma cyl_dot (r t s z : ℝ) (a b : Turn) :
    inner ℝ (cyl r t a) (cyl s z b) = r*s*inner ℝ (edir a) (edir b)+t*z := by
  have f : inner ℝ (edir a) axis.val = 0 := by rw [real_inner_comm,edir_perp]
  simp only [cyl,inner_add_left,inner_add_right,real_inner_smul_left,real_inner_smul_right,
    f,edir_perp,real_inner_self_eq_norm_sq,axis.property]
  ring

lemma cyl_sq (r t : ℝ) (a : Turn) : ‖cyl r t a‖^2 = r^2+t^2 := by
  rw [← real_inner_self_eq_norm_sq,cyl_dot,real_inner_self_eq_norm_sq,edir_unit]
  ring

lemma chord (r t s z : ℝ) (a b : Turn) :
    R (cyl s z b) (cyl r t a)^2 =
      (r-s)^2+(t-z)^2+2*r*s*(1-inner ℝ (edir a) (edir b)) := by
  rw [R,norm_sub_sq_real,cyl_sq,cyl_sq,cyl_dot]
  ring

lemma cyl_dist (r t s z : ℝ) (a b u : Turn) :
    R (cyl s z (b+u)) (cyl r t (a+u)) = R (cyl s z b) (cyl r t a) := by
  apply (sq_eq_sq₀ (show 0 ≤ R _ _ from norm_nonneg _) (show 0 ≤ R _ _ from norm_nonneg _)).mp
  rw [chord,chord,edir_rot]

lemma cyl_kernel (r t s z c d : ℝ) (a b u : Turn) :
    combined (cyl s z (b+u)) (cyl c d (b+u)) (cyl r t (a+u)) =
      combined (cyl s z b) (cyl c d b) (cyl r t a) := by
  have f : inner ℝ (cyl c d (b+u)) (cyl r t (a+u)-cyl s z (b+u)) =
       inner ℝ (cyl c d b) (cyl r t a-cyl s z b) := by
    simp only [inner_sub_right,cyl_dot,edir_rot]
  simp only [combined,Pi.smul_apply,Pi.add_apply,multipole,Pi.mul_apply,unitMode,axial,
    lift,Function.comp_apply,cyl_dist,f]

lemma plane_cyl (r t : ℝ) (a : Turn) : plane 1 axis (cyl r t a) = exp (I*t) := by
  simp [plane,cyl,components]

end Toroidal
end SingleWave.Physics

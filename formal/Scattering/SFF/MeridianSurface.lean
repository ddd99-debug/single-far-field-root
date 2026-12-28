import SFF.LayerWave
import SFF.DiskFredholm
import SFF.Materials
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal

abbrev Turn := AddCircle (1:ℝ)
abbrev Pair := Turn × Turn
def cs (a : Turn) := ((AddCircle.toCircle a : Circle) : ℂ).re
def sn (a : Turn) := ((AddCircle.toCircle a : Circle) : ℂ).im
lemma circle_id (a : Turn) : cs a ^ 2 + sn a ^ 2 = 1 := by
  have h := Complex.sq_norm (AddCircle.toCircle a : ℂ)
  rw [Circle.norm_coe,one_pow,normSq_apply] at h
  simpa [cs,sn,sq] using h.symm

lemma cs_lower (a : Turn) : -1 ≤ cs a := by
  have h := abs_re_le_norm (AddCircle.toCircle a : ℂ)
  rw [Circle.norm_coe] at h
  exact (abs_le.mp h).1

lemma full_turn (c s : ℝ) (h : c^2+s^2=1) : ∃ a, cs a = c ∧ sn a = s := by
  have p : ‖(⟨c,s⟩ : ℂ)‖ = 1 := by
    have e := Complex.sq_norm (⟨c,s⟩ : ℂ)
    rw [normSq_apply] at e
    change _ = c*c+s*s at e
    nlinarith [norm_nonneg (⟨c,s⟩ : ℂ)]
  obtain ⟨a,ha⟩ := (AddCircle.homeomorphCircle (one_ne_zero : (1:ℝ) ≠ 0)).surjective
    (⟨_,mem_sphere_zero_iff_norm.mpr p⟩ : Circle)
  rw [AddCircle.homeomorphCircle_apply] at ha
  have e : (AddCircle.toCircle a : ℂ) = ⟨c,s⟩ := congrArg Subtype.val ha
  exact ⟨a,congrArg re e,congrArg im e⟩

@[fun_prop] lemma cs_c : Continuous cs :=
  continuous_re.comp (continuous_subtype_val.comp AddCircle.continuous_toCircle)
@[fun_prop] lemma sn_c : Continuous sn :=
  continuous_im.comp (continuous_subtype_val.comp AddCircle.continuous_toCircle)

def edir (b : Turn) : Space :=
  cs b • EuclideanSpace.single 0 1 + sn b • EuclideanSpace.single 1 1

@[fun_prop] lemma edir_c : Continuous edir := by unfold edir;fun_prop

lemma edir_perp (b : Turn) : inner ℝ axis.val (edir b) = 0 := by
  simp [axis,edir,EuclideanSpace.inner_single_left]
lemma edir_unit (b : Turn) : ‖edir b‖ = 1 := by
  have h : inner ℝ (edir b) (edir b) = 1 := by
    simp only [edir,inner_add_left,real_inner_smul_left,EuclideanSpace.inner_single_left]
    simp [← sq,circle_id]
  rw [real_inner_self_eq_norm_sq] at h
  nlinarith [norm_nonneg (edir b)]

def rho (M h : ℝ) (a : Turn) := M + h * cs a
def point (M h z : ℝ) (p : Pair) : Space :=
  rho M h p.1 • edir p.2 + (z + h*sn p.1) • axis.val
def normal (p : Pair) : Space := cs p.1 • edir p.2 + sn p.1 • axis.val
def area (M h : ℝ) (p : Pair) : ℝ := (2*Real.pi)^2 * h * rho M h p.1
def level (M z : ℝ) (x : Space) :=
  (‖x - (inner ℝ axis.val x) • axis.val‖ - M)^2 + (inner ℝ axis.val x - z)^2

@[fun_prop] lemma point_c (M h z : ℝ) : Continuous (point M h z) := by unfold point rho;fun_prop
@[fun_prop] lemma normal_c : Continuous normal := by unfold normal;fun_prop
@[fun_prop] lemma area_c (M h : ℝ) : Continuous (area M h) := by unfold area rho;fun_prop
lemma level_c (M z : ℝ) : Continuous (level M z) := by unfold level;fun_prop

lemma components (r t : ℝ) (b : Turn) :
    inner ℝ axis.val (r • edir b + t • axis.val) = t := by
  simp [inner_add_right,real_inner_smul_right,edir_perp,axis.property]
lemma level_cyl {r : ℝ} (hr : 0 < r) (t M z : ℝ) (b : Turn) :
    level M z (r • edir b + t • axis.val) = (r-M)^2+(t-z)^2 := by
  rw [level,components,add_sub_cancel_right,norm_smul,Real.norm_eq_abs,abs_of_pos hr,
    edir_unit,mul_one]

lemma norm_normal (p : Pair) : ‖normal p‖ = 1 := by
  have a : inner ℝ (normal p) (normal p) = 1 := by
    have f : inner ℝ (edir p.2) axis.val = 0 := by rw [real_inner_comm,edir_perp]
    simp only [normal,inner_add_left,inner_add_right,real_inner_smul_left,real_inner_smul_right,
      edir_perp,f]
    simp [edir_unit,axis.property,← sq,circle_id]
  rw [real_inner_self_eq_norm_sq] at a
  nlinarith [norm_nonneg (normal p)]

end Toroidal
end SingleWave.Physics

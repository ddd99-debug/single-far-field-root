import SFF.AngularDisk
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open scoped ComplexConjugate
namespace Collar

lemma cos_bound {z : ℂ} (h : ‖z‖ ≤ 1/4) : ‖1 - cos z‖ ≤ 1/4 := by
  have q := norm_exp_sub_one_sub_id_le (x:=z*I)
    (by rw [norm_mul,norm_I,mul_one]; linarith)
  have t := norm_exp_sub_one_sub_id_le (x:=-z*I)
    (by rw [norm_mul,norm_I,mul_one,norm_neg];linarith)
  rw [norm_mul,norm_I,mul_one] at q
  rw [norm_mul,norm_I,mul_one,norm_neg] at t
  rw [norm_sub_rev,cos,show (exp (z*I)+exp (-z*I))/2 - 1 =
    ((exp (z*I)-1-z*I)+(exp (-z*I)-1- -z*I))/2 by ring,norm_div,norm_ofNat]
  apply (div_le_iff₀ (by norm_num : (0:ℝ)<2)).mpr
  refine (norm_add_le ..).trans ?_
  nlinarith [norm_nonneg z]

def drift (x : ℂ) := x - sin x
lemma drift_lip {x y : ℂ} (hx : ‖x‖ ≤ 1/4) (hy : ‖y‖ ≤ 1/4) :
    ‖drift y - drift x‖ ≤ (1/4)*‖y-x‖ := by
  have d : ∀ z : ℂ, HasDerivAt drift (1-cos z) z :=
    fun z => (hasDerivAt_id' z).sub (Complex.hasDerivAt_sin z)
  apply (convex_closedBall (0:ℂ) (1/4)).norm_image_sub_le_of_norm_deriv_le
    (fun z _ => (d z).differentiableAt) _ (by simpa using hx) (by simpa using hy)
  intro z hz
  rw [(d z).deriv]
  exact cos_bound (by simpa using hz)

def project (u : ℝ) (z w : ℂ) := ((z+w) + ↑(10*u)*I*(z-w))/2
lemma project_real (u : ℝ) (z : ℂ) : project u z (conj z) = ↑(eliminate u z) := by
  apply Complex.ext <;> simp [project,eliminate,div_ofNat_re,div_ofNat_im]
  ring

lemma project_norm {u : ℝ} (hu : u ∈ parameter) (z w : ℂ) :
    ‖project u z w‖ ≤ ‖z‖ + ‖w‖ := by
  have h : |10*u| ≤ 1 := abs_le.mpr ⟨by linarith [hu.1],by linarith [hu.2]⟩
  rw [project,norm_div,norm_ofNat]
  apply (div_le_iff₀ (by norm_num : (0:ℝ)<2)).mpr
  refine (norm_add_le ..).trans ?_
  rw [norm_mul,norm_mul,norm_real,Real.norm_eq_abs,norm_I,mul_one]
  linarith [norm_add_le z w,norm_sub_le z w,
    mul_le_of_le_one_left (norm_nonneg (z-w)) h]

lemma shifted_norm {s : ℝ} (hs : s = a ∨ s = b) {x : ℂ} (hx : ‖x‖ ≤ 1/4) :
    ‖(s:ℂ)+x‖ ≤ 8 := by
  refine (norm_add_le ..).trans ?_
  rw [norm_real,Real.norm_eq_abs]
  rcases hs with rfl|rfl
  · rw [abs_of_pos a_pos];linarith [boundsA.2]
  rw [abs_of_pos b_pos];linarith [boundsB.2]

end Collar

end Deform
end Central
end SingleWave.Physics

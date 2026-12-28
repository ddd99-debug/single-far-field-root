import SFF.LocalRays
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def eliminate (u : ℝ) (z : ℂ) : ℝ := z.re - 10*u*z.im

variable {u L s : ℝ} {v : Modes}
lemma pi_bound (hu : u ∈ parameter) (z : ℂ) : |eliminate u z| ≤ 2 * ‖z‖ := by
  have j : |10*u| ≤ 1 := abs_le.mpr ⟨by linarith [hu.1],by linarith [hu.2]⟩
  refine (abs_sub _ _).trans ?_
  rw [abs_mul,two_mul]
  exact add_le_add (abs_re_le_norm z)
    ((mul_le_of_le_one_left (abs_nonneg _) j).trans (abs_im_le_norm z))

def damp (x : ℝ) := x - Real.sin x
def zone : Set ℝ := Icc (-1/4) (1/4)

lemma zone_iff {x : ℝ} : x ∈ zone ↔ |x| ≤ 1/4 := by simp [zone,abs_le,neg_div]

lemma damp_lip {x y : ℝ} (hx : x ∈ zone) (hy : y ∈ zone) :
    |damp y-damp x| ≤ 1/4 * |y-x| := by
  have d : ∀ t : ℝ, HasDerivAt damp (1-Real.cos t) t :=
    fun t => (hasDerivAt_id' t).sub (Real.hasDerivAt_sin t)
  simp only [← Real.norm_eq_abs]
  apply (convex_Icc _ _).norm_image_sub_le_of_norm_deriv_le
    (fun t _ => (d t).differentiableAt) _ hx hy
  intro t ht
  rw [(d t).deriv,Real.norm_eq_abs]
  have g := Real.abs_cos_sub_cos_le 0 t
  rw [Real.cos_zero,zero_sub,abs_neg] at g
  exact g.trans (zone_iff.mp ht)

def update (L u s : ℝ) (v : Modes) (θ : Direction) (x : ℝ) :=
  damp x + eliminate u (amp L v θ (s+x))

lemma shifted {x : ℝ} (hs : s = a ∨ s = b) (hx : x ∈ zone) : s+x ∈ Ioo 0 8 := by
  rcases hs with rfl|rfl <;> constructor <;>
    linarith [hx.1,hx.2,boundsA.1,boundsA.2,boundsB.1,boundsB.2]

lemma norm_shift {x : ℝ} (hs : s = a ∨ s = b) (hx : x ∈ zone) :
    ‖((s:ℂ)+x)‖ ≤ 8 := by
  rw [← ofReal_add,norm_real,Real.norm_eq_abs,abs_of_pos (shifted hs hx).1]
  exact (shifted hs hx).2.le

variable (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)
include hl hu hs

lemma into (hv : Small v) (θ : Direction) {x : ℝ} (hx : x ∈ zone) :
    update L u s v θ x ∈ zone := by
  have t := damp_lip (x:=0) (by norm_num [zone]) hx
  simp only [damp,Real.sin_zero,sub_zero] at t
  have b := (amp_bound hl v θ
    ((norm_shift hs hx).trans (by norm_num : (8:ℝ) ≤ 10))).trans hv
  rw [zone_iff,update]
  refine (abs_add_le ..).trans ?_
  unfold damp
  linarith [pi_bound hu (amp L v θ (s+x)),zone_iff.mp hx]

lemma contraction (hv : Small v) (θ : Direction) {x y : ℝ} (hx : x ∈ zone) (hy : y ∈ zone) :
    |update L u s v θ y - update L u s v θ x| ≤ 1/2 * |y-x| := by
  have a := regular_lipschitz hl v θ (norm_shift hs hx) (norm_shift hs hy)
  rw [add_sub_add_left_eq_sub,← ofReal_sub,norm_real,Real.norm_eq_abs] at a
  have b := a.trans (mul_le_mul_of_nonneg_right hv (abs_nonneg _))
  have e (z w : ℂ) : eliminate u z - eliminate u w = eliminate u (z-w) := by
    simp [eliminate];ring
  rw [update,update,add_sub_add_comm,e]
  refine (abs_add_le ..).trans ?_
  linarith [damp_lip hx hy,pi_bound hu (amp L v θ (s+y)-amp L v θ (s+x)),abs_nonneg (y-x)]

end Deform
end Central
end SingleWave.Physics

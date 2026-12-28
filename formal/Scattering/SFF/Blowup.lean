import SFF.ExteriorCollar
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

def offsetP (u : ℝ × Pair) (x : Flat) := u.2 + wrap (u.1 • x)
def tilt (t r : ℝ) := (Real.pi*r*Real.sinc (Real.pi*(t*r)))^2
def denom (M h : ℝ) (u : ℝ × Pair) (x : Flat) :=
  1 + 4*(h+u.1)*h*tilt u.1 x.1 +
  4*rho M (h+u.1) u.2.1 * rho M h (offsetP u x).1 * tilt u.1 x.2

lemma loss_offset (a : Turn) (t r : ℝ) : loss a (a + ↑(t*r)) = 2*t^2*tilt t r := by
  have h := edir_rot 0 ((t*r:ℝ):Turn) a
  rw [zero_add,add_comm _ a,edir_dot 0,cs_zero,sn_zero,one_mul,zero_mul,
      add_zero,cos_turn,Real.cos_two_mul] at h
  rw [loss,h]
  have s : Real.pi*(t*r)*Real.sinc (Real.pi*(t*r)) = Real.sin (Real.pi*(t*r)) := by
    by_cases e : Real.pi*(t*r) = 0
    · simp [e]
    · rw [Real.sinc_of_ne_zero e,mul_div_cancel₀ _ e]
  have j := Real.sin_sq_add_cos_sq (Real.pi*(t*r))
  rw [← s] at j
  unfold tilt
  linear_combination -2*j

lemma blowup_sq (M h z : ℝ) (u : ℝ × Pair) (x : Flat) :
    sep M h z u.1 u.2 (offsetP u x) ^ 2 = u.1^2 * denom M h u x := by
  rw [sep_sq,denom]
  rw [show loss u.2.1 (offsetP u x).1 = _ from loss_offset u.2.1 u.1 x.1,
    show loss u.2.2 (offsetP u x).2 = _ from loss_offset u.2.2 u.1 x.2]
  ring

@[fun_prop] lemma off_c (x : Flat) : Continuous (fun u => offsetP u x) :=
  continuous_snd.add (wrap_c.comp (continuous_fst.smul continuous_const))
@[fun_prop] lemma off_fixed (u : ℝ × Pair) : Continuous (offsetP u) :=
  by unfold offsetP;have := wrap_c;fun_prop

lemma denom_c (M h : ℝ) (x : Flat) : Continuous (fun u => denom M h u x) := by
  unfold denom rho tilt
  have t := Real.continuous_sinc
  fun_prop

lemma denom_fixed (M h : ℝ) (u : ℝ × Pair) : Continuous (denom M h u) := by
  unfold denom rho tilt
  have t := Real.continuous_sinc
  fun_prop

lemma off_zero (p : Pair) (x : Flat) : offsetP (0,p) x = p := by simp [offsetP,wrap]
lemma denom_zero (M h : ℝ) (p : Pair) (x : Flat) :
    denom M h (0,p) x =
      1+((2*Real.pi*h)*x.1)^2+((2*Real.pi*rho M h p.1)*x.2)^2 := by
  simp only [denom,off_zero,tilt,add_zero,zero_mul,mul_zero,Real.sinc_zero]
  ring

lemma dist_offset (a : Turn) {r : ℝ} (s : r ∈ Ioc (-1/2:ℝ) (-1/2+1)) :
    dist a (a+↑r) = |r| := by
  rw [dist_eq_norm,show a-(a+(r:Turn)) = -(r:Turn) by abel,norm_neg]
  exact (AddCircle.norm_coe_eq_abs_iff _ one_ne_zero).mpr
    (abs_le.mpr ⟨by norm_num;linarith [s.1],by norm_num;linarith [s.2]⟩)

variable {M h : ℝ} (hp : 0 < h) (mr : h < M)
include hp mr in
lemma lower_denom {u : ℝ × Pair} (ht : 0 < u.1) (b : u.1 < reach M h/2)
    {x : Flat} (hx : u.1 • x ∈ window) :
    1+(2*reach M h*x.1)^2+(2*reach M h*x.2)^2 ≤ denom M h u x := by
  have g := sep_lower hp mr ht.le b 0 u.2 (offsetP u x)
  rw [blowup_sq,show dist u.2.1 (offsetP u x).1 = |u.1*x.1| from dist_offset _ hx.1,
    show dist u.2.2 (offsetP u x).2 = |u.1*x.2| from dist_offset _ hx.2,sq_abs,sq_abs] at g
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos ht)
  exact le_trans (le_of_eq (by ring)) g

end Jump
end Toroidal
end SingleWave.Physics

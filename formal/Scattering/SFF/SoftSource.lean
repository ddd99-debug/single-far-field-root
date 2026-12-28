import SFF.OrbitAverage
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

def signal (x y : Space) := exp (I * ↑(dist x y))
def fundamental (x y : Space) := signal x y * ↑(dist x y)⁻¹
def soft (n : ℕ) (x y : Space) := signal x y * ↑((n:ℝ)/(1+n*dist x y))

lemma signal_unit (x y) : ‖signal x y‖ = 1 := by
  rw [signal,mul_comm,norm_exp_ofReal_mul_I]

lemma decay {c t : ℝ} (hc : 0 < c) (mc : c ≤ 1) (ht : 0 < t)
    (x y : Space) (h : c*t ≤ dist x y) (n : ℕ) :
    ‖fundamental x y - soft n x y‖ ≤ (c*c)⁻¹ * (t⁻¹/(1+n*t)) := by
  have p := (mul_pos hc ht).trans_le h
  have a : 0 < 1+n*dist x y := by positivity
  have e : (dist x y)⁻¹ - n/(1+n*dist x y) = (dist x y * (1+n*dist x y))⁻¹ := by
    field_simp
    ring
  rw [fundamental,soft,← mul_sub,norm_mul,signal_unit,one_mul,← ofReal_sub,e,
    norm_real,Real.norm_eq_abs,abs_of_pos (by positivity : 0 < (dist x y*(1+n*dist x y))⁻¹),
    div_eq_mul_inv,← mul_inv,← mul_inv]
  apply (inv_le_inv₀ (by positivity) (by positivity)).mpr
  have k : c*(1+n*t) ≤ 1+n*dist x y := by nlinarith [mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α:=ℝ) n)]
  convert! mul_le_mul h k (by positivity) p.le using 1
  ring

lemma surface_c : Continuous D.surface := continuous_prod_of_discrete_left.mpr fun i => point_c (D.M i) (D.h i) (D.z i)

def smoothTest (n : ℕ) : C(Space,TestSpace N) :=
  ContinuousMap.curry (⟨fun p => soft n p.1 (D.surface p.2),by
    have a := surface_c D
    unfold soft signal
    fun_prop (disch:=intro;positivity)⟩ : C(Space × Param N,ℂ))

def rawTest (x : Space) (hx : x ∉ frontier D.body) : TestSpace N :=
  ⟨fun p => fundamental x (D.surface p),by
    have a := surface_c D
    have t (p) : dist x (D.surface p) ≠ 0 :=
      dist_ne_zero.mpr fun e => hx (D.support ▸ mem_range.mpr ⟨p,e.symm⟩)
    unfold fundamental signal
    fun_prop (disch:=intro;apply ofReal_ne_zero.mpr;exact t _)⟩

end Duality
end Toroidal
end SingleWave.Physics

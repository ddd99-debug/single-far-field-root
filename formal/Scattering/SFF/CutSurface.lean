import SFF.TailIntegral
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

def thin (n : ℕ) (W : Pair → Pair → ℂ) (p q : Pair) :=
  W p q / ↑(1 + n*dist q p : ℝ)

variable {W : Pair → Pair → ℂ} (w : Weak W) {C : ℝ}
    (c : 0 ≤ C) (b : ∀ p q, ‖W p q‖ ≤ C * major p q)

include b in
lemma thin_bound (n : ℕ) (p q) : ‖thin n W p q‖ ≤ C * tail n p q := by
  rw [thin,norm_div,norm_real,Real.norm_eq_abs,abs_of_pos (by positivity : (0:ℝ)<1+n*dist q p),
    tail,← mul_div_assoc]
  exact div_le_div_of_nonneg_right (b p q) (by positivity)

include w in
lemma thin_weak (n : ℕ) : Weak (thin n W) := by
  obtain ⟨C,h,b⟩ := w.bound
  refine ⟨fun p q e => (w.continuous p q e).div ?_ ?_,C,h,fun p q =>
    (thin_bound b n p q).trans (mul_le_mul_of_nonneg_left (tail_le ..) h)⟩
  · exact continuous_ofReal.continuousAt.comp
      (f:=fun t : Pair × Pair => 1+n*dist t.2 t.1) (by fun_prop)
  exact ofReal_ne_zero.mpr (by positivity)

include b c in
lemma far_bound (n : ℕ) (p q) : ‖W p q - thin n W p q‖ ≤ C * n := by
  have a : (0:ℝ) < 1+n*dist q p := by positivity
  have e : W p q - thin n W p q =
      W p q * (↑(n*dist q p : ℝ)) / ↑(1+n*dist q p : ℝ) := by
    have k := ofReal_ne_zero.mpr a.ne'
    rw [thin]
    field_simp
    push_cast
    ring
  rw [e,norm_div,norm_mul,norm_real,norm_real,Real.norm_eq_abs,Real.norm_eq_abs,
    abs_of_pos a,abs_of_nonneg (by positivity : (0:ℝ)≤n*dist q p)]
  refine (div_le_self (by positivity) (by simp;positivity)).trans ?_
  by_cases h : q = p
  · subst q;simp;positivity
  refine (mul_le_mul_of_nonneg_right (b p q) (by positivity)).trans_eq ?_
  unfold major
  have := dist_ne_zero.mpr h
  field_simp

end Duality
end Toroidal
end SingleWave.Physics

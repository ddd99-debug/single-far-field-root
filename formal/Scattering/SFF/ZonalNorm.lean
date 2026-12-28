import SFF.ZonalODE
noncomputable section
open Set Filter Topology MeasureTheory
namespace SingleWave.Zonal
open Seed

lemma raise (n : ℕ) (x : ℝ) :
    x * leg n x = ((n:ℝ)+1)/(2*n+1) * leg (n+1) x + (n:ℝ)/(2*n+1) * leg (n-1) x := by
  cases n with
  | zero => simp [leg]
  | succ n =>
    rw [leg_step]
    push_cast
    ring_nf

lemma pair_step (n m : ℕ) :
    (∫ x in Icc (-1:ℝ) 1, x * leg n x * leg m x) =
      ((n:ℝ)+1)/(2*n+1) * pair (n+1) m + (n:ℝ)/(2*n+1) * pair (n-1) m := by
  simp_rw [raise n,add_mul,mul_assoc]
  unfold pair
  rw [integral_add, integral_const_mul,integral_const_mul]
  · exact (continuous_const.mul ((leg_cont _).mul (leg_cont _))).continuousOn.integrableOn_Icc
  · exact (continuous_const.mul ((leg_cont _).mul (leg_cont _))).continuousOn.integrableOn_Icc

lemma pair_diag (n : ℕ) : pair n n = 2/(2*(n:ℝ)+1) := by
  induction n with
  | zero => norm_num [pair,leg,Measure.real,Real.volume_Icc]
  | succ n ih =>
    have e : (∫ x in Icc (-1:ℝ) 1, x * leg n x * leg (n+1) x) =
        ∫ x in Icc (-1:ℝ) 1, x * leg (n+1) x * leg n x :=
      integral_congr_ae (ae_of_all _ fun x => mul_right_comm ..)
    rw [pair_step,pair_step,ortho (show n-1 ≠ n+1 by omega),
      ortho (show n+1+1 ≠ n by omega),Nat.add_sub_cancel,ih] at e
    push_cast at e ⊢
    field_simp at e ⊢
    apply mul_left_cancel₀ (by positivity : (n:ℝ)+1 ≠ 0)
    linear_combination e

theorem monomial_moment (n m : ℕ) (c : ℂ) :
    moment (fun x => c * leg m x) n = if m = n then c else 0 := by
  unfold moment
  simp_rw [mul_assoc,← Complex.ofReal_mul]
  rw [integral_const_mul,integral_complex_ofReal (f := fun x => leg m x * leg n x)]
  change _ • (c * ((pair m n:ℝ):ℂ)) = _
  split_ifs with h
  · subst m
    rw [pair_diag,Complex.real_smul]
    push_cast
    have a : (2*(n:ℂ)+1) ≠ 0 := by exact_mod_cast (by positivity : (2*(n:ℝ)+1) ≠ 0)
    field_simp
  · simp [ortho h]

end SingleWave.Zonal

import SFF.ZonalNorm
import Mathlib.Topology.ContinuousMap.Weierstrass
noncomputable section
open Set Filter Topology MeasureTheory
namespace SingleWave.Zonal
open Seed

abbrev unit := Icc (-1:ℝ) 1

variable {f : ℝ → ℝ} (hf : ContinuousOn f unit)
  (z : ∀ n, (∫ x in unit, f x * leg n x) = 0)

include hf z in
lemma killed (p : Polynomial ℝ) : (∫ x in unit, f x * p.eval x) = 0 := by
  have powers (j : ℕ) : ∀ n : ℕ, (∫ x in unit, (f x * x^j)*leg n x) = 0 := by
    induction j with
    | zero => simpa using z
    | succ j ih =>
      intro n
      have eq (x : ℝ) : f x * x^(j+1) * leg n x =
          ((n:ℝ)+1)/(2*n+1) * (f x * x^j * leg (n+1) x) +
          (n:ℝ)/(2*n+1) * (f x * x^j * leg (n-1) x) := by
        rw [pow_succ, mul_assoc, mul_assoc (x^j), raise n]
        ring
      have int (a : ℝ) (i : ℕ) : IntegrableOn
          (fun x => a * (f x * x^j * leg i x)) unit :=
        (continuousOn_const.mul ((hf.mul (continuous_id.pow j).continuousOn).mul
          (leg_cont i).continuousOn)).integrableOn_Icc
      simp_rw [eq]
      rw [integral_add (int _ _) (int _ _),integral_const_mul,integral_const_mul,ih,ih]
      ring
  induction p using Polynomial.induction_on' with
  | add p q a b =>
    simp_rw [Polynomial.eval_add,mul_add]
    rw [integral_add,a,b,add_zero]
    · exact (hf.mul p.continuous.continuousOn).integrableOn_Icc
    · exact (hf.mul q.continuous.continuousOn).integrableOn_Icc
  | monomial n a =>
    have q := powers n 0
    simp only [leg,mul_one] at q
    simp_rw [Polynomial.eval_monomial, mul_left_comm (f _) a]
    rw [integral_const_mul,q,mul_zero]

include hf z in
lemma unique_real : EqOn f 0 unit := by
  obtain ⟨M,hM⟩ := isCompact_Icc.exists_bound_of_continuousOn hf
  have nn : 0 ≤ M := (norm_nonneg _).trans (hM 0 (by norm_num [unit]))
  have E : (∫ x in unit, (f x)^2) = 0 := by
    apply le_antisymm _ (integral_nonneg fun x => sq_nonneg _)
    by_contra! hp
    let W := ∫ x in unit, (f x)^2
    let ε := W / (2*M+1)
    have pe : 0 < ε := div_pos hp (by positivity)
    obtain ⟨p,a⟩ := exists_polynomial_near_of_continuousOn _ _ _ hf ε pe
    have b : ‖∫ x in unit, f x ^ 2 - f x * p.eval x‖ ≤ M*ε*2 := by
      have u (x) (hx : x ∈ unit) : ‖f x ^ 2 - f x * p.eval x‖ ≤ M*ε := by
        rw [sq,← mul_sub,norm_mul,Real.norm_eq_abs (f x - _),abs_sub_comm]
        exact mul_le_mul (hM x hx) (a x hx).le (abs_nonneg _) nn
      have q := norm_setIntegral_le_of_norm_le_const (μ := volume)
        (f := fun x => f x ^ 2 - f x * p.eval x) isCompact_Icc.measure_lt_top u
      norm_num [unit,Measure.real,Real.volume_Icc] at q ⊢
      exact q
    have a1 : Integrable (fun x => f x ^ 2) (volume.restrict unit) :=
      (hf.pow 2).integrableOn_Icc
    have a2 : Integrable (fun x => f x * p.eval x) (volume.restrict unit) :=
      (hf.mul p.continuous.continuousOn).integrableOn_Icc
    rw [integral_sub a1 a2,killed hf z,sub_zero,Real.norm_eq_abs,abs_of_pos hp] at b
    have v : ε*(2*M+1) = W := div_mul_cancel₀ _ (by positivity)
    change W ≤ _ at b
    linarith
  have t := (integral_eq_zero_iff_of_nonneg (f := fun x => f x^2)
    (fun x => sq_nonneg _) (hf.pow 2).integrableOn_Icc).mp E
  exact Measure.eqOn_Icc_of_ae_eq volume (by norm_num) (t.mono (fun x h =>
    (sq_eq_zero_iff.mp h))) hf continuousOn_const

theorem determine {u v : ℝ → ℂ} (a : ContinuousOn u unit) (b : ContinuousOn v unit)
    (e : ∀ n : ℕ, moment u n = moment v n) : EqOn u v unit := by
  have component (T : ℂ →L[ℝ] ℝ) : EqOn (fun x => T (u x - v x)) 0 unit := by
    apply unique_real (T.continuous.comp_continuousOn (a.sub b))
    intro n
    have k := (Complex.continuous_ofReal.comp (leg_cont n)).continuousOn (s := unit)
    have q := e n
    unfold moment at q
    have j := (smul_right_injective ℂ (by positivity : ((2*(n:ℝ)+1)/2) ≠ 0)) q
    have t := T.integral_comp_comm
      (((a.mul k).integrableOn_Icc (μ := volume)).sub (b.mul k).integrableOn_Icc)
    simp only [Pi.mul_apply,Pi.sub_apply,Function.comp_apply] at t
    rw [integral_sub (f := fun x => u x * leg n x) (g := fun x => v x * leg n x) (a.mul k).integrableOn_Icc (b.mul k).integrableOn_Icc,j,
      sub_self,map_zero] at t
    apply Eq.trans _ t
    apply integral_congr_ae
    filter_upwards with x
    simp only [Function.comp_apply,Pi.sub_apply,← sub_mul]
    rw [mul_comm (T _),mul_comm _ (leg n x:ℂ),← Complex.real_smul,map_smul,smul_eq_mul]
  intro x hx
  apply sub_eq_zero.mp
  exact Complex.ext (component Complex.reCLM hx) (component Complex.imCLM hx)

end SingleWave.Zonal

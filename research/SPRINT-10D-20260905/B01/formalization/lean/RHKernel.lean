import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Analytic.Uniqueness
import Mathlib.Analysis.Analytic.Polynomial
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Topology.Algebra.Polynomial

/-!
# Exponential-polynomial kernel

FORMALIZATION_CLASS=KERNEL_ONLY.
Source: frozen C2_multipoles_v1/proof.md, lem:exponential_algebraic_germs,
equation (2), including the neighborhood-to-entire transition.

The local inverse, algebraic-extension, surface and scattering arguments remain
outside this module's scope.
-/

namespace RHKernel

open Filter Topology

/-- A complex polynomial on a ray is dominated by every decaying real exponential. -/
theorem polynomial_mul_exp_neg_tendsto (p : Polynomial ℂ) (a : ℂ)
    (b : ℝ) (hb : 0 < b) :
    Tendsto (fun t : ℝ => p.eval (a * (t : ℂ)) * (Real.exp (-b * t) : ℂ))
      atTop (𝓝 0) := by
  induction p using Polynomial.induction_on' with
  | monomial n c =>
      have hr : Tendsto (fun t : ℝ => t ^ n * Real.exp (-b * t)) atTop (𝓝 0) := by
        simpa only [Real.rpow_natCast] using
          tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero (n : ℝ) b hb
      have hc := Complex.continuous_ofReal.continuousAt.tendsto.comp hr
      have h := hc.const_mul (c * a ^ n)
      simpa [Polynomial.eval_monomial, mul_pow, mul_assoc] using h
  | add p q hp hq =>
      simpa only [Polynomial.eval_add, add_mul, add_zero] using hp.add hq

/-- A nonzero polynomial cannot tend to zero along a nonzero complex ray. -/
theorem polynomial_ray_not_tendsto_zero (p : Polynomial ℂ) (hp : p ≠ 0)
    (a : ℂ) (ha : a ≠ 0) :
    ¬ Tendsto (fun t : ℝ => p.eval (a * (t : ℂ))) atTop (𝓝 0) := by
  intro h
  by_cases hd : p.degree ≤ 0
  · have he := Polynomial.eq_C_of_degree_le_zero hd
    rw [he] at h
    simp only [Polynomial.eval_C, tendsto_const_nhds_iff] at h
    exact hp (he.trans (by simp [h]))
  · have ht : Tendsto (fun t : ℝ => ‖a * (t : ℂ)‖) atTop atTop := by
      simpa only [norm_mul, Complex.norm_real] using
        tendsto_norm_atTop_atTop.const_mul_atTop (norm_pos_iff.mpr ha)
    exact not_tendsto_nhds_of_tendsto_atTop
      (p.tendsto_norm_atTop (lt_of_not_ge hd) ht) 0 (by simpa using h.norm)

/-- No finite exponential-polynomial family with a nonzero last coefficient
can be identically zero on the complex plane. -/
theorem exponentialPolynomial_not_forall_eq_zero
    (k : ℝ) (hk : k ≠ 0) (m : ℕ) (p : Fin (m + 1) → Polynomial ℂ)
    (hp : p (Fin.last m) ≠ 0) :
    ¬ ∀ z : ℂ, (∑ j : Fin (m + 1),
      (p j).eval z * Complex.exp (Complex.I * (k : ℂ) * (j : ℂ) * z)) = 0 := by
  intro hzero
  let a : ℂ := (Complex.I * (k : ℂ))⁻¹
  have hik : Complex.I * (k : ℂ) ≠ 0 :=
    mul_ne_zero Complex.I_ne_zero (Complex.ofReal_ne_zero.mpr hk)
  have ha : a ≠ 0 := inv_ne_zero hik
  have hka : Complex.I * (k : ℂ) * a = 1 := mul_inv_cancel₀ hik
  have hexp (j : Fin (m + 1)) (t : ℝ) :
      Complex.exp (Complex.I * (k : ℂ) * (j : ℂ) * (a * (t : ℂ))) =
        (Real.exp ((j : ℝ) * t) : ℂ) := by
    rw [Complex.ofReal_exp]
    congr 1
    calc
      Complex.I * (k : ℂ) * (j : ℂ) * (a * (t : ℂ)) =
          (Complex.I * (k : ℂ) * a) * ((j : ℂ) * (t : ℂ)) := by ring
      _ = ((j : ℝ) * t : ℝ) := by simp [hka]
  have htop (t : ℝ) :
      (p (Fin.last m)).eval (a * (t : ℂ)) =
        -(∑ j : Fin m, (p j.castSucc).eval (a * (t : ℂ)) *
          (Real.exp (-((m : ℝ) - (j : ℝ)) * t) : ℂ)) := by
    have hx := congrArg (fun w : ℂ => w * (Real.exp (-(m : ℝ) * t) : ℂ))
      (hzero (a * (t : ℂ)))
    simp only [Finset.sum_mul, zero_mul, hexp] at hx
    have hmul (j : Fin (m + 1)) :
        (Real.exp ((j : ℝ) * t) : ℂ) * (Real.exp (-(m : ℝ) * t) : ℂ) =
          (Real.exp (-((m : ℝ) - (j : ℝ)) * t) : ℂ) := by
      rw [← Complex.ofReal_mul, ← Real.exp_add]
      congr 2
      ring
    simp_rw [mul_assoc, hmul] at hx
    rw [Fin.sum_univ_castSucc] at hx
    simp only [Fin.val_last, Fin.val_castSucc, sub_self, neg_zero, zero_mul,
      Real.exp_zero, Complex.ofReal_one, mul_one] at hx
    linear_combination hx
  have ht : Tendsto (fun t : ℝ => ∑ j : Fin m,
      (p j.castSucc).eval (a * (t : ℂ)) *
        (Real.exp (-((m : ℝ) - (j : ℝ)) * t) : ℂ)) atTop (𝓝 0) := by
    simpa only [Finset.sum_const_zero] using
      tendsto_finsetSum Finset.univ (fun (j : Fin m) _ =>
        polynomial_mul_exp_neg_tendsto (p j.castSucc) a ((m : ℝ) - (j : ℝ))
          (sub_pos.mpr (by exact_mod_cast j.isLt)))
  apply polynomial_ray_not_tendsto_zero (p (Fin.last m)) hp a ha
  simpa only [htop, neg_zero] using ht.neg

/-- The identity principle extends local vanishing of this entire function globally. -/
theorem exponentialPolynomial_eq_zero_of_eqOn
    (k : ℝ) (m : ℕ) (p : Fin (m + 1) → Polynomial ℂ)
    (U : Set ℂ) (hU : IsOpen U) (hne : U.Nonempty)
    (hzero : Set.EqOn (fun z : ℂ => ∑ j : Fin (m + 1),
      (p j).eval z * Complex.exp (Complex.I * (k : ℂ) * (j : ℂ) * z))
      (fun _ => 0) U) :
    ∀ z : ℂ, (∑ j : Fin (m + 1),
      (p j).eval z * Complex.exp (Complex.I * (k : ℂ) * (j : ℂ) * z)) = 0 := by
  have hf : AnalyticOnNhd ℂ (fun z : ℂ => ∑ j : Fin (m + 1),
      (p j).eval z * Complex.exp (Complex.I * (k : ℂ) * (j : ℂ) * z)) Set.univ := by
    intro z hz
    apply Finset.analyticAt_fun_sum
    intro j hj
    exact ((AnalyticOnNhd.eval_polynomial (p j)) z hz).mul
      ((analyticAt_const.mul analyticAt_id).cexp)
  obtain ⟨z₀, hz₀⟩ := hne
  have he := hf.eq_of_eventuallyEq (analyticOnNhd_const (v := (0 : ℂ)))
    (Filter.eventuallyEq_iff_exists_mem.mpr ⟨U, hU.mem_nhds hz₀, hzero⟩)
  exact fun z => congrFun he z

/-- The selected source kernel, including the neighborhood-to-entire transition.
This signature is protected by native inbox item I-0001. -/
theorem exponentialPolynomial_not_eqOn_zero
    (k : ℝ) (hk : k ≠ 0) (m : ℕ) (p : Fin (m + 1) → Polynomial ℂ)
    (hp : p (Fin.last m) ≠ 0) (U : Set ℂ) (hU : IsOpen U) (hne : U.Nonempty) :
    ¬ Set.EqOn (fun z : ℂ => ∑ j : Fin (m + 1),
      (p j).eval z * Complex.exp (Complex.I * (k : ℂ) * (j : ℂ) * z))
      (fun _ => 0) U := by
  intro hzero
  exact exponentialPolynomial_not_forall_eq_zero k hk m p hp
    (exponentialPolynomial_eq_zero_of_eqOn k m p U hU hne hzero)

end RHKernel

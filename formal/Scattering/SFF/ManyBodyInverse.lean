import Mathlib.Analysis.Normed.Operator.BoundedLinearMaps
import SFF.Inverse
noncomputable section
open Set Filter Topology
namespace SingleWave.Scattering

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
abbrev Op (E : Type) [NormedAddCommGroup E] [NormedSpace ℂ E] := E →L[ℂ] E

/-- A is the diagonal disk operator, T the full operator including
    interactions. The assumption is an error estimate before inversion. -/
structure Perturbation (A T : Op E) : Prop where
  disk : IsUnit A
  bound : ‖Ring.inverse A‖ * ‖T-A‖ ≤ 1/2

namespace Perturbation
variable {A T : Op E} (h : Perturbation A T)
include h

omit [CompleteSpace E] in
lemma error : ‖1 - Ring.inverse A * T‖ ≤ 1/2 := by
  have a : 1 - Ring.inverse A * T = -(Ring.inverse A * (T-A)) := by
    rw [mul_sub,Ring.inverse_mul_cancel _ h.disk,neg_sub]
  rw [a,norm_neg]
  exact (norm_mul_le ..).trans h.bound

lemma product : IsUnit (Ring.inverse A*T) := by
  simpa only [sub_sub_cancel] using
    isUnit_one_sub_of_norm_lt_one (h.error.trans_lt (by norm_num : (1:ℝ)/2 < 1))

lemma unit : IsUnit T := by
  have u := h.disk.mul h.product
  rwa [← mul_assoc,Ring.mul_inverse_cancel _ h.disk,one_mul] at u

theorem all_orders :
    HasSum (fun n : ℕ => (1 - Ring.inverse A*T)^n * Ring.inverse A) (Ring.inverse T) := by
  have g := (hasSum_geom_series_inverse _
    (h.error.trans_lt (by norm_num : (1:ℝ)/2 < 1))).mul_right (Ring.inverse A)
  rw [sub_sub_cancel] at g
  have e : Ring.inverse (Ring.inverse A*T) * Ring.inverse A = Ring.inverse T := by
    calc
      _ = (Ring.inverse (Ring.inverse A*T) * (Ring.inverse A*T)) * Ring.inverse T := by
        rw [mul_assoc _ (Ring.inverse A*T),mul_assoc (Ring.inverse A),
          Ring.mul_inverse_cancel _ h.unit,mul_one]
      _ = _ := by rw [Ring.inverse_mul_cancel _ h.product,one_mul]
  rwa [e] at g

theorem solves (y : E) : T (Ring.inverse T y) = y :=
  DFunLike.congr_fun (Ring.mul_inverse_cancel _ h.unit) y

theorem full_bound : ‖Ring.inverse T‖ ≤ 2*‖Ring.inverse A‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro y
  let x := Ring.inverse T y
  have e := ((1 - Ring.inverse A*T).le_opNorm x).trans
    (mul_le_mul_of_nonneg_right h.error (norm_nonneg _))
  change ‖x - Ring.inverse A (T x)‖ ≤ 1/2 * ‖x‖ at e
  rw [show T x = y from h.solves y] at e
  change ‖x‖ ≤ _
  linarith [(Ring.inverse A).le_opNorm y,norm_sub_norm_le x (Ring.inverse A y)]

theorem difference :
    ‖Ring.inverse T - Ring.inverse A‖ ≤ 2*‖Ring.inverse A‖^2 * ‖T-A‖ := by
  have e : Ring.inverse T - Ring.inverse A = -(Ring.inverse T * (T-A) * Ring.inverse A) := by
    rw [mul_sub,Ring.inverse_mul_cancel _ h.unit,sub_mul,one_mul,mul_assoc,
      Ring.mul_inverse_cancel _ h.disk,mul_one,neg_sub]
  rw [e,norm_neg]
  apply (norm_mul_le ..).trans
  apply le_trans (mul_le_mul_of_nonneg_right (norm_mul_le ..) (norm_nonneg _))
  exact (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right h.full_bound (norm_nonneg _)) (norm_nonneg _)).trans_eq (by ring)

theorem load_error (y : E) :
    ‖Ring.inverse T y - Ring.inverse A y‖ ≤ (2*‖Ring.inverse A‖^2 * ‖T-A‖)*‖y‖ :=
  ((Ring.inverse T - Ring.inverse A).le_opNorm y).trans
    (mul_le_mul_of_nonneg_right h.difference (norm_nonneg _))

omit h in
theorem varies {P : Type} [TopologicalSpace P] {U : Set P} {B : P → Op E} {f : P → E}
    (a : ContinuousOn B U) (b : ContinuousOn f U) (q : ∀ p ∈ U, Perturbation A (B p)) :
    ContinuousOn (fun p => Ring.inverse (B p) (f p)) U := by
  have c : ContinuousOn (fun p => Ring.inverse (B p)) U := by
    intro p hp
    have w : ContinuousAt Ring.inverse (B p) := by
      obtain ⟨u,e⟩ := (q p hp).unit
      rw [←e];exact NormedRing.inverse_continuousAt u
    exact w.comp_continuousWithinAt (a p hp)
  exact c.clm_apply b

end Perturbation
end SingleWave.Scattering

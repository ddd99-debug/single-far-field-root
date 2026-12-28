import Mathlib.Analysis.Normed.Operator.Banach
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Analysis.Normed.Ring.Units
import Mathlib.Analysis.Normed.Lp.lpSpace
import Mathlib.Tactic.Linarith

/-! The shifted infinite system. The finite head and infinite tail have the
    product sup norm. The two norm enclosures must hold on the full space. -/
noncomputable section
open Set
namespace SingleWave

abbrev Head := Fin 32 → ℝ
abbrev Rows := Head × lp (fun _ : ℕ => ℝ) ⊤
abbrev Operator := Rows →L[ℝ] Rows
abbrev Core := Head →L[ℝ] Head

def pre (R : Core) : Operator := R.prodMap (ContinuousLinearMap.id ℝ _)

structure Enclosures (B : Operator) (R : Core) : Prop where
  error : ‖1 - pre R * B‖ ≤ 288140 / 1000000
  size : ‖pre R‖ ≤ 5623 / 1000

namespace Enclosures
variable {B : Operator} {R : Core} (h : Enclosures B R)
include h

lemma strict : ‖1 - pre R * B‖ < 1 := h.error.trans_lt (by norm_num)

theorem product_unit : IsUnit (pre R * B) := by
  simpa only [sub_sub_cancel] using isUnit_one_sub_of_norm_lt_one h.strict

/-- PB invertible only gives a left inverse of B a priori. The finite
    dimensionality of the 32-row block is what rules out a kernel of P. -/
theorem unit : IsUnit B := by
  obtain ⟨inj,onto⟩ := ContinuousLinearMap.isUnit_iff_bijective.mp h.product_unit
  have sur : Function.Surjective R := by
    intro y
    obtain ⟨x,hx⟩ := onto (y,0)
    exact ⟨(B x).1, congrArg Prod.fst hx⟩
  have left : Function.Injective R := (LinearMap.injective_iff_surjective (f := R.toLinearMap)).mpr sur
  apply ContinuousLinearMap.isUnit_iff_bijective.mpr
  refine ⟨fun x y e => inj (congrArg (pre R) e), ?_⟩
  intro y
  obtain ⟨x,hx⟩ := onto (pre R y)
  have tail := congrArg Prod.snd hx
  exact ⟨x, Prod.ext (left (congrArg Prod.fst hx)) tail⟩

theorem series :
    HasSum (fun j : ℕ => (1 - pre R * B)^j * pre R) (Ring.inverse B) := by
  have s := (hasSum_geom_series_inverse _ h.strict).mul_right (pre R)
  rw [sub_sub_cancel] at s
  have e : Ring.inverse (pre R * B) * pre R = Ring.inverse B := by
    calc
      _ = (Ring.inverse (pre R * B) * (pre R * B)) * Ring.inverse B := by
        rw [mul_assoc _ (pre R * B), mul_assoc (pre R), Ring.mul_inverse_cancel _ h.unit,
          mul_one]
      _ = _ := by rw [Ring.inverse_mul_cancel _ h.product_unit, one_mul]
  rwa [e] at s

theorem stability (x : Rows) : ‖x‖ ≤ (79/10 : ℝ) * ‖B x‖ := by
  have a := ((1 - pre R * B).le_opNorm x).trans
    (mul_le_mul_of_nonneg_right h.error (norm_nonneg _))
  change ‖x - pre R (B x)‖ ≤ _ at a
  have b := ((pre R).le_opNorm (B x)).trans
    (mul_le_mul_of_nonneg_right h.size (norm_nonneg _))
  linarith [norm_sub_norm_le x (pre R (B x)), norm_nonneg (B x)]

theorem inverse_bound : ‖Ring.inverse B‖ ≤ (79/10 : ℝ) := by
  apply ContinuousLinearMap.opNorm_le_bound _ (by norm_num)
  intro y
  have hy : B (Ring.inverse B y) = y :=
    DFunLike.congr_fun (Ring.mul_inverse_cancel B h.unit) y
  simpa only [hy] using h.stability (Ring.inverse B y)

theorem residual (trial rhs : Rows) :
    ‖trial - Ring.inverse B rhs‖ ≤ (79/10 : ℝ) * ‖B trial - rhs‖ := by
  have e : B (Ring.inverse B rhs) = rhs :=
    DFunLike.congr_fun (Ring.mul_inverse_cancel B h.unit) rhs
  simpa only [map_sub, e] using h.stability (trial - Ring.inverse B rhs)

end Enclosures

theorem continuous_inverse {U : Set ℝ} {B : ℝ → Operator} (reg : ContinuousOn B U)
    (data : ∀ u ∈ U, ∃ R, Enclosures (B u) R) :
    ContinuousOn (fun u => Ring.inverse (B u)) U := by
  intro u hu
  obtain ⟨R,hR⟩ := data u hu
  have h : ContinuousAt Ring.inverse (B u) := by
    obtain ⟨v,hv⟩ := hR.unit
    rw [← hv]
    exact NormedRing.inverse_continuousAt v
  exact h.comp_continuousWithinAt (reg u hu)

end SingleWave

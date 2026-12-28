import SFF.GreenProof
import Mathlib.Analysis.Calculus.DifferentialForm.Basic
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.BumpFunction.FiniteDimension
noncomputable section
open Set Filter Topology MeasureTheory Module
open scoped Real ContDiff
namespace SingleWave.Degree
variable {X : Type} [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X]

/-- Normalization by an arbitrary basis is enough. -/
abbrev B (X : Type) [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X] :=
  finBasis ℝ X

def topForm (X : Type) [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X] :
    X [⋀^Fin (finrank ℝ X)]→L[ℝ] ℝ where
  toAlternatingMap := (B X).det
  cont := by
    change Continuous ⇑(B X).det
    simp only [show ⇑(B X).det = fun v => ((B X).toMatrix v).det from
      funext (B X).det_apply]
    apply Continuous.matrix_det
    apply continuous_matrix
    intro i j
    simp only [Basis.toMatrix_apply]
    exact ((B X).coord i).continuous_of_finiteDimensional.comp (continuous_apply j)

lemma topForm_B : topForm X (B X) = 1 := (B X).det_self

variable {Y : Type} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
variable {u : X → ℝ} {F : Y → X}

def pull (u : X → ℝ) (F : Y → X) (x : Y) :=
  (u (F x) • topForm X).compContinuousLinearMap (fderiv ℝ F x)

lemma pull_eval (x : Y) (v : Fin (finrank ℝ X) → Y) :
    pull u F x v = u (F x) * topForm X (fun i => fderiv ℝ F x (v i)) := rfl

lemma pull_smooth (hu : ContDiff ℝ 1 u) (hF : ContDiff ℝ 2 F)
    (v : Fin (finrank ℝ X) → Y) : ContDiff ℝ 1 (fun x => pull u F x v) := by
  simp only [pull_eval]
  refine (hu.comp (hF.of_le (by norm_num))).mul ?_
  apply (topForm X).toContinuousMultilinearMap.contDiff.comp
    (f := fun x i => fderiv ℝ F x (v i))
  exact contDiff_pi.mpr fun i => (hF.fderiv_right (by norm_num)).clm_apply contDiff_const

/-- The pullback of a top form is closed, including at critical points of F. -/
lemma pull_closed (hu : ContDiff ℝ 1 u) (hF : ContDiff ℝ 2 F)
    (x : Y) (v : Fin (finrank ℝ X + 1) → Y) :
    ∑ i, (-1:ℝ)^i.val * fderiv ℝ (fun a => pull u F a (i.removeNth v)) x (v i) = 0 := by
  let form := fun y => u y • topForm X
  have hform : DifferentiableAt ℝ form (F x) :=
    (hu.differentiable one_ne_zero _).smul (differentiableAt_const _)
  have hf := hF.differentiable (by norm_num) x
  have hp : DifferentiableAt ℝ (pull u F) x :=
    (hform.comp x hf).continuousAlternatingMapCompContinuousLinearMap
      ((hF.fderiv_right (m := 1) (by norm_num)).differentiable one_ne_zero x)
  have he := extDeriv_apply hp v
  rw [← show extDeriv (pull u F) x v = ∑ i, (-1:ℝ)^i.val *
      fderiv ℝ (fun a => pull u F a (i.removeNth v)) x (v i) by simpa using he]
  change extDeriv (fun a => (form (F a)).compContinuousLinearMap (fderiv ℝ F a)) x v = _
  rw [extDeriv_pullback hform hF.contDiffAt (by rw [minSmoothness_of_isRCLikeNormedField])]
  apply (extDeriv form (F x)).toAlternatingMap.map_linearDependent (fderiv ℝ F x ∘ v)
  intro lin
  simpa using lin.fintype_card_le_finrank

end SingleWave.Degree

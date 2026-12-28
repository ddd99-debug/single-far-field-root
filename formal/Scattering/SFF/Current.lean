import SFF.Target
import Mathlib.Analysis.Calculus.LineDeriv.IntegrationByParts
import Mathlib.Analysis.SpecialFunctions.SmoothTransition
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.MeasureTheory.Constructions.HaarToSphere
import Mathlib.MeasureTheory.Measure.Haar.InnerProductSpace
import Mathlib.Analysis.InnerProductSpace.Calculus
import SFF.LogTransition
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

abbrev Cut := Space → ℝ
def val2 (w : Wave) : Cut := fun x => ‖w x‖^2
def slope (w : Wave) (e : Space) : Wave := fun x => fderiv ℝ w x e
def current (w : Wave) (e : Space) : Wave := fun x => conj (w x) * slope w e x
def stream (φ : Cut) (χ : ℝ → ℝ) (w : Wave) (e : Space) : Wave :=
  (φ * (χ ∘ val2 w)) • current w e
def d2 (w : Wave) (e x : Space) := fderiv ℝ (fderiv ℝ w) x e e

lemma integrate_d (f : Wave) (v : Space) (c : ContDiff ℝ 1 f) (s : HasCompactSupport f) :
    Integrable (slope f v) ∧ ∫ x, slope f v x = 0 := by
  have h : Integrable (slope f v) :=
    ((c.continuous_fderiv one_ne_zero).clm_apply continuous_const).integrable_of_hasCompactSupport
      (s.fderiv_apply ℝ v)
  have i := c.continuous.integrable_of_hasCompactSupport (μ := volume) s
  have t := integral_mul_fderiv_eq_neg_fderiv_mul_of_integrable
    (μ := volume) (g := f) (f := fun _ => (1:ℂ)) (v := v)
    (by simp) (by simp only [one_mul]; exact h) (by simpa using i)
    (fun _ _ => differentiableAt_const _) (fun x _ => c.differentiable one_ne_zero x)
  exact ⟨h,by simpa [slope] using t⟩

variable {w : Wave} {x : Space}

lemma current_smooth (h : ContDiffAt ℝ 2 w x) (e : Space) :
    ContDiffAt ℝ 1 (current w e) x := by
  have c := h.of_le (show (1:WithTop ℕ∞) ≤ 2 by norm_num)
  exact ((conjCLE.contDiff.contDiffAt.comp x c).mul
    ((h.fderiv_right (m := 1) (by norm_num)).clm_apply contDiffAt_const))

lemma slope_slope (h : ContDiffAt ℝ 2 w x) (e : Space) :
    slope (slope w e) e x = d2 w e x := by
  have c := (h.fderiv_right (m := 1) (by norm_num)).differentiableAt one_ne_zero
  unfold slope d2
  rw [fderiv_clm_apply (u := fun _ => e) c (differentiableAt_const e)]
  simp

lemma diff_current (h : ContDiffAt ℝ 2 w x) (e : Space) :
    slope (current w e) e x = ↑(‖slope w e x‖^2) + conj (w x) * d2 w e x := by
  have c := h.differentiableAt (by norm_num)
  have hc := (conjCLE.hasFDerivAt (x := w x)).comp x c.hasFDerivAt
  have hd : DifferentiableAt ℝ (slope w e) x :=
    ((h.fderiv_right (m := 1) (by norm_num)).clm_apply
      (contDiffAt_const (c := e))).differentiableAt one_ne_zero
  change fderiv ℝ ((conjCLE ∘ w) * slope w e) x e = _
  rw [fderiv_mul hc.differentiableAt hd,hc.fderiv,add_apply,
    smul_apply,smul_apply]
  change conj (w x) * slope (slope w e) e x + slope w e x * conj (slope w e x) = _
  rw [slope_slope h,mul_conj,Complex.sq_norm,add_comm]

lemma diff_weight {χ : ℝ → ℝ} (hχ : ContDiff ℝ 1 χ) (h : ContDiffAt ℝ 2 w x) (e : Space) :
    fderiv ℝ (χ ∘ val2 w) x e =
      deriv χ (val2 w x) * (2*(current w e x).re) := by
  have dv := (h.differentiableAt (by norm_num)).hasFDerivAt.norm_sq
  have t := (hχ.differentiable one_ne_zero (val2 w x)).hasDerivAt.comp_hasFDerivAt
    (f := val2 w) x dv
  rw [t.fderiv]
  simp [two_smul,Complex.inner,current,slope,mul_comm (conj _),two_mul]
  ring

lemma diff_stream {φ : Cut} {χ : ℝ → ℝ} (hf : ContDiff ℝ 1 φ)
    (hχ : ContDiff ℝ 1 χ) (h : ContDiffAt ℝ 2 w x) (e : Space) :
    slope (stream φ χ w e) e x =
      χ (val2 w x) • (fderiv ℝ φ x e • current w e x) +
      (φ x * χ (val2 w x)) • ((↑(‖slope w e x‖^2) : ℂ) + conj (w x) * d2 w e x) +
      (2 * φ x * deriv χ (val2 w x)) • ((current w e x).re • current w e x) := by
  have hf' := hf.differentiable one_ne_zero x
  have hc : DifferentiableAt ℝ (χ ∘ val2 w) x :=
    (hχ.differentiable one_ne_zero _).comp (f := val2 w) x
      (h.differentiableAt (by norm_num)).hasFDerivAt.norm_sq.differentiableAt
  have hj := (current_smooth h e).differentiableAt one_ne_zero
  change fderiv ℝ ((φ * (χ ∘ val2 w)) • current w e) x e = _
  rw [fderiv_smul (hf'.mul hc) hj, fderiv_mul hf' hc]
  simp only [add_apply,smul_apply,ContinuousLinearMap.smulRight_apply,
    Pi.mul_apply,smul_eq_mul]
  rw [diff_weight hχ h e,show fderiv ℝ (current w e) x e = _ from diff_current h e]
  simp only [Function.comp_apply,real_smul]
  push_cast
  ring

end SingleWave.Energy

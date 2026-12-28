import SFF.KernelMajorant
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
namespace Singular

lemma mass_constant (p : Pair) :
    ∫ q, major p q ∂ν = ∫ q, major 0 q ∂ν := by
  rw [← integral_add_right_eq_self (μ:=ν) (major p) p]
  exact integral_congr_ae (.of_forall fun q =>
    congrArg (fun r : ℝ => r⁻¹) (by simp))

lemma ae_off (p : Pair) : ∀ᵐ q ∂ν, q ≠ p := by
  have t := square_mass p (le_refl 0)
  rw [closedBall_zero] at t
  norm_num at t
  have z := le_antisymm t measureReal_nonneg
  rw [Measure.real,ENNReal.toReal_eq_zero_iff] at z
  rw [ae_iff]
  simpa using z.resolve_right (measure_ne_top ν {p})

structure Weak (W : Pair → Pair → ℂ) : Prop where
  continuous : ∀ p q, p ≠ q → ContinuousAt (Function.uncurry W) (p,q)
  bound : ∃ C : ℝ, 0 ≤ C ∧ ∀ p q, ‖W p q‖ ≤ C * major p q

namespace Weak
variable {W : Pair → Pair → ℂ} (w : Weak W)
include w

lemma measurable (p : Pair) : Measurable (W p) := by
  apply measurable_of_continuousOn_compl_singleton p
  intro q hq
  exact ((w.continuous p q (Ne.symm hq)).comp (f:=fun y => (p,y))
    (continuousAt_const.prodMk_nhds continuousAt_id)).continuousWithinAt

lemma int (p : Pair) : Integrable (W p) ν := by
  obtain ⟨C,_,b⟩ := w.bound
  exact ((integrable p).const_mul C).mono' (w.measurable p).aestronglyMeasurable
    (.of_forall (b p))

theorem norm_cont (p : Pair) :
    Tendsto (fun x => ∫ q, ‖W x q - W p q‖ ∂ν) (𝓝 p) (𝓝 0) := by
  obtain ⟨C,hC,b⟩ := w.bound
  let m := fun x q => C * major x q
  have mi (x) : Integrable (m x) ν := (integrable x).const_mul C
  have mm (x) : Measurable (m x) := by unfold m major;fun_prop
  have e (x) : ∫ q, m x q ∂ν = ∫ q, m p q ∂ν := by
    unfold m;rw [integral_const_mul,integral_const_mul,mass_constant x,mass_constant p]
  let f := fun x q => min (m p q + m p q) (m x q + m p q - ‖W x q - W p q‖)
  have fn (x q) : 0 ≤ f x q :=
    le_min (add_nonneg ((norm_nonneg _).trans (b p q)) ((norm_nonneg _).trans (b p q)))
      (sub_nonneg.mpr ((norm_sub_le ..).trans (add_le_add (b x q) (b p q))))
  have fm (x) : Measurable (f x) :=
    ((mm p).add (mm p)).min (((mm x).add (mm p)).sub
      (((w.measurable x).sub (w.measurable p)).norm))
  have fb (x) : ∀ᵐ q ∂ν, ‖f x q‖ ≤ m p q + m p q :=
    .of_forall fun q => by
      rw [Real.norm_eq_abs,abs_of_nonneg (fn x q)]
      exact min_le_left ..
  have t : Tendsto (fun x => ∫ q, f x q ∂ν) (𝓝 p) (𝓝 (∫ q, m p q + m p q ∂ν)) := by
    refine tendsto_integral_filter_of_dominated_convergence _
      (.of_forall fun x => (fm x).aestronglyMeasurable) (.of_forall fb)
      ((mi p).add (mi p)) ?_
    filter_upwards [ae_off p] with q hq
    have mc : ContinuousAt (fun x => m x q) p :=
      continuousAt_const.mul ((continuousAt_const.dist continuousAt_id).inv₀
        (dist_ne_zero.mpr hq))
    have wc : ContinuousAt (fun x => W x q) p :=
      (w.continuous p q hq.symm).comp (f:=fun x => (x,q))
        (continuousAt_id.prodMk_nhds continuousAt_const)
    have fc : ContinuousAt (fun x => f x q) p :=
      continuousAt_const.min ((mc.add continuousAt_const).sub ((wc.sub continuousAt_const).norm))
    simpa [f] using fc.tendsto
  have l := (tendsto_const_nhds (x:=∫ q, m p q + m p q ∂ν)).sub t
  rw [sub_self] at l
  refine squeeze_zero (fun _ => integral_nonneg fun _ => norm_nonneg _) (fun x => ?_) l
  have fx := ((mi p).add (mi p)).mono' (fm x).aestronglyMeasurable (fb x)
  have y := integral_mono fx (((mi x).add (mi p)).sub ((w.int x).sub (w.int p)).norm)
    (fun _ => min_le_right ..)
  erw [integral_sub ((mi x).add (mi p)) ((w.int x).sub (w.int p)).norm,
    integral_add (mi x) (mi p),e x] at y
  simp only [Pi.sub_apply] at y
  rw [integral_add (mi p) (mi p)]
  linarith

end Weak
end Singular
end Toroidal
end SingleWave.Physics

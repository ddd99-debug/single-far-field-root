import SFF.WeakGreen
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

open Metric
abbrev UnitSphere := ↥(sphere (0 : Space) 1)
abbrev area : Measure UnitSphere := (volume : Measure Space).toSphere
abbrev radialMeasure := Measure.volumeIoiPow (Module.finrank ℝ Space - 1)

def avg (f : Space → ℝ) (r : ℝ) := ∫ z : UnitSphere, f (r • z.val) ∂area

lemma unit_length (z : UnitSphere) : ‖z.val‖ = 1 := by
  simp

lemma norm_ray {r : ℝ} (hr : 0 ≤ r) (z : UnitSphere) : ‖r • z.val‖ = r := by
  rw [norm_smul,unit_length,mul_one,Real.norm_eq_abs,abs_of_nonneg hr]

lemma continuous_avg {f : Space → ℝ} (h : Continuous f) : Continuous (avg f) := by
  let g := fun (r : ℝ) (z : UnitSphere) => f (r • z.val)
  have c : Continuous (Function.uncurry g) := by unfold g Function.uncurry; fun_prop
  unfold avg
  simpa only [setIntegral_univ,g] using
    continuous_parametric_integral_of_continuous (μ := area) c isCompact_univ

theorem polar_integral {f : Space → ℝ} (hf : Integrable f) :
    (∫ x, f x) = ∫ r : Ioi (0:ℝ), avg f r.val ∂radialMeasure := by
  let E := homeomorphUnitSphereProd Space
  let g := fun z : UnitSphere × Ioi (0:ℝ) => f (E.symm z).val
  have measure := (volume : Measure Space).measurePreserving_homeomorphUnitSphereProd
  have he : g ∘ E = f ∘ Subtype.val := by
    funext x
    simp [g]
  have hg : Integrable g (area.prod radialMeasure) := by
    rw [← measure.integrable_comp_emb E.measurableEmbedding]
    change Integrable (g ∘ E) (Measure.comap _ volume)
    rw [he, ← integrableOn_iff_comap_subtypeVal (measurableSet_singleton _).compl]
    exact hf.integrableOn
  calc
    _ = ∫ x : ({(0:Space)}ᶜ : Set Space), f x.val ∂(volume.comap Subtype.val) := by
      rw [integral_subtype_comap (measurableSet_singleton _).compl f,restrict_compl_singleton]
    _ = ∫ z, g z ∂area.prod radialMeasure := by
      change ∫ x, (f ∘ Subtype.val) x ∂(volume.comap (Subtype.val : ({(0:Space)}ᶜ : Set Space) → Space)) = _
      rw [← he]
      exact measure.integral_comp E.measurableEmbedding g
    _ = _ := by
      rw [integral_prod_symm _ hg]
      rfl

lemma avg_lift {f : Space → ℝ} (hc : Continuous f) (hs : HasCompactSupport f) :
    Integrable (fun x : Space => avg f ‖x‖) := by
  apply ((continuous_avg hc).comp continuous_norm).integrable_of_hasCompactSupport
  obtain ⟨R,hR⟩ := isBounded_iff_forall_norm_le.mp hs.isCompact.isBounded
  apply HasCompactSupport.of_support_subset_isCompact (isCompact_closedBall (0 : Space) R)
  intro x hx
  simp only [mem_closedBall,dist_zero_right]
  by_contra! high
  apply hx
  change (∫ z : UnitSphere, f (‖x‖ • z.val) ∂area) = 0
  have e (z : UnitSphere) : f (‖x‖ • z.val) = 0 := by
    by_contra bad
    have e := hR _ (subset_tsupport f bad)
    rw [norm_ray (norm_nonneg x)] at e
    exact high.not_ge e
  simp [e]

theorem avg_zero {f : Space → ℝ} (hc : Continuous f) (hs : HasCompactSupport f)
    (hz : (∫ x, f x) = 0) (le : ∀ r : ℝ, 0 ≤ r → avg f r ≤ 0) :
    ∀ r : ℝ, 0 ≤ r → avg f r = 0 := by
  have hz' : (∫ r : Ioi (0:ℝ), avg f r.val ∂radialMeasure) = 0 :=
    (polar_integral (hc.integrable_of_hasCompactSupport hs)).symm.trans hz
  have h := avg_lift hc hs
  have zero : (∫ x : Space, avg f ‖x‖) = 0 := by
    rw [polar_integral h]
    have eq (r : Ioi (0:ℝ)) : avg (fun x : Space => avg f ‖x‖) r.val =
        area.real univ * avg f r.val := by
      simp only [avg,norm_ray r.property.le,integral_const,smul_eq_mul]
    simp only [eq,integral_const_mul,hz',mul_zero]
  intro r hr
  by_contra bad
  have nn : 0 ≤ (fun x : Space => -avg f ‖x‖) := fun x => neg_nonneg.mpr (le _ (norm_nonneg _))
  have nz : -avg f ‖r • axis.val‖ ≠ 0 := by
    rw [norm_smul,axis.property,mul_one,Real.norm_eq_abs,abs_of_nonneg hr]
    exact neg_ne_zero.mpr bad
  have p := integral_pos_of_integrable_nonneg_nonzero
    (f := fun x : Space => -avg f ‖x‖) (x := r • axis.val)
    ((continuous_avg hc).comp continuous_norm).neg h.neg nn nz
  rw [integral_neg,zero,neg_zero] at p
  exact lt_irrefl _ p

end SingleWave.Energy

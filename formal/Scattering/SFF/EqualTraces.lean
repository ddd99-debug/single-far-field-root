import SFF.GreenProof
import SFF.PhysicalLayer
/-! The flux estimate with general equal traces. Only boundedness and
    openness of the material are needed in this version. -/
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy.General

local instance : MeasurableSpace Direction := borel Direction
local instance : BorelSpace Direction := ⟨rfl⟩
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _


variable {k : ℝ} {A : Body} {u v : Wave} {f g : Pattern}
lemma outside (hu : ExteriorWave k A u f) (hv : ExteriorWave k A v g) {x : Space}
    (h : x ∈ Exterior A) : Helmholtz k (extension A u v) x := by
  obtain ⟨du,pu⟩ := hu.pde x h
  obtain ⟨dv,pv⟩ := hv.pde x h
  have eq := agree (u := u) (v := v) h
  refine ⟨(du.sub dv).congr_of_eventuallyEq eq,?_⟩
  rw [(laplacian_congr_nhds eq).eq_of_nhds,eq.eq_of_nhds,du.laplacian_sub dv,Pi.sub_apply,smul_sub]
  rw [eq_neg_of_add_eq_zero_left pu,eq_neg_of_add_eq_zero_left pv]
  abel

lemma extend_field (ho : IsOpen A) (dif : EqOn u v (frontier A)) (hu : ExteriorWave k A u f) (hv : ExteriorWave k A v g) :
    Field k (extension A u v) := by
  classical
  have diff (x) (hx : x ∈ frontier A) : (u-v) x = 0 := by
    exact sub_eq_zero.mpr (dif hx)
  constructor
  · unfold extension
    apply continuous_piecewise
    · rw [frontier_compl]
      exact diff
    · rw [ho.isClosed_compl.closure_eq]
      exact hu.trace.sub hv.trace
    · exact continuous_const.continuousOn
  · intro x hx
    apply outside hu hv
    intro hc
    by_cases h : x ∈ A
    · exact hx (by simp [extension,Set.piecewise,h])
    · have z := diff x (by rw [ho.frontier_eq]; exact ⟨hc,h⟩)
      exact hx (by simpa only [extension,Set.piecewise,if_pos (show x ∈ Aᶜ from h)] using z)

lemma relate (hu : ExteriorWave k A u f) (hv : ExteriorWave k A v g) (r : ℝ)
    (θ : Direction) (hx : r • θ.val ∈ Exterior A) :
    flux k u v r θ = (4*π)^2*r * (through (extension A u v) (r • θ.val)).im := by
  have he := agree (u := u) (v := v) hx
  have du := (hu.pde _ hx).1.differentiableAt (by norm_num)
  have dv := (hv.pde _ hx).1.differentiableAt (by norm_num)
  rw [flux_eq,through,he.eq_of_nhds,he.fderiv_eq,fderiv_sub du dv,Pi.sub_apply,
    map_smul,sub_apply,mul_smul_comm,smul_im,smul_eq_mul]
  unfold radialDeriv
  ring


theorem avg_zero (bo : Bornology.IsBounded A) (ho : IsOpen A)
    (hu : ExteriorWave k A u f) (hv : ExteriorWave k A v g) (dif : EqOn u v (frontier A)) :
    ∀ᶠ r in atTop, Integrable (flux k u v r) μ ∧ (∫ θ, flux k u v r θ ∂μ) = 0 := by
  let w := extension A u v
  have p : Field k w := extend_field ho dif hu hv
  obtain ⟨B,hB⟩ := isBounded_iff_forall_norm_le.mp bo.closure
  let L := B^2+1
  have ex (x : Space) (h : L ≤ ‖x‖^2) : x ∈ Exterior A := by
    intro bad
    have hb := hB x bad
    unfold L at h
    nlinarith [norm_nonneg x]
  have reg (x : Space) (h : L ≤ ‖x‖^2) : ContDiffAt ℝ 2 w x := (outside hu hv (ex x h)).1
  filter_upwards [eventually_gt_atTop (Real.sqrt L)] with r hr
  have hp : 0 < r := (Real.sqrt_nonneg L).trans_lt hr
  have hl : L < r^2 := by
    have l : 0 ≤ L := by unfold L; positivity
    nlinarith [Real.sq_sqrt l,Real.sqrt_nonneg L]
  have large (θ : Direction) : L ≤ ‖r • θ.val‖^2 := by
    rw [norm_smul,θ.property,mul_one,Real.norm_eq_abs,abs_of_pos hp]
    exact hl.le
  have eq : flux k u v r = fun θ : Direction => (4*π)^2*r * (through w (r • θ.val)).im :=
    funext fun θ => relate hu hv r θ (ex _ (large θ))
  have hc : Continuous (flux k u v r) := by
    rw [eq,continuous_iff_continuousAt]
    intro θ
    have h : ContinuousAt (fun z : Direction => through w (r • z.val)) θ :=
      (through_continuous (reg _ (large θ))).comp (f := fun z : Direction => r • z.val)
        (by fun_prop)
    exact continuousAt_const.mul (continuous_im.continuousAt.comp h)
  refine ⟨hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _),?_⟩
  rw [μ,integral_smul_measure,integral_map dir_cont.measurable.aemeasurable hc.aestronglyMeasurable,eq]
  have zero := sphere_identity p reg hp hl
  unfold avg at zero
  change ((area univ)⁻¹).toReal • (∫ z : UnitSphere, (4*π)^2*r * (through w (r • z.val)).im ∂area) = 0
  rw [integral_const_mul,zero,mul_zero,smul_zero]

theorem same_far (hk : 0 < k) (bo : Bornology.IsBounded A) (ho : IsOpen A)
    (hu : ExteriorWave k A u f) (hv : ExteriorWave k A v g) (dif : EqOn u v (frontier A)) : f = g := by
  let E : Direction → ℝ := fun θ => k^2 * ‖f θ - g θ‖^2
  have ec : Continuous E := by
    have h₁ := hu.pattern_continuous bo
    have h₂ := hv.pattern_continuous bo
    exact continuous_const.mul ((h₁.sub h₂).norm.pow 2)
  have iE : Integrable E μ := ec.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have upper (ε : ℝ) (he : 0 < ε) : (∫ θ, E θ ∂μ) ≤ (2+2*k^2)*ε^2 := by
    obtain ⟨r,⟨ir,zr⟩,ineq⟩ := ((avg_zero bo ho hu hv dif).and (flux_estimate hk hu hv he)).exists
    have a := ir.const_mul (4*k)
    have b : Integrable (fun _ : Direction => (2+2*k^2)*ε^2) μ := integrable_const _
    have e := integral_mono iE (a.add b) ineq
    simpa only [Pi.add_apply,integral_add a b,integral_const_mul,zr,mul_zero,
      zero_add,integral_const,probReal_univ,one_smul] using e
  have bound : (∫ θ, E θ ∂μ) ≤ 0 := by
    have lim : Tendsto (fun ε : ℝ => (2+2*k^2)*ε^2) (𝓝[>] 0) (𝓝 0) := by
      have t : Tendsto (fun x : ℝ => x) (𝓝[>] 0) (𝓝 0) :=
        tendsto_id.mono_left nhdsWithin_le_nhds
      simpa using (t.pow 2).const_mul (2+2*k^2)
    exact ge_of_tendsto lim (eventually_mem_nhdsWithin.mono upper)
  funext θ
  by_contra bad
  have nn : 0 ≤ E := fun i => mul_nonneg (sq_nonneg _) (sq_nonneg _)
  have np : E θ ≠ 0 := ne_of_gt (mul_pos (sq_pos_of_pos hk) (sq_pos_of_pos
    (norm_pos_iff.mpr (sub_ne_zero.mpr bad))))
  exact bound.not_gt (integral_pos_of_integrable_nonneg_nonzero ec iE nn np)


end SingleWave.Energy.General

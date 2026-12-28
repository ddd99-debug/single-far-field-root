import SFF.StrongGreen
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

local instance : MeasurableSpace Direction := borel Direction
local instance : BorelSpace Direction := ⟨rfl⟩
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _

def dir (z : UnitSphere) : Direction := ⟨z.val, unit_length z⟩

lemma dir_cont : Continuous dir := continuous_subtype_val.subtype_mk _

lemma dir_onto : Function.Surjective dir := by
  intro θ
  exact ⟨⟨θ.val,by simp [θ.property]⟩,rfl⟩

def μ : Measure Direction := (area univ)⁻¹ • area.map dir

lemma area_ne : area univ ≠ 0 := by
  have i : Nonempty UnitSphere := ⟨⟨axis.val,by simp [axis.property]⟩⟩
  exact isOpen_univ.measure_ne_zero area univ_nonempty

instance prob : IsProbabilityMeasure μ := by
  constructor
  rw [μ,Measure.smul_apply,Measure.map_apply dir_cont.measurable MeasurableSet.univ,
    preimage_univ,smul_eq_mul,ENNReal.inv_mul_cancel area_ne (measure_ne_top _ _)]

instance full : μ.IsOpenPosMeasure := by
  have m : (area.map dir).IsOpenPosMeasure := dir_cont.isOpenPosMeasure_map dir_onto
  constructor
  intro U op ne
  rw [μ,Measure.smul_apply,smul_eq_mul]
  exact mul_ne_zero (ENNReal.inv_ne_zero.mpr (measure_ne_top _ _)) (op.measure_ne_zero _ ne)

variable {k : ℝ} {d : Direction} {A : Body} {u v : Wave} {f g : Pattern}
open scoped Classical in
def extension (A : Body) (u v : Wave) := (Aᶜ : Body).piecewise (u-v) (0:Wave)

lemma agree {x : Space} (h : x ∈ Exterior A) : extension A u v =ᶠ[𝓝 x] u-v := by
  filter_upwards [isClosed_closure.isOpen_compl.mem_nhds h] with y hy
  have out : y ∉ A := fun ha => hy (subset_closure ha)
  simp [extension,Set.piecewise,out]

lemma outside (hu : Solves k d A u f) (hv : Solves k d A v g) {x : Space}
    (h : x ∈ Exterior A) : Helmholtz k (extension A u v) x := by
  obtain ⟨du,pu⟩ := hu.1.pde x h
  obtain ⟨dv,pv⟩ := hv.1.pde x h
  have eq := agree (u := u) (v := v) h
  refine ⟨(du.sub dv).congr_of_eventuallyEq eq,?_⟩
  rw [(laplacian_congr_nhds eq).eq_of_nhds,eq.eq_of_nhds,du.laplacian_sub dv,Pi.sub_apply,smul_sub]
  rw [eq_neg_of_add_eq_zero_left pu,eq_neg_of_add_eq_zero_left pv]
  abel

lemma extend_field (ha : Admissible A) (hu : Solves k d A u f) (hv : Solves k d A v g) :
    Field k (extension A u v) := by
  classical
  have diff (x) (hx : x ∈ frontier A) : (u-v) x = 0 := by
    exact sub_eq_zero.mpr (add_left_cancel ((hu.2 x hx).trans (hv.2 x hx).symm))
  constructor
  · unfold extension
    apply continuous_piecewise
    · rw [frontier_compl]
      exact diff
    · rw [ha.open_set.isClosed_compl.closure_eq]
      exact hu.1.trace.sub hv.1.trace
    · exact continuous_const.continuousOn
  · intro x hx
    apply outside hu hv
    intro hc
    by_cases h : x ∈ A
    · exact hx (by simp [extension,Set.piecewise,h])
    · have z := diff x (by rw [ha.open_set.frontier_eq]; exact ⟨hc,h⟩)
      exact hx (by simpa only [extension,Set.piecewise,if_pos (show x ∈ Aᶜ from h)] using z)

lemma relate (hu : Solves k d A u f) (hv : Solves k d A v g) (r : ℝ)
    (θ : Direction) (hx : r • θ.val ∈ Exterior A) :
    flux k u v r θ = (4*π)^2*r * (through (extension A u v) (r • θ.val)).im := by
  have he := agree (u := u) (v := v) hx
  have du := (hu.1.pde _ hx).1.differentiableAt (by norm_num)
  have dv := (hv.1.pde _ hx).1.differentiableAt (by norm_num)
  rw [flux_eq,through,he.eq_of_nhds,he.fderiv_eq,fderiv_sub du dv,Pi.sub_apply,
    map_smul,sub_apply,mul_smul_comm,smul_im,smul_eq_mul]
  unfold radialDeriv
  ring

lemma through_continuous {x : Space} (h : ContDiffAt ℝ 2 u x) :
    ContinuousAt (through u) x := by
  have c := (h.fderiv_right (m := 1) (by norm_num)).continuousAt
  exact (continuous_star.continuousAt.comp h.continuousAt).mul
    (c.clm_apply continuousAt_id)

theorem green (k : ℝ) (d : Direction) : Green k d := by
  refine ⟨μ,prob,full,?_⟩
  intro A ha u v f g hu hv
  let w := extension A u v
  have p : Field k w := extend_field ha hu hv
  obtain ⟨B,hB⟩ := isBounded_iff_forall_norm_le.mp ha.bounded.closure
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

end SingleWave.Energy

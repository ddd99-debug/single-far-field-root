import SFF.PoissonLine
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

abbrev Flat := ℝ × ℝ
def planeMass (A B : ℝ) (x : Flat) :=
  line (1 + (A*x.1)^2) (B*x.2)
lemma pm_pos (A B : ℝ) (x : Flat) : 0 < planeMass A B x := by unfold planeMass line;positivity

lemma inner_int {B : ℝ} (hb : 0 < B) (A x : ℝ) :
    Integrable (fun y => planeMass A B (x,y)) :=
  (line_integrable (c:=1+(A*x)^2) (by nlinarith [sq_nonneg (A*x)])).comp_mul_left' hb.ne'

lemma inner_mass {B : ℝ} (hb : 0 < B) (A x : ℝ) :
    (∫ y, planeMass A B (x,y)) = (B⁻¹*2) * (1+(A*x)^2)⁻¹ := by
  change (∫ y, line (1+(A*x)^2) (B*y)) = _
  rw [Measure.integral_comp_mul_left,line_integral (by nlinarith [sq_nonneg (A*x)]),
    abs_of_pos (inv_pos.mpr hb),smul_eq_mul]
  ring

theorem pm_int {A B : ℝ} (ha : 0 < A) (hb : 0 < B) :
    Integrable (planeMass A B) := by
  have e : Measurable (planeMass A B) := by unfold planeMass line;fun_prop
  apply (integrable_prod_iff e.aestronglyMeasurable).mpr
  refine ⟨.of_forall (inner_int hb A),?_⟩
  simp_rw [Real.norm_eq_abs,fun x y => abs_of_pos (pm_pos A B (x,y)),inner_mass hb]
  exact (integrable_inv_one_add_sq.comp_mul_left' ha.ne').const_mul _

theorem pm_integral {A B : ℝ} (ha : 0 < A) (hb : 0 < B) :
    (∫ x, planeMass A B x) = 2*Real.pi/(A*B) := by
  erw [integral_prod _ (pm_int ha hb)]
  simp_rw [inner_mass hb]
  rw [integral_const_mul,Measure.integral_comp_mul_left (fun x => (1+x^2)⁻¹),
    integral_univ_inv_one_add_sq,abs_of_pos (inv_pos.mpr ha),smul_eq_mul]
  ring

def window : Set Flat := Ioc (-1/2) (-1/2+1) ×ˢ Ioc (-1/2) (-1/2+1)
def wrap (x : Flat) : Pair := (x.1,x.2)
lemma wrap_c : Continuous wrap := by
  exact ((AddCircle.continuous_mk' 1).comp continuous_fst).prodMk
    ((AddCircle.continuous_mk' 1).comp continuous_snd)

theorem mk_preserving : MeasurePreserving wrap (volume.restrict window) ν := by
  have h := AddCircle.measurePreserving_mk 1 (-1/2)
  rw [AddCircle.volume_eq_smul_haarAddCircle] at h
  simp only [ENNReal.ofReal_one,one_smul] at h
  have g := h.prod h
  rw [Measure.prod_restrict] at g
  exact g

lemma window_in : window ∈ 𝓝 (0:Flat) := by
  rw [nhds_prod_eq]
  exact prod_mem_prod (Ioc_mem_nhds (by norm_num) (by norm_num))
    (Ioc_mem_nhds (by norm_num) (by norm_num))

theorem rescale {f : Pair → ℂ} (hf : Measurable f) {t : ℝ} (p : 0 < t) :
    (∫ x : Flat, (t^2 : ℝ) • window.indicator (fun y => f (wrap y)) (t • x)) =
      ∫ a, f a ∂ν := by
  have : (volume : Measure Flat).IsAddHaarMeasure := by
    change ((volume : Measure ℝ).prod (volume : Measure ℝ)).IsAddHaarMeasure
    infer_instance
  rw [integral_smul,Measure.integral_comp_smul_of_nonneg volume _ t (hR:=p.le),
    show Module.finrank ℝ Flat = 2 by simp [Flat,Module.finrank_prod],
    smul_inv_smul₀ (by positivity : t^2 ≠ 0),integral_indicator
      (show MeasurableSet window from measurableSet_Ioc.prod measurableSet_Ioc)]
  have eq := integral_map (μ:=volume.restrict window) mk_preserving.measurable.aemeasurable
    (hf.aestronglyMeasurable (μ:=Measure.map wrap (volume.restrict window)))
  rwa [mk_preserving.map_eq,eq_comm] at eq

end Jump
end Toroidal
end SingleWave.Physics

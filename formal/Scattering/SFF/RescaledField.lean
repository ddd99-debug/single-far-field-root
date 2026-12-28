import SFF.Blowup
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

abbrev State := ℝ × Pair
def approaching (p : Pair) := 𝓝[{u : State | 0 < u.1}] (0,p)
instance (p : Pair) : (approaching p).IsCountablyGenerated := by unfold approaching;infer_instance

variable {M h : ℝ} (hp : 0 < h) (mr : h < M)
include hp mr in
lemma small (p : Pair) :
    ∀ᶠ u in approaching p, 0 < u.1 ∧ u.1 < reach M h/2 := by
  have m := reach_pos hp mr
  have r : Tendsto (fun u : State => u.1) (approaching p) (𝓝 0) :=
    continuousAt_fst.mono_left nhdsWithin_le_nhds
  exact (show ∀ᶠ u in approaching p, 0 < u.1 from self_mem_nhdsWithin).and
    (r.eventually (gt_mem_nhds (by positivity : 0 < reach M h/2)))

def leading (M h z : ℝ) (g : Pair → ℂ) (u : State) (q : Pair) : ℂ :=
  (↑(u.1 / sep M h z u.1 u.2 q ^ 3):ℂ) * g q

def flatCore (M h : ℝ) (g : Pair → ℂ) (u : State) (x : Flat) : ℂ :=
  (↑((Real.sqrt (denom M h u x)^3)⁻¹):ℂ) * g (offsetP u x)

def clipped (M h : ℝ) (g : Pair → ℂ) (u : State) :=
  ((fun x : Flat => u.1 • x) ⁻¹' window).indicator (flatCore M h g u)

lemma leading_meas (M h z : ℝ) {g : Pair → ℂ} (c : Continuous g) (u : State) :
    Measurable (leading M h z g u) := by
  unfold leading sep R
  exact (continuous_ofReal.measurable.comp
    (measurable_const.div ((continuous_const.sub (point_c M h z)).norm.pow 3).measurable)).mul
      c.measurable

lemma clipped_meas (M h : ℝ) {g : Pair → ℂ} (c : Continuous g) (u : State) :
    Measurable (clipped M h g u) := by
  refine Measurable.indicator ?_ ((measurableSet_Ioc.prod measurableSet_Ioc).preimage
    (show Measurable (fun x : Flat => u.1 • x) by fun_prop))
  exact (continuous_ofReal.measurable.comp ((denom_fixed M h u).sqrt.pow 3).measurable.inv).mul
    (c.comp (off_fixed u)).measurable

theorem exact_rescale (M h z : ℝ) {g : Pair → ℂ} (c : Continuous g) {u : State} (hu : 0 < u.1) :
    ∫ q, leading M h z g u q ∂ν = ∫ x, clipped M h g u x := by
  rw [← integral_add_left_eq_self (μ:=ν) (leading M h z g u) u.2]
  rw [← rescale (f:=fun a => leading M h z g u (u.2+a)) ((leading_meas M h z c u).comp ((measurable_const (a:=u.2)).add measurable_id)) hu]
  refine integral_congr_ae (.of_forall fun x => ?_)
  dsimp only
  by_cases hx : u.1 • x ∈ window
  · rw [indicator_of_mem hx,clipped,indicator_of_mem (show x ∈ (fun y => u.1 • y) ⁻¹' window
      from hx)]
    have e : sep M h z u.1 u.2 (offsetP u x) = u.1 * Real.sqrt (denom M h u x) := by
      have a := congrArg Real.sqrt (blowup_sq M h z u x)
      rwa [Real.sqrt_sq (show 0 ≤ sep _ _ _ _ _ _ from norm_nonneg _),
        Real.sqrt_mul (sq_nonneg _),Real.sqrt_sq hu.le] at a
    change (u.1^2:ℝ) • leading M h z g u (offsetP u x) = _
    rw [leading,flatCore,e,real_smul,← mul_assoc,← ofReal_mul]
    congr 2
    rw [mul_pow]
    field_simp
  · rw [indicator_of_notMem hx,smul_zero,clipped,indicator_of_notMem (show
      x ∉ (fun y => u.1 • y) ⁻¹' window from hx)]

theorem clipped_point (M h : ℝ) {g : Pair → ℂ} (c : Continuous g) (p : Pair) (x : Flat) :
    Tendsto (fun u => clipped M h g u x) (approaching p)
      (𝓝 (flatCore M h g (0,p) x)) := by
  have r : 0 < denom M h (0,p) x := by rw [denom_zero];positivity
  have s : ContinuousAt (fun u => flatCore M h g u x) (0,p) :=
    (continuous_ofReal.continuousAt.comp (f:=fun u => (Real.sqrt (denom M h u x)^3)⁻¹)
      (((denom_c M h x).sqrt.pow 3).continuousAt.inv₀ (pow_ne_zero _ (Real.sqrt_pos.mpr r).ne'))).mul
        (c.comp (off_c x)).continuousAt
  refine (s.tendsto.mono_left nhdsWithin_le_nhds).congr' ?_
  have hc : Continuous (fun u : State => u.1 • x) := by fun_prop
  have h0 : (0:ℝ) • x = (0:Flat) := zero_smul _ _
  have ht := (hc.tendsto (0,p)).mono_left (nhdsWithin_le_nhds
    (s:={u : State | 0 < u.1}))
  simp only [h0] at ht
  filter_upwards [ht.eventually window_in] with v hv
  exact (indicator_of_mem (show x ∈ (fun y => v.1 • y) ⁻¹' window from hv) _).symm

end Jump
end Toroidal
end SingleWave.Physics

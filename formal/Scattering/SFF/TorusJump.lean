import SFF.RegularPart
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

variable {M h : ℝ} (hp : 0 < h) (mr : h < M)
include hp mr

lemma sep_pos {u : State} (a : 0 < u.1) (b : u.1 < reach M h/2) (z : ℝ) (q : Pair) :
    0 < sep M h z u.1 u.2 q := a.trans_le (lower_pair hp mr a.le b z u.2 q).1

lemma rem_c (z : ℝ) {g : Pair → ℂ} (c : Continuous g) {u : State}
    (a : 0 < u.1) (b : u.1 < reach M h/2) : Continuous (residual M h z g u) :=
  continuous_iff_continuousAt.mpr fun q =>
    (residual_at M h z c (sep_pos hp mr a b z q)).comp (f:=fun q => (u,q))
      (continuousAt_const.prodMk_nhds continuousAt_id)

theorem rem_limit (z : ℝ) {g : Pair → ℂ} (c : Continuous g) (p : Pair) :
    Tendsto (fun u => ∫ q, residual M h z g u q ∂ν) (approaching p)
      (𝓝 (∫ q, residual M h z g (0,p) q ∂ν)) := by
  obtain ⟨C,b⟩ := residual_bound hp mr z c
  let F := fun (u : State) (q : Pair) => residual M h z g u (u.2+q)
  have e (u : State) : ∫ q, residual M h z g u q ∂ν = ∫ q, F u q ∂ν :=
    (integral_add_left_eq_self (residual M h z g u) u.2).symm
  simp_rw [e]
  refine tendsto_integral_filter_of_dominated_convergence (fun q => C * major 0 q)
    ?_ ?_ ((integrable 0).const_mul C) ?_
  · filter_upwards [small hp mr p] with u hu
    exact ((rem_c hp mr z c hu.1 hu.2).comp
      (continuous_const.add continuous_id)).aestronglyMeasurable
  · filter_upwards [small hp mr p] with u hu
    filter_upwards [ae_off 0] with q hq using b u hu.1 hu.2 q hq
  · filter_upwards [ae_off 0] with q hq
    have s : 0 < sep M h z 0 p (p+q) := by
      rw [sep,add_zero]
      exact rn ((point_injective hp mr z).ne (by simpa using hq))
    have d := (residual_at M h z c (u:=(0,p)) s).comp (f:=fun u : State => (u,u.2+q))
      (continuousAt_id.prodMk_nhds (continuousAt_snd.add continuousAt_const))
    exact d.tendsto.mono_left nhdsWithin_le_nhds

omit hp mr in
lemma split_density (M h z : ℝ) (σ : Pair → ℂ) (u : State) (q : Pair) :
    actual M h z σ u q = leading M h z (factor M h σ) u q +
      residual M h z (factor M h σ) u q := by
  by_cases e : point M (h+u.1) z u.2 = point M h z q
  · simp [actual,leading,residual,factor,errorK,scalarK,sep,proj,e,combined,multipole,
      radialMode,unitMode,lift,R,axial]
  · simp only [actual,leading,residual,factor,errorK,proj,sep,scalar_eq e]
    ring

lemma leading_c (z : ℝ) {g : Pair → ℂ} (c : Continuous g) {u : State}
    (a : 0 < u.1) (b : u.1 < reach M h/2) : Continuous (leading M h z g u) := by
  have s : Continuous (fun q => sep M h z u.1 u.2 q) :=
    (continuous_const.sub (point_c M h z)).norm
  exact (continuous_ofReal.comp (continuous_const.div (s.pow 3)
    (fun q => pow_ne_zero _ (sep_pos hp mr a b z q).ne'))).mul c

theorem exterior_jump (z : ℝ) {σ : Pair → ℂ} (c : Continuous σ) (p : Pair) :
    Tendsto (fun u => ∫ q, actual M h z σ u q ∂ν) (approaching p)
      (𝓝 ((1/2:ℂ)*σ p + ∫ q, surfaceKernel M h z p q * σ q ∂ν)) := by
  have e (q : Pair) :
      surfaceKernel M h z p q * σ q = residual M h z (factor M h σ) (0,p) q := by
    have t := split_density M h z σ (0,p) q
    simpa only [surfaceKernel,actual,leading,zero_div,ofReal_zero,zero_mul,zero_add,add_zero] using t
  simp_rw [e]
  have f := factor_c M h c
  apply ((half_jump hp mr z c p).add (rem_limit hp mr z f p)).congr'
  filter_upwards [small hp mr p] with u hu
  erw [← integral_add (μ:=ν) ((leading_c hp mr z f hu.1 hu.2).integrable_of_hasCompactSupport
    (isClosed_tsupport _).isCompact) ((rem_c hp mr z f hu.1 hu.2).integrable_of_hasCompactSupport
      (isClosed_tsupport _).isCompact)]
  exact integral_congr_ae (.of_forall (fun q => (split_density M h z σ u q).symm))

end Jump
end Toroidal
end SingleWave.Physics

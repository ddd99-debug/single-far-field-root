import SFF.RescaledField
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

lemma scaled_limit {g : Pair → ℂ} (hg : Continuous g) (p : Pair) :
    Tendsto (fun u => ∫ x, clipped M h g u x) (approaching p)
      (𝓝 (∫ x, flatCore M h g (0,p) x)) := by
  obtain ⟨C,hC⟩ := isCompact_univ.exists_bound_of_continuousOn hg.continuousOn
  have cp := (norm_nonneg _).trans (hC p (mem_univ _))
  let d := 2*reach M h
  have dp : 0 < d := mul_pos zero_lt_two (reach_pos hp mr)
  refine tendsto_integral_filter_of_dominated_convergence (fun x => planeMass d d x * C)
    (.of_forall fun u => (clipped_meas M h hg u).aestronglyMeasurable) ?_
    ((pm_int dp dp).mul_const _) (.of_forall (clipped_point M h hg p))
  filter_upwards [small hp mr p] with u hu
  refine .of_forall fun x => ?_
  by_cases hx : u.1 • x ∈ window
  · rw [clipped,indicator_of_mem (show x ∈ (fun y => u.1 • y) ⁻¹' window from hx),flatCore,
      norm_mul,norm_real,Real.norm_eq_abs,abs_of_nonneg (by positivity :
        (Real.sqrt (denom M h u x)^3)⁻¹ ≥ 0)]
    refine mul_le_mul ?_ (hC _ (mem_univ _)) (norm_nonneg _) (pm_pos ..).le
    have j := lower_denom hp mr hu.1 hu.2 hx
    have b : 0 < 1+(d*x.1)^2+(d*x.2)^2 := by positivity
    have a := b.trans_le j
    exact (inv_le_inv₀ (by positivity : 0 < Real.sqrt (denom M h u x)^3)
      (pow_pos (Real.sqrt_pos.mpr b) 3)).mpr
        (pow_le_pow_left₀ (Real.sqrt_nonneg _) (Real.sqrt_le_sqrt j) _)
  · rw [clipped,indicator_of_notMem (show x ∉ (fun y => u.1 • y) ⁻¹' window from hx),
      norm_zero]
    exact mul_nonneg (pm_pos ..).le cp

theorem half_jump (z : ℝ) {σ : Pair → ℂ} (c : Continuous σ) (p : Pair) :
    Tendsto (fun u => ∫ q, leading M h z
      (fun q => (area M h q:ℂ) / fourPi * σ q) u q ∂ν)
      (approaching p) (𝓝 ((1/2:ℂ) * σ p)) := by
  let g := fun q => (area M h q:ℂ) / fourPi * σ q
  have hg : Continuous g :=
    ((continuous_ofReal.comp (area_c M h)).div_const _).mul c
  have hl := scaled_limit hp mr hg p
  have id : flatCore M h g (0,p) = fun x =>
      (planeMass (2*Real.pi*h) (2*Real.pi*rho M h p.1) x:ℂ) * g p := by
    funext x
    rw [flatCore,off_zero,denom_zero]
    rfl
  rw [id,integral_mul_const,integral_complex_ofReal,
    pm_integral (by positivity) (mul_pos (by positivity) (rho_pos hp mr p.1))] at hl
  have pr := rho_pos hp mr p.1
  have e : ((2*Real.pi/((2*Real.pi*h)*(2*Real.pi*rho M h p.1)):ℝ):ℂ) * g p =
      (1/2:ℂ)*σ p := by
    unfold g area fourPi
    push_cast
    have j := ofReal_ne_zero.mpr pr.ne'
    have a := ofReal_ne_zero.mpr hp.ne'
    have b := ofReal_ne_zero.mpr Real.pi_ne_zero
    field_simp
    ring
  rw [e] at hl
  apply hl.congr'
  filter_upwards [small hp mr p] with u hu
  exact (exact_rescale M h z hg hu.1).symm

end Jump
end Toroidal
end SingleWave.Physics

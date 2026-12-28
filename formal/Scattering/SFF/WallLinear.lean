import SFF.ResidualTaylor
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _

variable {L u s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)

include hl hs
lemma within_radius (θ : Direction) : ‖s • θ.val‖ ≤ L := by
  rw [norm_smul,θ.property,mul_one,Real.norm_eq_abs,abs_of_pos (by linarith [(band hs).1] : 0 < s)]
  linarith [(band hs).2]

lemma fixed_trace (w : Modes) : Continuous (fun θ : Direction => evaluate L w (s • θ.val)) :=
  (series_cont (by linarith : 0 < L) w).comp_continuous
    (by fun_prop)
    (fun θ => by rw [mem_closedBall,dist_zero_right]; exact within_radius hl hs θ)

lemma linear_c (u : ℝ) (w : Modes) : Continuous (firstRest L u s w) := by
  have k := fixed_trace hl hs w
  have c : Continuous μ := continuous_const.inner continuous_subtype_val
  unfold firstRest P₃ linearHeight eliminate
  fun_prop

lemma eval_add (θ : Direction) (v w : Modes) :
    evaluate L (v+w) (s • θ.val) = evaluate L v (s • θ.val) + evaluate L w (s • θ.val) := by
  have a (z) := (mode_sum z).of_norm_bounded
    (term_bound (by linarith : 0 < L) z (within_radius hl hs θ))
  unfold evaluate
  rw [← (a v).tsum_add (a w)]
  exact tsum_congr (fun i => add_mul (v i) (w i) _)

omit hl hs in
lemma eval_mul (θ : Direction) (w : Modes) (r : ℝ) :
    evaluate L (r • w) (s • θ.val) = (r:ℂ)*evaluate L w (s • θ.val) := by
  unfold evaluate
  rw [← tsum_mul_left]
  exact tsum_congr (fun i => by simp [term,lp.coeFn_smul,real_smul,mul_assoc])

def variation (hl : 30 ≤ L) (hs : s = a ∨ s = b) (u : ℝ) : Modes →ₗ[ℝ] C(Direction,ℝ) where
  toFun v := ⟨firstRest L u s v,linear_c hl hs _ v⟩
  map_add' v w := by
    apply ContinuousMap.ext
    intro θ
    simp only [ContinuousMap.coe_mk,ContinuousMap.add_apply,firstRest,linearHeight,eliminate,
      eval_add hl hs,add_re,add_im]
    ring
  map_smul' r v := by
    apply ContinuousMap.ext
    intro θ
    simp only [ContinuousMap.coe_mk,ContinuousMap.smul_apply,firstRest,linearHeight,eliminate,
      eval_mul,mul_re,mul_im,ofReal_re,ofReal_im,RingHom.id_apply,smul_eq_mul]
    ring

include hu
lemma variation_norm (w : Modes) :
    ‖variation hl hs u w‖ ≤ (4 * (|speed s| * (|a*s| * 2)) + 10) * ‖w‖ := by
  refine (ContinuousMap.norm_le _ (by positivity)).mpr fun θ => ?_
  change ‖firstRest L u s w θ‖ ≤ _
  have j := eval_bound (by linarith : 0 < L) w (within_radius hl hs θ)
  rw [Real.norm_eq_abs,firstRest,linearHeight,add_mul]
  refine (abs_add_le ..).trans ?_
  rw [abs_mul,abs_mul,abs_mul,abs_mul (10:ℝ),abs_of_pos (by norm_num : (0:ℝ)<10),
    mul_assoc (4:ℝ),mul_assoc |speed s|,mul_assoc |a*s|]
  gcongr
  · exact cubic_bound _
  · exact (pi_bound hu _).trans (mul_le_mul_of_nonneg_left j zero_le_two)
  exact (abs_im_le_norm _).trans j

def derivative (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) :=
  (variation hl hs u).mkContinuous _ (variation_norm hl hu hs)

end Deform
end Central
end SingleWave.Physics

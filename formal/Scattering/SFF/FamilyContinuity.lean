import SFF.FreeTrace
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

variable {X : Type} [TopologicalSpace X] {L : ℝ}
  {t q : X → ℂ} {V : X → Modes} {T : X → Direction}
lemma solid_c (ht : Continuous t) (hq : Continuous q) (n : ℕ) :
    Continuous (fun x => solid n (t x) (q x)) := by
  induction n using Nat.twoStepInduction with
  | zero => exact continuous_const
  | one => exact ht
  | more n a b =>
    simp only [solid]
    exact ((continuous_const.mul ht).mul b).sub ((continuous_const.mul hq).mul a)

variable (hl : 30 ≤ L)
include hl

lemma field_c (ht : Continuous t) (hq : Continuous q)
    (bt : ∀ x, ‖t x‖ ≤ 10) (bq : ∀ x, ‖q x‖ ≤ 10^2) (v : Modes) :
    Continuous (fun x => localField L v (t x) (q x)) := by
  refine continuous_tsum (f:=fun n x => modeTerm L v (t x) (q x) n)
    (fun n => ?_) ((mode_sum v).mul_right (Real.exp (10^2/6))) (fun n x =>
      term_estimate v (bt x) (bq x) (by linarith) (by linarith) n)
  exact continuous_const.mul (((solid_c ht hq n).mul
    ((entire n).continuous.comp hq)).div_const _)

lemma field_diff (v w : Modes) {x z : ℂ} (hx : ‖x‖ ≤ 10) (hz : ‖z‖ ≤ 10^2) :
    localField L (v-w) x z = localField L v x z - localField L w x z := by
  have j (v) := (ball_estimate (L:=L) (by linarith) (by linarith) v hx hz).1
  rw [localField,localField,localField,← (j v).tsum_sub (j w)]
  exact tsum_congr fun n => by simp [modeTerm,sub_mul]

lemma joint_c (ht : Continuous t) (hq : Continuous q) (hv : Continuous V)
    (bt : ∀ x, ‖t x‖ ≤ 10) (bq : ∀ x, ‖q x‖ ≤ 10^2) :
    Continuous (fun x => localField L (V x) (t x) (q x)) := by
  apply continuous_iff_continuousAt.mpr
  intro x
  have z : Tendsto (fun y => ‖V y - V x‖ * Real.exp (10^2/6)) (𝓝 x) (𝓝 0) := by
    simpa using (((hv.sub (continuous_const (y:=V x))).norm.tendsto x).mul_const
      (Real.exp (10^2/6)))
  have d : Tendsto (fun y => localField L (V y - V x) (t y) (q y)) (𝓝 x) (𝓝 0) := by
    rw [tendsto_zero_iff_norm_tendsto_zero]
    exact squeeze_zero (fun _ => norm_nonneg _) (fun y =>
      (ball_estimate (L:=L) (by linarith) (by linarith) (V y-V x) (bt y) (bq y)).2) z
  have g := d.add ((field_c hl ht hq bt bq (V x)).tendsto x)
  simp_rw [field_diff hl _ _ (bt _) (bq _),sub_add_cancel,zero_add] at g
  exact g

lemma eval_c {r : X → ℝ} (ht : Continuous T) (hv : Continuous V)
    (hr : Continuous r) (b : ∀ x, r x ∈ Ioo 0 8) :
    Continuous (fun x => evaluate L (V x) (r x • (T x).val)) := by
  have tn : Continuous (fun x => r x • (T x).val) :=
    hr.smul (continuous_subtype_val.comp ht)
  have s (x) : ‖r x • (T x).val‖ ≤ 10 := by
    rw [norm_smul,(T x).property,mul_one,Real.norm_eq_abs,abs_of_pos (b x).1]
    linarith [(b x).2]
  simp_rw [← agrees]
  refine joint_c hl (continuous_ofReal.comp (continuous_const.inner tn))
    ((continuous_ofReal.comp tn.norm).pow 2) hv (fun x => ?_) (fun x => ?_)
  · rw [norm_real,Real.norm_eq_abs]
    exact (abs_real_inner_le_norm ..).trans (by rw [axis.property,one_mul];exact s x)
  · rw [norm_pow,norm_real,Real.norm_eq_abs,abs_of_nonneg (norm_nonneg _)]
    exact pow_le_pow_left₀ (norm_nonneg _) (s x) _

end Deform
end Central
end SingleWave.Physics

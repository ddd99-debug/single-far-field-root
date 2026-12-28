import SFF.MovingPole
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
namespace Singular

open Disk Scattering
namespace Weak
variable {W : Pair → Pair → ℂ} (w : Weak W)
include w

lemma paired (p : Pair) (f : Meridian) :
    Integrable (fun q => W p q * f q.1) ν :=
  (w.int p).mul_bdd (f.continuous.comp continuous_fst).aestronglyMeasurable
    (.of_forall fun q => f.norm_coe_le_norm q.1)

def linear (p : Pair) : Meridian →ₗ[ℂ] ℂ where
  toFun f := ∫ q, W p q * f q.1 ∂ν
  map_add' f g := by
    simp only [ContinuousMap.add_apply,mul_add,integral_add (w.paired p f) (w.paired p g)]
  map_smul' r f := by
    simp only [ContinuousMap.smul_apply,RingHom.id_apply,smul_eq_mul,← integral_const_mul]
    exact integral_congr_ae (.of_forall (fun _ => mul_left_comm ..))

omit w in
lemma integrate_pair {L : Pair → ℂ} (h : Integrable L ν) (f : Meridian) :
    ‖∫ q, L q * f q.1 ∂ν‖ ≤ (∫ q, ‖L q‖ ∂ν) * ‖f‖ := by
  rw [← integral_mul_const]
  apply (norm_integral_le_integral_norm _).trans
  exact integral_mono (h.mul_bdd (f.continuous.comp continuous_fst).aestronglyMeasurable
    (.of_forall fun q => f.norm_coe_le_norm q.1)).norm (h.norm.mul_const _) fun q =>
      by rw [norm_mul];exact mul_le_mul_of_nonneg_left (f.norm_coe_le_norm _) (norm_nonneg _)

def row (p : Pair) : Row :=
  (w.linear p).mkContinuous _ (integrate_pair (w.int p))

lemma row_diff (x p : Pair) :
    ‖w.row x - w.row p‖ ≤ ∫ q, ‖W x q - W p q‖ ∂ν := by
  apply ContinuousLinearMap.opNorm_le_bound _ (integral_nonneg fun _ => norm_nonneg _)
  intro f
  change ‖(∫ q, W x q * f q.1 ∂ν) - (∫ q, W p q * f q.1 ∂ν)‖ ≤ _
  rw [← integral_sub (w.paired x f) (w.paired p f)]
  simp_rw [← sub_mul]
  exact integrate_pair ((w.int x).sub (w.int p)) f

lemma row_c : Continuous w.row := by
  apply continuous_iff_continuousAt.mpr
  intro p
  apply (Metric.continuousAt_iff (f:=w.row) (a:=p)).mpr
  intro ε he
  obtain ⟨δ,hd,b⟩ := Metric.eventually_nhds_iff.mp ((w.norm_cont p).eventually
    (gt_mem_nhds he))
  refine ⟨δ,hd,fun x hx => ?_⟩
  erw [dist_eq_norm (w.row x) (w.row p)]
  exact (w.row_diff x p).trans_lt (b hx)

def meridianRows : C(Turn,Row) :=
  ⟨fun a => w.row (a,0),w.row_c.comp (continuous_id.prodMk continuous_const)⟩

def operator : Op Meridian := rows w.meridianRows

theorem op_compact : IsCompactOperator w.operator := rows_compact _
theorem op_value (f : Meridian) (a : Turn) :
    w.operator f a = ∫ q, W (a,0) q * f q.1 ∂ν := rfl

end Weak
end Singular
end Toroidal
end SingleWave.Physics

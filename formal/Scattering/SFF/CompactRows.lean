import SFF.Restriction
import Mathlib.Topology.UniformSpace.Ascoli
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Scattering Disk

abbrev Row := Meridian →L[ℂ] ℂ
local instance : PseudoMetricSpace Row := inferInstance
local instance : SeminormedAddCommGroup Row := inferInstance
def rowsLin (B : C(Turn, Row)) : Meridian →ₗ[ℂ] Meridian where
  toFun f := ⟨fun a => B a f,B.continuous.clm_apply continuous_const⟩
  map_add' f g := by ext a;exact (map_add (B a) f g)
  map_smul' r f := by ext a;exact (map_smul (B a) r f)

lemma row_bound (B : C(Turn,Row)) (f : Meridian) :
    ‖rowsLin B f‖ ≤ ‖B‖*‖f‖ := by
  refine ((rowsLin B f).norm_le (by positivity)).mpr fun a =>
    ((B a).le_opNorm f).trans (mul_le_mul_of_nonneg_right (B.norm_coe_le_norm a)
      (norm_nonneg _))

def rows (B : C(Turn,Row)) : Op Meridian :=
  (rowsLin B).mkContinuous ‖B‖ (row_bound B)

theorem rows_compact (B : C(Turn,Row)) : IsCompactOperator (rows B) := by
  let S : Set Meridian := rows B '' Metric.closedBall (0:Meridian) 1
  have h : Equicontinuous (fun f : S => (f.val : Turn → ℂ)) := by
    intro a
    refine Metric.equicontinuousAt_iff.mpr fun ε he => ?_
    have t : Continuous (fun b => ‖B a - B b‖) := (continuous_const.sub B.continuous).norm
    obtain ⟨δ,p,q⟩ := Metric.continuousAt_iff.mp (t.continuousAt (x:=a)) ε he
    refine ⟨δ,p,fun b hb f => ?_⟩
    obtain ⟨g,hg,ef⟩ := f.property
    rw [Metric.mem_closedBall,dist_zero_right] at hg
    rw [← ef,dist_eq_norm]
    change ‖(B a - B b) g‖ < ε
    refine ((B a - B b).le_opNorm g).trans_lt ?_
    refine (mul_le_of_le_one_right (norm_nonneg _) hg).trans_lt ?_
    simpa using q hb
  apply (isCompactOperator_iff_isCompact_closure_image_closedBall
    (rows B).toLinearMap one_pos).mpr
  change IsCompact (closure S)
  have : T2Space (UniformOnFun Turn ℂ {s | IsCompact s}) :=
    UniformOnFun.t2Space_of_covering (eq_univ_iff_forall.mpr fun a =>
      mem_sUnion.mpr ⟨{a},isCompact_singleton,mem_singleton a⟩)
  refine ArzelaAscoli.isCompact_closure_of_isClosedEmbedding
    (F:=fun f : Meridian => (f : Turn → ℂ)) (𝔖:={s | IsCompact s}) (fun _ h => h)
    ContinuousMap.isUniformEmbedding_toUniformOnFunIsCompact.isClosedEmbedding
    (fun s _ => h.equicontinuousOn s) ?_
  intro _ _ a _
  refine ⟨_,isCompact_closedBall (0:ℂ) ‖B‖,?_⟩
  rintro f ⟨g,hg,rfl⟩
  rw [Metric.mem_closedBall,dist_zero_right] at hg ⊢
  exact ((rowsLin B g).norm_coe_le_norm a).trans
    ((row_bound B g).trans (mul_le_of_le_one_right (norm_nonneg _) hg))

end Toroidal
end SingleWave.Physics

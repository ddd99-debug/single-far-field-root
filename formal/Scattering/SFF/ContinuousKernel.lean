import SFF.CompactRows
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Scattering Disk

open ArrayData
abbrev Ports := C(Pair,ℂ)
lemma kernel_int (A : Ports) (f : Meridian) :
    Integrable (fun p : Pair => A p * f p.1) (μ.prod μ) :=
  (A.continuous.mul (f.continuous.comp continuous_fst)).integrable_of_hasCompactSupport
    (isClosed_tsupport _).isCompact

def act (A : Ports) : Meridian →ₗ[ℂ] ℂ where
  toFun f := ∫ p, A p * f p.1 ∂μ.prod μ
  map_add' f g := by
    simp only [ContinuousMap.add_apply,mul_add,integral_add (kernel_int A f) (kernel_int A g)]
  map_smul' r f := by
    simp only [ContinuousMap.smul_apply,RingHom.id_apply,smul_eq_mul,← integral_const_mul]
    exact integral_congr_ae (.of_forall (fun _ => mul_left_comm ..))

lemma act_bound (A : Ports) (f : Meridian) : ‖act A f‖ ≤ ‖A‖*‖f‖ := by
  have t : ∀ᵐ p ∂μ.prod μ, ‖A p * f p.1‖ ≤ ‖A‖*‖f‖ := .of_forall fun p => by
    rw [norm_mul]
    exact mul_le_mul (A.norm_coe_le_norm _) (f.norm_coe_le_norm _) (norm_nonneg _) (norm_nonneg _)
  change ‖∫ p, A p * f p.1 ∂μ.prod μ‖ ≤ _
  simpa [Measure.real] using norm_integral_le_of_norm_le_const t

def momentLin : Ports →ₗ[ℂ] Row :=
     { toFun A := (act A).mkContinuous ‖A‖ (act_bound A)
       map_add' := by
         intro A B
         ext f
         change (∫ p, (A p+B p)*f p.1 ∂μ.prod μ) = act A f + act B f
         simp only [add_mul,integral_add (kernel_int A f) (kernel_int B f)]
         rfl
       map_smul' := by
         intro r A
         ext f
         change (∫ p, r * A p * f p.1 ∂μ.prod μ) = r * (∫ p, A p * f p.1 ∂μ.prod μ)
         simp only [mul_assoc,integral_const_mul] }

lemma moment_bound (A : Ports) : ‖momentLin A‖ ≤ 1 * ‖A‖ := by
  rw [one_mul]
  exact (momentLin A).opNorm_le_bound (norm_nonneg A) (act_bound A)

def moment : Ports →L[ℂ] Row where
  toLinearMap := momentLin
  cont := by
    refine continuous_iff_continuousAt.mpr fun x => ?_
    apply (Metric.continuousAt_iff (f:=(momentLin : Ports → Row)) (a:=x)).mpr
    intro ε he
    refine ⟨ε,he,fun y hy => ?_⟩
    erw [dist_eq_norm (momentLin y) (momentLin x),← map_sub]
    erw [dist_eq_norm y x] at hy
    exact lt_of_le_of_lt (moment_bound (y-x)) (show 1*‖y-x‖ < ε by simpa using hy)

def kernelRows (B : C(Turn × Pair, ℂ)) : C(Turn,Row) :=
  ⟨fun a => moment (B.curry a),moment.continuous.comp B.curry.continuous⟩

def integralOp (B : C(Turn × Pair, ℂ)) := rows (kernelRows B)
theorem integralOp_apply (B : C(Turn × Pair, ℂ)) (f : Meridian) (a : Turn) :
    integralOp B f a = ∫ p : Pair, B (a,p) * f p.1 ∂μ.prod μ := rfl
theorem integralOp_compact (B : C(Turn × Pair, ℂ)) : IsCompactOperator (integralOp B) :=
  rows_compact _

end Toroidal
end SingleWave.Physics

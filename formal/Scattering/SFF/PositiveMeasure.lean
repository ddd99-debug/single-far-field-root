import SFF.PhysicalLayer
import Mathlib.MeasureTheory.Integral.RieszMarkovKakutani.Real
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

variable {P : Type} [TopologicalSpace P] [CompactSpace P] [T2Space P]
  [MeasurableSpace P] [BorelSpace P]

abbrev RealTest (P : Type) [TopologicalSpace P] := CompactlySupportedContinuousMap P ℝ
def liftReal : RealTest P →ₗ[ℝ] C(P,ℂ) where
  toFun f := ⟨fun p => f p,continuous_ofReal.comp f.continuous⟩
  map_add' f g := ContinuousMap.ext fun p => ofReal_add _ _
  map_smul' c f := ContinuousMap.ext fun p => by
    change (↑(c * f p):ℂ) = c • (f p:ℂ)
    rw [real_smul,ofReal_mul]

omit [MeasurableSpace P] [BorelSpace P] [CompactSpace P] [T2Space P] in
lemma lift_val (f : RealTest P) (p) : liftReal f p = (f p:ℂ) := rfl

variable (ν : Measure P) [IsFiniteMeasure ν]
omit [T2Space P] in
lemma int_c (f : C(P,ℂ)) : Integrable f ν :=
  f.continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

def integral_real : RealTest P →ₗ[ℝ] ℝ where
  toFun f := ∫ p, f p ∂ν
  map_add' f g := integral_add (f.continuous.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _))
    (g.continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
  map_smul' c _ := integral_const_mul c _

lemma positive_measure (T : RealTest P →ₗ[ℝ] ℝ) (C : ℝ)
    (h : ∀ f, 0 ≤ f → |T f| ≤ C * integral_real ν f) :
    ∃ μ : Measure P, IsFiniteMeasure μ ∧ ∀ f : RealTest P,
      ∫ p, f p ∂μ = C * (∫ p, f p ∂ν) + T f := by
  let L : RealTest P →ₗ[ℝ] ℝ := C • integral_real ν + T
  have a (f) (hf : 0 ≤ f) : 0 ≤ L f := by
    change 0 ≤ C * integral_real ν f + T f
    linarith [(abs_le.mp (h f hf)).1]
  let Q := PositiveLinearMap.mk₀ L a
  exact ⟨RealRMK.rieszMeasure Q,inferInstance,RealRMK.integral_rieszMeasure Q⟩

end Duality
end Toroidal
end SingleWave.Physics

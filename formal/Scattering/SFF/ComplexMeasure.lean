import SFF.PositiveMeasure
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

variable {P : Type} [TopologicalSpace P] [CompactSpace P] [T2Space P]
  [MeasurableSpace P] [BorelSpace P]

variable (ν : Measure P) [IsFiniteMeasure ν] (l : C(P,ℂ) →ₗ[ℂ] ℂ) {C : ℝ}

lemma represent (bound : ∀ f : C(P,ℂ), ‖l f‖ ≤ C * ∫ p, ‖f p‖ ∂ν) :
    ∃ α β : Measure P, IsFiniteMeasure α ∧ IsFiniteMeasure β ∧ ∀ f : C(P,ℂ),
      l f = (∫ p, f p ∂α) + I * (∫ p, f p ∂β) + (-(1+I)*↑C) * ∫ p, f p ∂ν := by
  let T := (l.restrictScalars ℝ).comp (liftReal (P:=P))
  have h (f : RealTest P) (hf : 0 ≤ f) : ‖l (liftReal f)‖ ≤ C * integral_real ν f := by
    refine (bound _).trans_eq ?_
    congr 1
    exact integral_congr_ae (.of_forall fun p => by
      dsimp only
      rw [lift_val,norm_real,Real.norm_eq_abs,abs_of_nonneg (show 0 ≤ f p from hf p)])
  obtain ⟨α,a,ea⟩ := positive_measure ν (reCLM.toLinearMap.comp T) C
    (fun f p => (abs_re_le_norm _).trans (h f p))
  obtain ⟨β,b,eb⟩ := positive_measure ν (imCLM.toLinearMap.comp T) C
    (fun f p => (abs_im_le_norm _).trans (h f p))
  change ∀ f : RealTest P, ∫ p, f p ∂α = _ + (l (liftReal f)).re at ea
  change ∀ f : RealTest P, ∫ p, f p ∂β = _ + (l (liftReal f)).im at eb
  refine ⟨α,β,a,b,fun f => ?_⟩
  let r : RealTest P := ⟨⟨fun p => (f p).re,continuous_re.comp f.continuous⟩,
    HasCompactSupport.of_compactSpace _⟩
  let s : RealTest P := ⟨⟨fun p => (f p).im,continuous_im.comp f.continuous⟩,
    HasCompactSupport.of_compactSpace _⟩
  have eq : l f = l (liftReal r) + I*l (liftReal s) := by
    rw [← smul_eq_mul,← map_smul,← map_add]
    congr 1
    exact ContinuousMap.ext fun p => by
      change f p = ↑(f p).re + I * ↑(f p).im
      rw [mul_comm,re_add_im]
  have ra (μ : Measure P) [IsFiniteMeasure μ] :
      (∫ p, f p ∂μ).re = ∫ p, r p ∂μ := (integral_re (int_c μ f)).symm
  have sa (μ : Measure P) [IsFiniteMeasure μ] :
      (∫ p, f p ∂μ).im = ∫ p, s p ∂μ := (integral_im (int_c μ f)).symm
  rw [eq]
  apply Complex.ext <;> simp [mul_re,mul_im,ra,sa,ea,eb] <;> ring

end Duality
end Toroidal
end SingleWave.Physics

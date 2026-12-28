import SFF.WeightedKernel
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Superposition MeasureTheory
variable {P : Type} [TopologicalSpace P] [CompactSpace P] [MeasurableSpace P]
  [OpensMeasurableSpace P] (μ : Measure P) [IsFiniteMeasure μ] {Y : P → Source}

def potential (Y : P → Source) := pot μ Y K
def farIntegral (Y : P → Source) := patternAt (pot μ Y KFar)
def away (Y : P → Source) (x : Space) := ∀ p, x ≠ (Y p).1

theorem layer_pde (c : Continuous Y) {x : Space} (h : away Y x) :
    Helmholtz 1 (potential μ Y) x := by
  have s : Smooth Y K 2 x := fun p => kernel_joint (h p)
  exact s.helmholtz μ c fun p => weighted_pde (h p)

theorem layer_chart (c : Continuous Y) {B : ℝ} (hb : 0 ≤ B) (b : ∀ p, ‖(Y p).1‖ ≤ B) :
    Chart (potential μ Y) (pot μ Y KFar) (scale B) := by
  refine ⟨scale_pos hb,fun a ha => ?_,fun r hr θ => ?_,fun r hr θ => ?_⟩
  · have s : Smooth Y KFar 1 a :=
      fun p => kernel_joint_far (offset_ne (scale_bound (b p)) ha)
    exact s.pot_smooth μ c
  · exact (layer_pde μ c (fun p => ray_off (scale_lt (b p) hr) θ)).1.differentiableAt
      (by norm_num)
  · unfold potential ray pot
    rw [← integral_const_mul]
    refine integral_congr_ae (.of_forall fun p => ?_)
    change (Y p).2.2 * combined _ _ _ = _ * ((Y p).2.2 * combinedChart _ _ _)
    rw [(kernel_chart (b p) (Y p).2.1).eqn r hr θ]
    unfold ray
    ring

theorem layer_radiates (c : Continuous Y) :
    Sommerfeld 1 (potential μ Y) ∧ Far 1 (potential μ Y) (farIntegral μ Y) := by
  obtain ⟨B,b⟩ := isCompact_univ.exists_bound_of_continuousOn c.fst.continuousOn
  have g := layer_chart μ c (le_max_left 0 B) (fun p => le_max_of_le_right (b p (mem_univ _)))
  exact ⟨g.outgoing,g.far⟩

theorem layer_off_support (c : Continuous Y) :
    ExteriorWave 1 (range (fun p => (Y p).1)) (potential μ Y) (farIntegral μ Y) := by
  obtain ⟨u,v⟩ := layer_radiates μ c
  exact ⟨fun _ h => (layer_pde μ c (fun p e => h ⟨p,e.symm⟩)).1.continuousAt.continuousWithinAt,
    fun _ h => layer_pde μ c (fun p e => h (subset_closure ⟨p,e.symm⟩)),u,v⟩

omit [TopologicalSpace P] [OpensMeasurableSpace P] [CompactSpace P] [IsFiniteMeasure μ] in
lemma far_formula (Y : P → Source) (θ : Direction) :
    farIntegral μ Y θ = ∫ p, (Y p).2.2 * exp (-I*(inner ℝ θ.val (Y p).1:ℂ)) *
      (-I*(inner ℝ θ.val (Y p).2.1:ℂ)-I) ∂μ := by
  unfold farIntegral patternAt ray pot
  rw [← integral_smul]
  refine integral_congr_ae (.of_forall fun p => ?_)
  have t : fourPi ≠ 0 := mul_ne_zero (by norm_num) (ofReal_ne_zero.mpr Real.pi_ne_zero)
  simp only [KFar,combinedChart,Pi.smul_apply,Pi.add_apply,profile,delay,offset,zero_smul,sub_zero,
    θ.property,one_pow,zero_mul,add_zero,axial,unitMode,ofReal_zero,blade,
    ofReal_one,inv_one,mul_one,smul_eq_mul,real_smul,ofReal_mul,ofReal_ofNat]
  rw [← show fourPi = (4:ℂ) * ↑Real.pi from rfl]
  push_cast
  rw [real_inner_comm θ.val (Y p).2.1]
  ring_nf
  field_simp

end SingleWave.Physics

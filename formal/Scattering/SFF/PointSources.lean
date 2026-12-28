import SFF.ProbeContinuous
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

variable {P : Type} [TopologicalSpace P] [CompactSpace P] [T2Space P]
  [MeasurableSpace P] [BorelSpace P]

def monopoles (s : P → Space) (c : ℂ) (p : P) : Source := (s p,0,c*I*fourPi)

def directionTest (s : P → Space) (θ : Direction) (p : P) :=
  exp (-I*↑(inner ℝ θ.val (s p)))

lemma nonzero : fourPi ≠ 0 := mul_ne_zero (by norm_num) (ofReal_ne_zero.mpr Real.pi_ne_zero)

lemma one_source (x y : Space) (c : ℂ) :
    c*I*fourPi * combined y 0 x = c * fundamental x y := by
  have e : fundamental x y = fourPi * phi x y := by
    unfold fundamental signal phi radial R
    rw [dist_eq_norm,ofReal_inv,div_eq_mul_inv,mul_inv,← mul_assoc,← mul_assoc,
      mul_right_comm fourPi, mul_inv_cancel₀ nonzero,one_mul]
  rw [e,phi_mono]
  have z : multipole y 1 (axial y 0) x = 0 := by simp [multipole,axial]
  rw [combined,Pi.add_apply,Pi.smul_apply,Pi.smul_apply,z,smul_zero,zero_add,smul_eq_mul]
  ring

variable (ν : Measure P) [IsFiniteMeasure ν] (s : P → Space) (c : ℂ)
omit [TopologicalSpace P] [CompactSpace P] [T2Space P] [BorelSpace P] [IsFiniteMeasure ν] in
lemma exact_pot (x : Space) :
    potential ν (monopoles s c) x = c * ∫ p, fundamental x (s p) ∂ν := by
  unfold potential Superposition.pot
  rw [← integral_const_mul]
  exact integral_congr_ae (.of_forall fun p => one_source x (s p) c)

omit [TopologicalSpace P] [CompactSpace P] [T2Space P] [BorelSpace P] [IsFiniteMeasure ν] in
lemma exact_far (θ : Direction) :
    farIntegral ν (monopoles s c) θ = fourPi*c * ∫ p, directionTest s θ p ∂ν := by
  rw [far_formula,← integral_const_mul]
  refine integral_congr_ae (.of_forall fun p => ?_)
  simp only [monopoles,directionTest,inner_zero_right,ofReal_zero,mul_zero,zero_sub]
  linear_combination -(c*fourPi*exp (-I*↑(inner ℝ θ.val (s p)))) * I_sq

omit [T2Space P] in
lemma freely (h : Continuous s) :
    ExteriorWave 1 (range s) (potential ν (monopoles s c)) (farIntegral ν (monopoles s c)) :=
  layer_off_support _ (h.prodMk (continuous_const.prodMk continuous_const))

end Duality
end Toroidal
end SingleWave.Physics

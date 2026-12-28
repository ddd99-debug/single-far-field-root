import SFF.TailMass
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

def mix (n : ℕ) (f : Meridian) (p q : Pair) := tail n p q * ‖f q.1‖

lemma mix_col (n : ℕ) (f : Meridian) (q : Pair) :
    ∫ p, mix n f p q ∂ν = mass n * ‖f q.1‖ := by
  simp only [mix,tail_sym n _ q,integral_mul_const,mass_eq]

lemma mix_int (n : ℕ) (f : Meridian) : Integrable (Function.uncurry (mix n f)) (ν.prod ν) := by
  have t : Measurable (Function.uncurry (mix n f)) := by
    unfold Function.uncurry mix tail major
    fun_prop
  refine (integrable_prod_iff' t.aestronglyMeasurable).mpr ⟨.of_forall fun q => ?_,?_⟩
  · simp only [Function.uncurry,mix,tail_sym n _ q]
    exact (tail_int n q).mul_const _
  · have nn (p q) : 0 ≤ mix n f p q := mul_nonneg (tail_pos ..) (norm_nonneg _)
    simp only [Function.uncurry,Real.norm_eq_abs,abs_of_nonneg (nn ..),mix_col]
    exact (wt_int f).const_mul _

lemma mix_row (n : ℕ) (f : Meridian) (p : Pair) : Integrable (mix n f p) ν :=
  (tail_int n p).mul_bdd (wt_int f).aestronglyMeasurable
    (.of_forall fun q => by rw [norm_norm];exact f.norm_coe_le_norm q.1)

lemma mix_sup (n : ℕ) (f : Meridian) (p : Pair) :
    (∫ q, mix n f p q ∂ν) ≤ mass n * ‖f‖ := by
  rw [← mass_eq n p,← integral_mul_const]
  exact integral_mono (mix_row n f p) ((tail_int n p).mul_const _) fun q =>
    mul_le_mul_of_nonneg_left (f.norm_coe_le_norm _) (tail_pos ..)

lemma mix_total (n : ℕ) (f : Meridian) :
    (∫ p, ∫ q, mix n f p q ∂ν ∂ν) = mass n * wt f := by
  rw [integral_integral_swap (mix_int n f)]
  simp only [mix_col,integral_const_mul,wt]

end Duality
end Toroidal
end SingleWave.Physics

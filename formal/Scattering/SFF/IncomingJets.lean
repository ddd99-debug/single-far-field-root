import SFF.ThirdSource
import SFF.Controls
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

open scoped ComplexConjugate
lemma incoming (x : ℝ) : orbit (nearby D x (-I)) ∈ attainable D := by
  apply sufficient D
  intro l v
  exact (opposite D l v x).symm.trans (extinction D l v x)

lemma reflect (x : ℝ) : star (mode D 0 x) = I • nearby D x (-I) := by
  rw [base_mode]
  apply ContinuousMap.ext
  intro p
  rw [ContinuousMap.star_apply,ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.smul_apply,
    smul_eq_mul,star_def]
  simp only [nearby,ContinuousMap.coe_mk,map_mul,map_neg,conj_I,neg_neg,map_div₀,← exp_conj,conj_ofReal]

lemma reflected_jets (x : ℝ) :
    orbit (star (mode D 0 x)) ∈ attainable D ∧ orbit (star (dipole D x)) ∈ attainable D ∧
    orbit (star (quad D x)) ∈ attainable D ∧ orbit (star (cubic D x)) ∈ attainable D := by
  have a (t) : orbit (star (mode D 0) t) ∈ attainable D := by
    rw [ContinuousMap.star_apply,reflect,map_smul]
    exact (attainable D).smul_mem _ (incoming D _)
  have b := derive D _ (star (dipole D)) (fun x p => (mode_d D p x 0).star) a
  have c := derive D _ (star (quad D)) (fun x p => (dipole_d D x p).star) b
  exact ⟨a x,b x,c x,derive D _ (star (cubic D)) (fun x p => (quad_d D x p).star) c x⟩

def z2 (x : ℝ) : TestSpace N := (3/2:ℂ) • quad D x + (1/2:ℂ) • mode D 0 x

lemma lower_modes (x : ℝ) :
    orbit (z2 D x) ∈ attainable D ∧ orbit (star (z2 D x)) ∈ attainable D := by
  have a := jets D x
  have b := reflected_jets D x
  rw [z2,star_add,star_smul,star_smul,map_add,map_add,map_smul,map_smul,map_smul,map_smul]
  exact ⟨(attainable D).add_mem ((attainable D).smul_mem _ a.2.2.1)
    ((attainable D).smul_mem _ a.1),(attainable D).add_mem
      ((attainable D).smul_mem _ b.2.2.1) ((attainable D).smul_mem _ b.1)⟩

end Duality
end Toroidal
end SingleWave.Physics

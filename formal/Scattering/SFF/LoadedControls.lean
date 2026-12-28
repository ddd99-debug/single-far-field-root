import SFF.ControlModes
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

open Seed
open scoped ComplexConjugate
def Qfield (j : ℕ) (u χ : ℝ) : Wave := fun y =>
  control j u χ (inner ℝ axis.val y / ‖y‖) ‖y‖

def controlData (j : ℕ) (u χ : ℝ) :=
  (controlCoeff j u χ / 2) • (harmon D j + star (harmon D j))

lemma control_values {j : ℕ} (h : j = 1 ∨ j = 2) (u χ : ℝ) (p : Param N) :
    controlData D j u χ p = Qfield j u χ (D.surface p) := by
  rw [controlData,ContinuousMap.smul_apply,ContinuousMap.add_apply,ContinuousMap.star_apply,
    smul_eq_mul,star_def,harmon_val D h,Qfield,Seed.control]
  simp only [ric,map_mul,map_div₀,map_add,conj_ofReal,conj_I,sphJ,ofReal_div,Seed.J]
  ring

lemma controls_mem {j : ℕ} (h : j = 1 ∨ j = 2) (u χ : ℝ) :
    orbit (controlData D j u χ) ∈ attainable D := by
  rw [controlData,map_smul,map_add]
  apply (attainable D).smul_mem
  rcases h with rfl | rfl
  · exact (attainable D).add_mem (jets D _).2.1 (reflected_jets D _).2.1
  exact (attainable D).add_mem (lower_modes D _).1 (lower_modes D _).2

def seedData (u χ : ℝ) := c₀ χ • mode D 0 0 + c₃ u χ • z3 D 0
lemma seed_values (u χ : ℝ) (p : Param N) :
    seedData D u χ p = w 0 axis u χ (D.surface p) := by
  rw [seedData,ContinuousMap.add_apply,ContinuousMap.smul_apply,ContinuousMap.smul_apply,
    z3_val,zero_smul,w,Pi.add_apply,Pi.smul_apply,Pi.smul_apply]
  have e : mode D 0 0 p = multipole 0 0 unitMode (D.surface p) := by
    change radialMode 0 (distFlow D 0 p) = _
    simp [distFlow,multipole,unitMode,lift,R]
  rw [e]

lemma seed_mem (u χ : ℝ) : orbit (seedData D u χ) ∈ attainable D := by
  rw [seedData,map_add,map_smul,map_smul]
  exact (attainable D).add_mem ((attainable D).smul_mem _ (jets D 0).1)
    ((attainable D).smul_mem _ (z3_mem D 0))

end Duality
end Toroidal
end SingleWave.Physics

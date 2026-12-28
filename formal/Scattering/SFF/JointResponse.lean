import SFF.LoadCatalog
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

def controlled (u χ : ℝ) (c : ℂ) :=
  w 0 axis u χ + c.re • Qfield 1 u χ + c.im • Qfield 2 u χ

lemma real_mem {q : Wave} (hq : q ∈ loads D) (c : ℝ) : c • q ∈ loads D := by
  have e : c • q = (c:ℂ) • q := by
    funext x
    rw [Pi.smul_apply,Pi.smul_apply,real_smul,smul_eq_mul]
  rw [e]
  exact (loads D).smul_mem _ hq

lemma joint_mem (u χ : ℝ) (c : ℂ) : controlled u χ c ∈ loads D :=
  (loads D).add_mem ((loads D).add_mem (seed_load D u χ)
    (real_mem D (control_load D (.inl rfl) u χ) _))
    (real_mem D (control_load D (.inr rfl) u χ) _)

abbrev SolutionMap := Wave →ₗ[ℂ] Wave × Pattern

/-- All of these fields are scattered by one fixed ring array.
    Only the indicated loads and their linear combinations are needed. -/
structure Solver (C : Body) where
  S : SolutionMap
  primary : Response C (plane 1 axis) (S (plane 1 axis))
  secondary : ∀ u χ c, Response C (controlled u χ c) (S (controlled u χ c))
  total : ∀ u χ c, Response C (plane 1 axis + controlled u χ c)
    (S (plane 1 axis + controlled u χ c))

theorem ring_solver {C : Body} (h : Rings axis C) : Nonempty (Solver C) := by
  obtain ⟨_,_,A,rfl⟩ := array_of_rings h
  obtain ⟨S,q⟩ := section_exists A
  exact ⟨S,q _ (plane_load A),fun u χ c => q _ (joint_mem A u χ c),
    fun u χ c => q _ ((loads A).add_mem (plane_load A) (joint_mem A u χ c))⟩

lemma control_zero (u χ : ℝ) : controlled u χ 0 = w 0 axis u χ := by simp [controlled]

namespace Solver
variable {C : Body} (s : Solver C)

def returned := (LinearMap.fst ℂ Wave Pattern).comp s.S

theorem original (u χ : ℝ) :
    Response C (plane 1 axis+w 0 axis u χ) (s.S (plane 1 axis+w 0 axis u χ)) := by
  simpa only [control_zero] using s.total u χ 0

theorem split (u χ : ℝ) :
    s.returned (plane 1 axis+w 0 axis u χ) =
      s.returned (plane 1 axis) + s.returned (w 0 axis u χ) := map_add _ _ _

end Solver

end Duality
end Toroidal
end SingleWave.Physics

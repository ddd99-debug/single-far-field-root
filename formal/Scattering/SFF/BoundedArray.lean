import SFF.ShiftedLoads
import SFF.TraceLimit
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular Disk
variable {N : ℕ} (D : ArrayData N) {U : Body}

def sources : Submodule ℂ Wave :=
  Submodule.span ℂ (insert (plane 1 axis)
    ({q | ∃ u χ c, q = controlled u χ c} ∪ {q | ∃ t u χ : ℝ, q = w (t • axis.val) axis u χ}))

lemma source_loads : sources ≤ admissibleLoads D := by
  rw [sources,Submodule.span_le]
  rintro q (rfl|⟨u,χ,c,rfl⟩|⟨t,u,χ,rfl⟩)
  · exact plane_admissible D
  · exact joint_admissible D u χ c
  exact translated_seed D t u χ

def permitted (C : Body) (q : Wave) : Prop :=
  q ∈ sources ∨ (ContinuousOn q (frontier C) ∧ ∀ ε : ℝ, 0 < ε →
    ∃ g ∈ sources, ∀ x ∈ frontier C, ‖q x - g x‖ ≤ ε)

lemma accept {q : Wave} (h : permitted D.body q) : q ∈ admissibleLoads D := by
  rcases h with t|⟨t,a⟩
  · exact source_loads D t
  apply admissible_limit D t
  intro ε he
  obtain ⟨g,m,b⟩ := a ε he
  exact ⟨g,source_loads D m,b⟩

theorem bounded_array {C : Body} (r : Rings axis C) :
    ∃ S : Solver C, (∀ q, permitted C q → Response C q (S.S q)) ∧
    ∀ U : Body, IsCompact U → U ⊆ Exterior C → ∃ M : ℝ, 0 ≤ M ∧
      ∀ q, permitted C q → Estimate C S.S U M q := by
  obtain ⟨_,_,A,rfl⟩ := array_of_rings r
  obtain ⟨T,h,b⟩ := selected_array A
  let S : Solver A.body := ⟨T,h _ (plane_admissible A),fun u χ c => h _ (joint_admissible A u χ c),
    fun u χ c => h _ ((admissibleLoads A).add_mem (plane_admissible A) (joint_admissible A u χ c))⟩
  refine ⟨S,fun q t => h q (accept A t),fun U c a => ?_⟩
  obtain ⟨M,p,k⟩ := b U c a
  exact ⟨M,p,fun q t => k q (accept A t)⟩

end Duality
end Toroidal
end SingleWave.Physics

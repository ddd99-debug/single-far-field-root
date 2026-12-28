import SFF.TorusBoundary
import SFF.BeamGeometry
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal

structure ArrayData (N : ℕ) where
  M : Fin N → ℝ
  h : Fin N → ℝ
  z : Fin N → ℝ
  size : ∀ i, 0 < h i ∧ h i < M i
  separated : Pairwise fun i j => Disjoint (closure (tube axis (M i) (h i) (z i)))
    (closure (tube axis (M j) (h j) (z j)))

variable {N : ℕ}

abbrev Param (N : ℕ) := Fin N × Pair
abbrev Density (N : ℕ) := Fin N → Disk.Meridian
def turns (N : ℕ) : Measure (Param N) :=
  Measure.count.prod (AddCircle.haarAddCircle.prod AddCircle.haarAddCircle)
instance (N : ℕ) : IsFiniteMeasure (turns N) := by unfold turns;infer_instance

namespace ArrayData
variable (D : ArrayData N)
def component (i : Fin N) := tube axis (D.M i) (D.h i) (D.z i)
def body := ⋃ i, D.component i
def surface (p : Param N) := point (D.M p.1) (D.h p.1) (D.z p.1) p.2
def samples (σ : Density N) (p : Param N) : Source :=
  (D.surface p,normal p.2,area (D.M p.1) (D.h p.1) p.2 * σ p.1 p.2.1)
def field (σ : Density N) := potential (turns N) (D.samples σ)
def pattern (σ : Density N) := farIntegral (turns N) (D.samples σ)

lemma samples_c (σ : Density N) : Continuous (D.samples σ) := by
  refine continuous_prod_of_discrete_left.mpr fun i => ?_
  exact (point_c (D.M i) (D.h i) (D.z i)).prodMk (normal_c.prodMk
    ((continuous_ofReal.comp (area_c (D.M i) (D.h i))).mul ((σ i).continuous.comp continuous_fst)))

lemma component_open (i) : IsOpen (D.component i) := tube_open ..
lemma body_open : IsOpen D.body := isOpen_iUnion D.component_open

theorem support : range D.surface = frontier D.body := by
  rw [D.body_open.frontier_eq,body,closure_iUnion_of_finite]
  ext x
  constructor
  · rintro ⟨⟨i,p⟩,rfl⟩
    have hi : D.surface (i,p) ∈ frontier (D.component i) :=
      point_frontier (D.size i).1 (D.size i).2 _ p
    rw [(D.component_open i).frontier_eq] at hi
    refine ⟨mem_iUnion.mpr ⟨i,hi.1⟩,fun hx => ?_⟩
    obtain ⟨j,hj⟩ := mem_iUnion.mp hx
    by_cases e : i = j
    · exact hi.2 (e.symm ▸ hj)
    · exact disjoint_left.mp (D.separated e) hi.1 (subset_closure hj)
  · rintro ⟨hx,hx'⟩
    obtain ⟨i,hi⟩ := mem_iUnion.mp hx
    have hf : x ∈ frontier (D.component i) := by
      rw [(D.component_open i).frontier_eq]
      exact ⟨hi,fun hi => hx' (mem_iUnion.mpr ⟨i,hi⟩)⟩
    unfold component at hf
    rw [← surface_exact (D.size i).1 (D.size i).2] at hf
    obtain ⟨p,hp⟩ := hf
    exact ⟨(i,p),hp⟩

theorem off_boundary (σ : Density N) :
    ExteriorWave 1 (frontier D.body) (D.field σ) (D.pattern σ) := by
  rw [← D.support]
  exact layer_off_support (turns N) (D.samples_c σ)

theorem exterior (σ : Density N) :
    ExteriorWave 1 (closure D.body) (D.field σ) (D.pattern σ) :=
  (D.off_boundary σ).restrict frontier_subset_closure

end ArrayData

theorem array_of_rings {C : Body} (h : Rings axis C) :
    ∃ N : ℕ, 0 < N ∧ ∃ D : ArrayData N, D.body = C := by
  obtain ⟨N,hN,M,r,z,q,rfl,s⟩ := h
  exact ⟨N,hN,⟨M,r,z,q,s⟩,rfl⟩

end Toroidal
end SingleWave.Physics

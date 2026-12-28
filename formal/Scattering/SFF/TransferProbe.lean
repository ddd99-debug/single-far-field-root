import SFF.Attainable
import SFF.PointSources
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

lemma extend_off {u v : Wave} {f : Pattern} (h : ExteriorWave 1 (frontier D.body) v f)
    (c : Continuous u) (e : ∀ x, x ∉ frontier D.body → u x = v x) :
    ExteriorWave 1 D.body u f := by
  have a (x) (hx : x ∈ Exterior D.body) : u =ᶠ[𝓝 x] v := by
    filter_upwards [isClosed_closure.isOpen_compl.mem_nhds hx] with y hy
    exact e y fun h => hy h.1
  refine ⟨c.continuousOn,fun x hx => ?_,fun ε he => ?_,?_⟩
  · have s := h.pde x (fun b => hx ((closure_minimal frontier_subset_closure isClosed_closure) b))
    refine ⟨s.1.congr_of_eventuallyEq (a x hx),?_⟩
    rw [(laplacian_congr_nhds (a x hx)).eq_of_nhds,(a x hx).eq_of_nhds]
    exact s.2
  · filter_upwards [h.outgoing ε he,at_infinity (bounded D)] with r t hr
    intro θ
    rw [radiationError,(a _ (hr θ)).fderiv_eq,(a _ (hr θ)).eq_of_nhds]
    exact t θ
  obtain ⟨C,k⟩ := h.far
  refine ⟨C,?_⟩
  filter_upwards [k,at_infinity (bounded D)] with r t hr
  intro θ
  rw [amplitude,(a _ (hr θ)).eq_of_nhds]
  exact t θ

lemma multiple (ν : Measure (Param N)) [IsFiniteMeasure ν] (c : ℂ) :
    ExteriorWave 1 (frontier D.body) (potential ν (monopoles D.surface c))
      (farIntegral ν (monopoles D.surface c)) := by
  rw [← D.support]
  exact freely _ _ _ (surface_c D)

def planeTest (θ : Direction) : TestSpace N :=
  ⟨directionTest D.surface θ,by
    have c := surface_c D
    unfold directionTest
    fun_prop⟩

end Duality
end Toroidal
end SingleWave.Physics

import SFF.DualFar
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

lemma on_axis : D.planeLoad ∈ attainable D := by
  let θ : Direction := ⟨-axis.val,by simp [axis.property]⟩
  have e : orbit (planeTest D θ) = D.planeLoad := by
    funext i
    apply ContinuousMap.ext
    intro a
    have k (u : Turn) : planeTest D θ (i,a,u) = D.planeLoad i a := by
      rw [← D.plane_load (i,a,u)]
      simp [planeTest,directionTest,θ,plane,inner_neg_left]
    rw [orbit_val]
    simp_rw [k]
    simp
  rw [← e]
  exact all_angles D θ

theorem solve : ∃ u f, Solves 1 axis D.body u f := by
  obtain ⟨u,f,h,_,b⟩ := (attainable D).neg_mem (on_axis D)
  refine ⟨u,f,h,?_⟩
  rw [← D.support]
  rintro _ ⟨p,rfl⟩
  rw [b,D.plane_load,Pi.neg_apply,ContinuousMap.neg_apply,add_neg_cancel]

theorem unique : ∃ f, Physical 1 axis D.body f := by
  obtain ⟨u,f,h⟩ := solve D
  refine ⟨f,⟨u,h⟩,fun v g hv => Energy.General.same_far one_pos
    (bounded D) D.body_open hv.1 h.1 (fun x hx => ?_)⟩
  exact add_left_cancel ((hv.2 x hx).trans (h.2 x hx).symm)

end Duality

/-- The actual three-dimensional plane-wave problem on any finite separated
    array of coaxial solid tori, at the normalized frequency and direction. -/
theorem physical_rings {C : Body} (h : Rings axis C) : ∃ f, Physical 1 axis C f := by
  obtain ⟨_,_,D,rfl⟩ := array_of_rings h
  exact Duality.unique D

end Toroidal
end SingleWave.Physics

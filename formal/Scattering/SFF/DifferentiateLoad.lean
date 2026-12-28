import SFF.AxisSources
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

abbrev Family (N : ℕ) := C(ℝ,TestSpace N)
variable (F G : Family N)
    (d : ∀ x : ℝ, ∀ p, HasDerivAt (fun t => F t p) (G x p) x)
include d
lemma integrated (ν : Measure (Param N)) [IsFiniteMeasure ν] (r : ℝ) :
    HasDerivAt (fun t => ∫ p, F t p ∂ν) (∫ p, G r p ∂ν) r := by
  obtain ⟨B,b⟩ := (isCompact_closedBall r 1).exists_bound_of_continuousOn G.continuous.continuousOn
  exact (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F:=fun x => ⇑(F x)) (F':=fun x => ⇑(G x)) (bound:=fun _ => B)
    (closedBall_mem_nhds r one_pos) (.of_forall fun x => (int_c ν _).aestronglyMeasurable)
    (int_c ν _) (int_c ν _).aestronglyMeasurable
    (.of_forall fun p x hx => ((G x).norm_coe_le_norm p).trans (b x hx))
    (integrable_const _) (.of_forall fun p x _ => d x p)).2

theorem derive (h : ∀ t, orbit (F t) ∈ attainable D) (x : ℝ) :
    orbit (G x) ∈ attainable D := by
  apply sufficient D
  intro l v
  obtain ⟨_,_,b⟩ := pairing_bound D l v
  obtain ⟨α,β,fa,fb,k⟩ := represent (turns N) (pairing l) b
  have a : HasDerivAt (fun t => pairing l (F t)) (pairing l (G x)) x := by
    simp_rw [k]
    exact ((integrated F G d α x).add ((integrated F G d β x).const_mul I)).add
      ((integrated F G d (turns N) x).const_mul _)
  have e : (fun t => pairing l (F t)) = fun _ => 0 := funext fun t => v _ (h t)
  rw [e] at a
  exact a.unique (hasDerivAt_const x (0:ℂ))

end Duality
end Toroidal
end SingleWave.Physics

import SFF.SurfaceValue
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal
open Superposition
namespace ArrayData
variable {N : ℕ} (D : ArrayData N)
open Singular Jump Disk

def outgoing (σ : Density N) : Wave := fun x => ∑ i, D.entry i σ x

lemma face_subset (i : Fin N) : frontier (D.component i) ⊆ frontier D.body := by
  rw [← D.support,component,← surface_exact (D.size i).1 (D.size i).2]
  rintro _ ⟨p,rfl⟩
  exact ⟨(i,p),rfl⟩

theorem outgoing_eq (σ : Density N) {x : Space} (hx : x ∉ frontier D.body) :
    D.outgoing σ =ᶠ[𝓝 x] D.field σ := by
  filter_upwards [isClosed_frontier.isOpen_compl.mem_nhds hx] with y hy
  rw [outgoing,D.sum_components σ hy]
  refine Finset.sum_congr rfl fun i _ => ?_
  have k : y ∉ frontier (D.component i) := fun h => hy (D.face_subset i h)
  rw [entry,Pi.add_apply,half,if_neg k,zero_add,raw]

lemma full_pde (σ : Density N) {x : Space} (hx : x ∉ frontier D.body) :
    Helmholtz 1 (D.outgoing σ) x := by
  have e := D.outgoing_eq σ hx
  have h := (D.off_boundary σ).pde x
    (show x ∈ Exterior (frontier D.body) by rwa [Exterior,isClosed_frontier.closure_eq])
  exact ⟨h.1.congr_of_eventuallyEq e,by rw [(laplacian_congr_nhds e).eq_of_nhds,e.eq_of_nhds,h.2]⟩

lemma full_trace (σ : Density N) : ContinuousOn (D.outgoing σ) D.bodyᶜ := by
  apply continuousOn_finsetSum
  intro i _
  exact (D.entry_trace i σ).mono (compl_subset_compl.mpr (subset_iUnion D.component i))

lemma full_jump (σ : Density N) (j : Fin N) (p : Pair) :
    D.outgoing σ (D.surface (j,p)) = D.equation σ j p.1 := by
  rw [D.equation_value σ j p.1 p.2,outgoing]
  have e (i : Fin N) : D.entry i σ (D.surface (j,p)) =
      (if i = j then (1/2:ℂ)*σ j p.1 else 0) +
        ∫ t : Pair, D.integrand σ (D.surface (j,p)) (i,t) ∂μ.prod μ := by
    by_cases h : i = j
    · subst i
      rw [if_pos rfl,D.entry_self,D.self_value j σ p.1 p.2]
    · rw [if_neg h,zero_add,D.entry_cross i h,D.cross_value h σ p.1 p.2]
  simp_rw [e,Finset.sum_add_distrib]
  simp

theorem radiation (σ : Density N) :
    ExteriorWave 1 D.body (D.outgoing σ) (D.pattern σ) := by
  have b : Bornology.IsBounded (frontier D.body) := by
    rw [← D.support]
    have c : Continuous D.surface := continuous_prod_of_discrete_left.mpr fun i =>
      point_c (D.M i) (D.h i) (D.z i)
    exact (isCompact_range c).isBounded
  have a := D.off_boundary σ
  have w : ∀ᶠ r : ℝ in atTop, ∀ θ : Direction,
      D.outgoing σ =ᶠ[𝓝 (r • θ.val)] D.field σ := by
    filter_upwards [at_infinity b] with r hr
    exact fun θ => D.outgoing_eq σ fun h => hr θ (subset_closure h)
  refine ⟨D.full_trace σ,fun x hx => D.full_pde σ (fun g => hx (frontier_subset_closure g)),?_,?_⟩
  · intro ε he
    filter_upwards [w,a.outgoing ε he] with r wr hr
    intro θ
    rw [radiationError,(wr θ).fderiv_eq,(wr θ).eq_of_nhds]
    exact hr θ
  · obtain ⟨C,k⟩ := a.far
    refine ⟨C,?_⟩
    filter_upwards [w,k] with r wr hr
    intro θ
    rw [amplitude,(wr θ).eq_of_nhds]
    exact hr θ

end ArrayData
end Toroidal
end SingleWave.Physics

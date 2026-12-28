import SFF.RingUnion
import Mathlib.Analysis.Normed.Module.Connected
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

private lemma side {s u v : Body} (hs : IsPreconnected s) {f : Space → ℝ} (cf : Continuous f)
    {c : ℝ} (ou : IsOpen u) (ov : IsOpen v)
    (cov : s ∩ {x | c ≤ f x} ⊆ u ∪ v)
    (dis : (s ∩ {x | c ≤ f x}) ∩ (u ∩ v) = ∅)
    (l : s ∩ {x | f x = c} ⊆ u) : s ∩ {x | c ≤ f x} ⊆ u ∨ s ∩ {x | c ≤ f x} ⊆ v := by
  let U := u ∪ {x | f x < c}
  let V := v ∩ {x | c < f x}
  have cover : s ⊆ U ∪ V := by
    intro x hx
    rcases lt_trichotomy (f x) c with e|e|e
    · exact Or.inl (Or.inr e)
    · exact Or.inl (Or.inl (l ⟨hx,e⟩))
    rcases cov ⟨hx,e.le⟩ with h|h
    · exact Or.inl (Or.inl h)
    exact Or.inr ⟨h,e⟩
  have eq : s ∩ (U ∩ V) = ∅ := by
    apply Set.eq_empty_iff_forall_notMem.mpr
    rintro x ⟨hx,hx',hv,g⟩
    have j : c < f x := g
    have hu : x ∈ u := hx'.resolve_right j.asymm
    exact Set.notMem_empty x (dis ▸ (show x ∈ (s ∩ {x | c ≤ f x}) ∩ (u ∩ v)
      from ⟨⟨hx,j.le⟩,hu,hv⟩))
  rcases isPreconnected_iff_subset_of_disjoint.mp hs U V
    (ou.union (isOpen_lt cf continuous_const)) (ov.inter (isOpen_lt continuous_const cf))
    cover eq with h|h
  · exact Or.inl (fun _ hx => (h hx.1).resolve_right (fun ht => (not_lt_of_ge (show c ≤ f _ from hx.2)) ht))
  exact Or.inr (fun _ hx => (h hx.1).1)

theorem keep_outer {s : Body} (hs : IsPreconnected s) {f : Space → ℝ} (cf : Continuous f)
    {c : ℝ} (hl : IsPreconnected (s ∩ {x | f x = c})) :
    IsPreconnected (s ∩ {x | c ≤ f x}) := by
  apply isPreconnected_iff_subset_of_disjoint.mpr
  intro u v ou ov cov dis
  have box : s ∩ {x | f x = c} ⊆ s ∩ {x | c ≤ f x} :=
    fun _ hx => ⟨hx.1,le_of_eq (Eq.symm hx.2)⟩
  have d : (s ∩ {x | f x = c}) ∩ (u ∩ v) = ∅ :=
    Set.eq_empty_of_subset_empty (inter_subset_inter_left _ box |>.trans dis.subset)
  rcases isPreconnected_iff_subset_of_disjoint.mp hl u v ou ov (box.trans cov) d with h|h
  · exact side hs cf ou ov cov dis h
  exact (side hs cf ov ou (by rwa [union_comm]) (by rwa [inter_comm v]) h).symm

end SingleWave

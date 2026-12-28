import SFF.Continuation
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

open scoped Real

lemma prod_shrink {A : Set ℂ} (ha : IsCompact A) {P : Modes × ℂ → Prop}
    (h : ∀ z ∈ A, ∀ᶠ p in 𝓝 ((0:Modes),z), P p) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ p : Modes × ℂ, ‖p.1‖ ≤ δ → p.2 ∈ A → P p := by
  let s := ({0} : Set Modes) ×ˢ A
  have sub : s ⊆ interior {p | P p} := by
    rintro ⟨v,z⟩ ⟨h₁,h₂⟩
    have : v = 0 := h₁
    subst v
    exact mem_interior_iff_mem_nhds.mpr (h z h₂)
  obtain ⟨δ,hd,t⟩ := (isCompact_singleton.prod ha).exists_cthickening_subset_open
    isOpen_interior sub
  refine ⟨δ,hd,fun p hp hz => interior_subset (t ?_)⟩
  refine mem_cthickening_of_dist_le p (0,p.2) δ s ⟨rfl,hz⟩ ?_
  simpa [Prod.dist_eq,hd.le] using hp

variable {c : Modes × ℂ → ℂ} {δ : ℝ}

lemma controls_zero (hd : 0 < δ) (hc : ContinuousOn c (Domain δ annulus)) :
    ContinuousOn (fun z => c (0,z)) annulus :=
  hc.comp (f := fun z => ((0:Modes),z)) (by fun_prop)
    (fun _ hz => mem_domain.mpr ⟨by simpa using hd.le,hz⟩)

lemma control_edges (hd : 0 < δ) (hc : ContinuousOn c (Domain δ annulus))
    (a : LoopData c) : Edges (fun z => c (0,z)) := by
  have cc (u : ↥parameter) : Continuous ((fun z => c (0,z)) ∘ point u) :=
    (controls_zero hd hc).comp_continuous (by unfold point;fun_prop) (point_mem u)
  have per (u : ↥parameter) : Function.Periodic ((fun z => c (0,z)) ∘ point u) (2*π) :=
    fun χ => congrArg (fun z => c (0,z)) (point_per u χ)
  exact boundary_windings a.left a.right a.active (cc _) (cc _) (per _) (per _) a.inner a.outer

lemma control_margin (hd : 0 < δ) (hc : ContinuousOn c (Domain δ annulus))
    (a : LoopData c) :
    ∃ ρ : ℝ, 0 < ρ ∧ ρ ≤ δ ∧
      ∀ p ∈ Domain ρ annulus, p.2 ∈ frontier annulus → ‖c p - c (0,p.2)‖ < ‖c (0,p.2)‖ := by
  let S := Domain δ annulus
  let P (p : Modes × ℂ) := p ∈ S → ‖c p - c (0,p.2)‖ < ‖c (0,p.2)‖
  have cf : IsCompact (frontier annulus) :=
    CircleModel.ca.of_isClosed_subset isClosed_frontier
      (frontier_subset_iff_isClosed.mpr CircleModel.ca.isClosed)
  obtain ⟨j,_,l,r⟩ := CircleModel.boundary (control_edges hd hc a)
  have small (z) (hz : z ∈ frontier annulus) : ∀ᶠ p in 𝓝 ((0:Modes),z), P p := by
    have m := frontier_subset_iff_isClosed.mpr CircleModel.ca.isClosed hz
    have ne : c (0,z) ≠ 0 := by
      rcases CircleModel.edge_radius hz with e|e
      · exact (l z e).symm ▸ mul_ne_zero (CircleModel.nonzero m) (Complex.exp_ne_zero _)
      · rw [show c (0,z) = _ from r z e]
        exact mul_ne_zero (by simpa using CircleModel.nonzero m) (Complex.exp_ne_zero _)
    have ms : ((0:Modes),z) ∈ S := mem_domain.mpr ⟨by simpa using hd.le,m⟩
    have u : ContinuousOn (fun p => c (0,p.2)) S :=
      (controls_zero hd hc).comp continuousOn_snd (fun _ h => h.2)
    have g : ContinuousOn (fun p => ‖c (0,p.2)‖ - ‖c p - c (0,p.2)‖) S :=
      u.norm.sub (hc.sub u).norm
    have b : 0 < ‖c (0,z)‖ - ‖c (0,z) - c (0,z)‖ := by simp [norm_pos_iff,ne]
    apply eventually_nhdsWithin_iff.mp
    filter_upwards [(g _ ms).eventually (lt_mem_nhds b)] with p hp
    exact sub_pos.mp hp
  obtain ⟨ρ,hρ,h⟩ := prod_shrink cf small
  refine ⟨min ρ δ,lt_min hρ hd,min_le_right ..,?_⟩
  intro p hp hf
  obtain ⟨h₁,h₂⟩ := mem_domain.mp hp
  exact h p (le_min_iff.mp h₁).1 hf (mem_domain.mpr ⟨(le_min_iff.mp h₁).2,h₂⟩)

lemma Mat.loop_gap {M : Mat} (h : M.det ≠ 0) :
    ∃ η : ℝ, 0 < η ∧ ∀ χ, η ≤ ‖M.loop χ‖ := by
  have hc : IsCompact (range M.loop) := by
    rw [←M.loop_periodic.image_Icc Real.two_pi_pos 0]
    exact isCompact_Icc.image M.loop_continuous
  obtain ⟨η,p,e⟩ := Degree.gap hc (by
    rintro ⟨t,ht⟩
    exact Mat.nonvanishing h t ht)
  exact ⟨η,p,fun χ => e _ (mem_range_self _)⟩

end SingleWave

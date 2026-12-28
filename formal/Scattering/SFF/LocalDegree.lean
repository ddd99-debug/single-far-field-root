import SFF.NoEscape
noncomputable section
open Set Filter Topology MeasureTheory Module
open scoped Real ContDiff
namespace SingleWave.Degree
variable {X : Type} [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X]

omit [NormedSpace ℝ X] [FiniteDimensional ℝ X] in
lemma gap {Q : Set X} (hq : IsCompact Q) (hz : 0 ∉ Q) :
    ∃ r : ℝ, 0 < r ∧ ∀ x ∈ Q, r ≤ ‖x‖ := by
  obtain ⟨r,hr,sub⟩ := Metric.isOpen_iff.mp hq.isClosed.isOpen_compl 0 hz
  exact ⟨r,hr,fun x hx => le_of_not_gt fun lt =>
    sub (by simpa [Metric.mem_ball] using lt : x ∈ Metric.ball 0 r) hx⟩

lemma cutoff {Q : Set X} (hq : IsCompact Q) (hz : 0 ∉ Q) :
    ∃ u : X → ℝ, ContDiff ℝ 1 u ∧ (∀ x, 0 ≤ u x) ∧ u 0 = 1 ∧
      ∀ x ∈ Q, ∀ᶠ y in 𝓝 x, u y = 0 := by
  obtain ⟨r,hr,h⟩ := gap hq hz
  let b : ContDiffBump (0:X) := ⟨r/4,r/2,by linarith,by linarith⟩
  refine ⟨b,b.contDiff,b.nonneg',b.one_of_mem_closedBall
    (Metric.mem_closedBall_self b.rIn_pos.le),?_⟩
  intro x hx
  have hl : b.rOut < dist x 0 := by
    rw [dist_zero_right]
    exact (show r/2 < r by linarith).trans_le (h x hx)
  filter_upwards [continuousAt_id.dist (continuousAt_const (y := (0:X))) |>.eventually
    (lt_mem_nhds hl)] with y hy
  exact b.zero_of_le_dist (le_of_lt hy)

omit [NormedSpace ℝ X] [FiniteDimensional ℝ X] in
lemma patch {K : Set X} {f : X → ℝ} (hc : IsClosed K)
    (h : ∀ z ∈ frontier K, ∀ᶠ y in 𝓝 z, f y = 0) (z : X) :
    (z ∈ K → K.indicator f =ᶠ[𝓝 z] f) ∧
    (z ∉ K → K.indicator f =ᶠ[𝓝 z] fun _ => 0) := by
  constructor
  · intro hz
    by_cases hi : z ∈ interior K
    · filter_upwards [mem_interior_iff_mem_nhds.mp hi] with y hy
      exact indicator_of_mem hy _
    · filter_upwards [h z (hc.frontier_eq ▸ (show z ∈ K \ interior K from ⟨hz,hi⟩))] with y hy
      by_cases h' : y ∈ K
      · exact indicator_of_mem h' _
      · rw [indicator_of_notMem h',hy]
  · intro hz
    filter_upwards [hc.isOpen_compl.mem_nhds hz] with y hy
    exact indicator_of_notMem hy _

theorem localized {K : Set (ℝ × X)} (hk : IsCompact K)
    {u : X → ℝ} {F : ℝ × X → X} (hu : ContDiff ℝ 1 u) (hF : ContDiff ℝ 2 F)
    (van : ∀ i z, z ∈ frontier K → ∀ᶠ y in 𝓝 z, part u F i y = 0)
    (nn : ∀ z ∈ K, 0 ≤ weight z.1 * pull u F z (fun i => (0,B X i)))
    {z : ℝ × X} (hz : z ∈ K) :
    weight z.1 * pull u F z (fun i => (0,B X i)) = 0 := by
  let G i := K.indicator (part u F i)
  have cs (i) : ContDiff ℝ 1 (G i) := by
    apply contDiff_iff_contDiffAt.mpr
    intro a
    by_cases ha : a ∈ K
    · exact (part_smooth hu hF i).contDiffAt.congr_of_eventuallyEq
        ((patch hk.isClosed (van i) a).1 ha)
    · exact contDiffAt_const.congr_of_eventuallyEq ((patch hk.isClosed (van i) a).2 ha)
  have sup (i) : HasCompactSupport (G i) := by
    apply HasCompactSupport.of_support_subset_isCompact hk
    intro a ha
    by_contra ht
    exact ha (indicator_of_notMem ht _)
  have identity (y) (hy : y ∈ K) :
      ∑ i : Fin (finrank ℝ X + 1), -((-1:ℝ)^i.val) *
          fderiv ℝ (G i) y (frame X i) =
        weight y.1 * pull u F y (fun i => (0,B X i)) := by
    rw [←mixed hu hF]
    exact Finset.sum_congr rfl (fun i _ => by
      rw [show fderiv ℝ (G i) y = _ from ((patch hk.isClosed (van i) y).1 hy).fderiv_eq])
  rw [←identity z hz]
  apply div_zero _ _ _ cs sup
  intro y
  by_cases hy : y ∈ K
  · rw [identity y hy]
    exact nn y hy
  · have eq (i) : fderiv ℝ (G i) y = 0 :=
      ((patch hk.isClosed (van i) y).2 hy).fderiv_eq.trans (by simp)
    simp [eq]

end SingleWave.Degree

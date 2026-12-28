import SFF.Parametric
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Superposition
variable {P E Z F : Type} [TopologicalSpace P] [CompactSpace P] [MeasurableSpace P]
  [OpensMeasurableSpace P] [NormedAddCommGroup E] [NormedSpace ℝ E] [ProperSpace E]
  [NormedAddCommGroup Z] [NormedSpace ℝ Z] [NormedAddCommGroup F] [NormedSpace ℝ F]
  {x : E} {Y : P → Z} {K : E × Z → F} {m : ℕ}

variable (μ : Measure P) [IsFiniteMeasure μ]

def pot (Y : P → Z) (K : E × Z → F) (x : E) := ∫ p, K (x,Y p) ∂μ

omit [ProperSpace E] in
lemma Smooth.integrable (h : Smooth Y K m x) (c : Continuous Y) :
    Integrable (fun p => K (x,Y p)) μ :=
  (h.cont c).integrable_of_hasCompactSupport (isClosed_tsupport _).isCompact

lemma Smooth.continuous (h : Smooth Y K m x) (c : Continuous Y) :
    ContinuousAt (pot μ Y K) x := by
  obtain ⟨s,hs,M,b⟩ := h.bound c
  apply continuousAt_of_dominated (F:=fun u p => K (u,Y p)) (μ:=μ) (bound:=fun _ => M)
  · filter_upwards [h.near c] with u hu using (hu.integrable μ c).aestronglyMeasurable
  · filter_upwards [hs] with u hu using .of_forall (b u hu)
  · exact integrable_const _
  · exact .of_forall fun p => (h p).continuousAt.comp
      (f:=fun u => (u,Y p)) (continuousAt_id.prodMk_nhds continuousAt_const)

lemma Smooth.derivative (h : Smooth Y K (m+1) x) (c : Continuous Y) :
    HasFDerivAt (pot μ Y K) (pot μ Y (D₁ K) x) x := by
  obtain ⟨s,hs,M,b⟩ := h.next.bound c
  have he := h.near c
  apply hasFDerivAt_integral_of_dominated_of_fderiv_le
    (F:=fun u p => K (u,Y p)) (F':=fun u p => D₁ K (u,Y p)) (μ:=μ)
    (bound:=fun _ => M) (inter_mem hs he)
  · filter_upwards [he] with u hu using (hu.integrable μ c).aestronglyMeasurable
  · exact h.integrable μ c
  · exact (h.next.integrable μ c).aestronglyMeasurable
  · exact .of_forall fun p u hu => b u hu.1 p
  · exact integrable_const _
  · exact .of_forall fun p u hu =>
      slice_d ((hu.2 p).differentiableAt (by simp))

theorem Smooth.pot_smooth (h : Smooth Y K m x) (c : Continuous Y) :
    ContDiffAt ℝ m (pot μ Y K) x := by
  induction m generalizing F with
  | zero =>
    apply contDiffAt_zero.mpr
    exact ⟨_,h.near c,fun u hu => (Smooth.continuous μ hu c).continuousWithinAt⟩
  | succ n ih =>
    rw [Nat.cast_succ,contDiffAt_succ_iff_hasFDerivAt]
    exact ⟨pot μ Y (D₁ K),⟨_,h.near c,fun u hu => Smooth.derivative μ hu c⟩,ih h.next⟩

end Superposition
end SingleWave.Physics

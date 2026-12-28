import SFF.UnderIntegral
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Superposition
variable {P Z : Type} [TopologicalSpace P] [CompactSpace P] [MeasurableSpace P]
  [OpensMeasurableSpace P]
  [NormedAddCommGroup Z] [NormedSpace ℝ Z] {x : Space} {Y : P → Z}
  {K : Space × Z → ℂ}

lemma d2_slice {z : Z} (h : ContDiffAt ℝ 2 K (x,z)) (v : Space) :
    d2 (slice K z) v x = D₁ (D₁ K) (x,z) v v := by
  have e : fderiv ℝ (slice K z) =ᶠ[𝓝 x] slice (D₁ K) z := by
    have a : ContinuousAt (fun u : Space => (u,z)) x :=
      continuousAt_id.prodMk_nhds continuousAt_const
    filter_upwards [a.eventually (h.eventually (by simp))] with u hu
    exact (slice_d (hu.differentiableAt (by norm_num))).fderiv
  have t : ContDiffAt ℝ 1 (D₁ K) (x,z) :=
    (h.fderiv_right (m:=1) (by norm_num)).clm_comp contDiffAt_const
  rw [d2,e.fderiv_eq,(slice_d (t.differentiableAt one_ne_zero)).fderiv]

variable (μ : Measure P) [IsFiniteMeasure μ]

lemma Smooth.second (h : Smooth Y K 2 x) (c : Continuous Y) (v : Space) :
    d2 (pot μ Y K) v x = ∫ p, d2 (slice K (Y p)) v x ∂μ := by
  have e : fderiv ℝ (pot μ Y K) =ᶠ[𝓝 x] pot μ Y (D₁ K) := by
    filter_upwards [h.near c] with u hu using (hu.derivative μ c).fderiv
  rw [d2,e.fderiv_eq,(h.next.derivative μ c).fderiv,pot,
    ContinuousLinearMap.integral_apply (h.next.next.integrable μ c)]
  have g := h.next.next.cont c
  rw [ContinuousLinearMap.integral_apply
    ((g.clm_apply (continuous_const (y:=v))).integrable_of_hasCompactSupport
      (isClosed_tsupport _).isCompact)]
  exact integral_congr_ae (.of_forall fun p => (d2_slice (h p) v).symm)

lemma Smooth.lap_int (h : Smooth Y K 2 x) (c : Continuous Y) :
    Δ (pot μ Y K) x = ∫ p, Δ (slice K (Y p)) x ∂μ := by
  simp_rw [lap,h.second μ c]
  symm
  apply integral_finsetSum
  intro i _
  have g := h.next.next.cont c
  simp_rw [fun p => d2_slice (h p)]
  exact ((g.clm_apply continuous_const).clm_apply continuous_const).integrable_of_hasCompactSupport
    (isClosed_tsupport _).isCompact

theorem Smooth.helmholtz (h : Smooth Y K 2 x) (c : Continuous Y)
    (pde : ∀ p, Helmholtz 1 (slice K (Y p)) x) : Helmholtz 1 (pot μ Y K) x := by
  refine ⟨h.pot_smooth μ c,?_⟩
  have e : ∀ p, Δ (slice K (Y p)) x = -K (x,Y p) := by
    intro p
    apply eq_neg_of_add_eq_zero_left
    simpa [slice] using (pde p).2
  rw [h.lap_int μ c,_root_.one_pow,one_smul]
  simp_rw [e,integral_neg,pot,neg_add_cancel]

end Superposition
end SingleWave.Physics

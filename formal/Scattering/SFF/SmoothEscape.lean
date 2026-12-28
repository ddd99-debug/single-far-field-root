import SFF.LocalDegree
noncomputable section
open Set Filter Topology MeasureTheory Module
open scoped Real ContDiff
namespace SingleWave.Degree
variable {X : Type} [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X]

def collar (K : Set X) (T : ℝ) : Set (ℝ × X) :=
  Icc 0 T ×ˢ frontier K ∪ ({0}:Set ℝ) ×ˢ K

omit [NormedSpace ℝ X] [FiniteDimensional ℝ X] in
lemma collar_compact {K : Set X} (hk : IsCompact K) (T : ℝ) : IsCompact (collar K T) :=
  (isCompact_Icc.prod (hk.of_isClosed_subset isClosed_frontier (frontier_subset_iff_isClosed.mpr hk.isClosed))).union (isCompact_singleton.prod hk)

def jac (g : X → X) (x : X) := topForm X (fun i => fderiv ℝ g x (B X i))

variable {K : Set X} {g : X → X} {F : ℝ × X → X}

lemma jac_cont (hg : ContDiff ℝ 2 g) : Continuous (jac g) :=
  (topForm X).cont.comp (f := fun x i => fderiv ℝ g x (B X i))
    (continuous_pi fun _ => (hg.continuous_fderiv (by norm_num)).clm_apply continuous_const)

lemma final_eq (hg : ContDiff ℝ 2 g) (last : ∀ z : ℝ × X, 2 < z.1 → F z = g z.2)
    (u : X → ℝ) {z : ℝ × X} (h : 2 < z.1) :
    pull u F z (fun i => (0,B X i)) = u (g z.2) * jac g z.2 := by
  have he : F =ᶠ[𝓝 z] g ∘ Prod.snd := by
    filter_upwards [continuousAt_fst.eventually (lt_mem_nhds h)] with y hy
    exact last y hy
  have d : HasFDerivAt (@Prod.snd ℝ X) (ContinuousLinearMap.snd ℝ ℝ X) z :=
    hasFDerivAt_snd
  rw [pull_eval,last z h,he.fderiv_eq, ((hg.differentiable (by norm_num) z.2).hasFDerivAt.comp z d).fderiv]
  rfl

/-- A smooth homotopy which ends in a map having a regular zero and positive
    orientation at all its zeros cannot avoid zero on the initial and lateral faces. -/
theorem smooth_escape (hk : IsCompact K) (hg : ContDiff ℝ 2 g)
    (orient : ∀ x ∈ K, g x = 0 → 0 < jac g x) (root : ∃ x ∈ K, g x = 0)
    (hf : ContDiff ℝ 2 F) (last : ∀ z : ℝ × X, 2 < z.1 → F z = g z.2)
    (avoid : ∀ z ∈ collar K 4, F z ≠ 0) : False := by
  let bad := K ∩ {x | jac g x ≤ 0}
  have cb : IsCompact bad := hk.inter_right (isClosed_le (jac_cont hg) continuous_const)
  let Q := F '' collar K 4 ∪ g '' bad
  have cq : IsCompact Q := ((collar_compact hk 4).image hf.continuous).union
    (cb.image hg.continuous)
  have nq : (0:X) ∉ Q := by
    rintro (⟨z,hz,he⟩ | ⟨x,⟨hx,hn⟩,he⟩)
    · exact avoid z hz he
    · exact (orient x hx he).not_ge hn
  obtain ⟨u,hu,nu,uo,uoff⟩ := cutoff cq nq
  have van (i) (z : ℝ × X) (hz : z ∈ frontier (Icc (0:ℝ) 4 ×ˢ K)) :
      ∀ᶠ y in 𝓝 z, part u F i y = 0 := by
    by_cases high : 3 < z.1
    · filter_upwards [continuousAt_fst.eventually (lt_mem_nhds high)] with y hy
      exact mul_eq_zero_of_left (Energy.Band.off band (le_of_lt hy)) _
    · rw [frontier_prod_eq,isClosed_Icc.closure_eq,hk.isClosed.closure_eq,
        frontier_Icc (by norm_num : (0:ℝ) ≤ 4)] at hz
      have mem : z ∈ collar K 4 := by
        rcases hz with hx | ⟨ht,hx⟩
        · exact Or.inl hx
        rcases ht with ht|ht
        · exact Or.inr ⟨ht,hx⟩
        · have : z.1 = 4 := ht
          linarith
      filter_upwards [(hf.continuous.tendsto z).eventually
        (uoff (F z) (Or.inl ⟨z,mem,rfl⟩))] with y hy
      simp [part,pull_eval,hy]
  have hn (z : ℝ × X) (hz : z ∈ Icc (0:ℝ) 4 ×ˢ K) :
      0 ≤ weight z.1 * pull u F z (fun i => (0,B X i)) := by
    rcases le_or_gt z.1 2 with h|h
    · rw [band.left _ h,zero_mul]
    rw [final_eq hg last _ h]
    apply mul_nonneg (band.nn _)
    rcases le_total 0 (jac g z.2) with hj|hj
    · exact mul_nonneg (nu _) hj
    have he := (uoff (g z.2) (Or.inr ⟨z.2,⟨hz.2,hj⟩,rfl⟩)).self_of_nhds
    rw [he,zero_mul]
  obtain ⟨x,hx,hzero⟩ := root
  have h := localized (isCompact_Icc.prod hk) hu hf van hn
    (z := (5/2,x)) ⟨by norm_num,hx⟩
  rw [final_eq hg last _ (by norm_num : (2:ℝ) < ((5/2:ℝ),x).1)] at h
  simp only [hzero,uo,one_mul] at h
  exact (mul_pos (show 0 < weight (5/2) by norm_num [weight]) (orient x hx hzero)).ne' h

end SingleWave.Degree

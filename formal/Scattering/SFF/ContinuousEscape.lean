import Mathlib.Analysis.Complex.Tietze
import Mathlib.Geometry.Manifold.SmoothApprox
import SFF.SmoothEscape
noncomputable section
open Set Filter Topology MeasureTheory Module
open scoped Real ContDiff
namespace SingleWave.Degree
variable {X : Type} [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X]

variable {K : Set X} {g : X → X} {H : ℝ × X → X}

omit [NormedSpace ℝ X] [FiniteDimensional ℝ X] in
lemma collar_sub (hk : IsClosed K) :
    collar K 1 ⊆ Icc (0:ℝ) 1 ×ˢ K := by
  rintro z (⟨ht,hx⟩|⟨ht,hx⟩)
  · exact ⟨ht,frontier_subset_iff_isClosed.mpr hk hx⟩
  · exact ⟨by rw [show z.1 = 0 from ht];norm_num,hx⟩

/-- Extend the difference with the terminal model. Approximating this
    difference with control of its support keeps the terminal map exact. -/
lemma extend (hk : IsClosed K) (hg : Continuous g)
    (hc : ContinuousOn H (Icc 0 1 ×ˢ K)) (last : ∀ x ∈ K, H (1,x) = g x) :
    ∃ J : ℝ × X → X, Continuous J ∧ (∀ z, 2 < z.1 → J z = 0) ∧
      ∀ z ∈ Icc (0:ℝ) 4 ×ˢ K, J z + g z.2 = H (min z.1 1,z.2) := by
  have : TietzeExtension.{0,0} X := TietzeExtension.of_tvs ℝ
  let f : C(↥(Icc (0:ℝ) 1 ×ˢ K),X) := ⟨_,continuousOn_iff_continuous_domRestrict.mp hc⟩
  obtain ⟨A,he⟩ := f.exists_restrict_eq (isClosed_Icc.prod hk)
  let J := fun z : ℝ × X => max 0 (min 1 (2-z.1)) • (A (min z.1 1,z.2) - g z.2)
  refine ⟨J,by unfold J; fun_prop,?_,?_⟩
  · intro z hz
    have hv : min (1:ℝ) (2-z.1) ≤ 0 := min_le_of_right_le (by linarith)
    simp [J,max_eq_left hv]
  intro z hz
  have m : (min z.1 1,z.2) ∈ Icc (0:ℝ) 1 ×ˢ K :=
    ⟨⟨le_min hz.1.1 zero_le_one,min_le_right ..⟩,hz.2⟩
  have e : A (min z.1 1,z.2) = H (min z.1 1,z.2) :=
    DFunLike.congr_fun he ⟨_,m⟩
  unfold J
  rw [e]
  rcases le_total z.1 1 with ht|ht
  · rw [min_eq_left (show (1:ℝ) ≤ 2-z.1 by linarith), max_eq_right zero_le_one,
      one_smul,sub_add_cancel]
  · simp [min_eq_right ht,last _ hz.2]

theorem persist (hk : IsCompact K) (hg : ContDiff ℝ 2 g)
    (orient : ∀ x ∈ K, g x = 0 → HasFDerivAt g (ContinuousLinearMap.id ℝ X) x)
    (root : ∃ x ∈ K, g x = 0) (hc : ContinuousOn H (Icc 0 1 ×ˢ K))
    (last : ∀ x ∈ K, H (1,x) = g x)
    (avoid : ∀ t ∈ Icc (0:ℝ) 1, ∀ x ∈ frontier K, H (t,x) ≠ 0) :
    ∃ x ∈ K, H (0,x) = 0 := by
  by_contra! bad
  have no : 0 ∉ H '' collar K 1 := by
    rintro ⟨⟨t,x⟩,h,e⟩
    rcases h with ⟨ht,hx⟩|⟨ht,hx⟩
    · exact avoid t ht x hx e
    · have ht' : t = 0 := ht
      subst t
      exact bad x hx e
  obtain ⟨r,hr,hgap⟩ := gap ((collar_compact hk 1).image_of_continuousOn
    (hc.mono (collar_sub hk.isClosed))) no
  obtain ⟨J,jc,joff,jinside⟩ := extend hk.isClosed hg.continuous hc last
  obtain ⟨P,pc,close,sup⟩ := jc.exists_contDiff_approx 2 (ε := fun _ => r)
    continuous_const (fun _ => hr)
  have hcP : ContDiff ℝ 2 P := pc
  refine smooth_escape (F := fun z => P z + g z.2) hk hg ?_ root
    (hcP.add (hg.comp contDiff_snd)) ?_ ?_
  · intro x hx e
    rw [jac,(orient x hx e).fderiv]
    change 0 < topForm X (B X)
    rw [topForm_B]
    exact zero_lt_one
  · intro z hz
    have hp : P z = 0 := by
      by_contra ne
      exact sup (show z ∈ Function.support P from ne) (joff z hz)
    rw [hp,zero_add]
  intro z hz he
  have m : (min z.1 1,z.2) ∈ collar K 1 := by
    rcases hz with ⟨ht,hx⟩ | ⟨ht,hx⟩
    · exact Or.inl ⟨⟨le_min ht.1 zero_le_one,min_le_right ..⟩,hx⟩
    · exact Or.inr ⟨by simp [show z.1 = 0 from ht],hx⟩
  have mz : z ∈ Icc (0:ℝ) 4 ×ˢ K := by
    rcases hz with ⟨ht,hx⟩|⟨ht,hx⟩
    · exact ⟨ht,frontier_subset_iff_isClosed.mpr hk.isClosed hx⟩
    · exact ⟨by rw [show z.1 = 0 from ht];norm_num,hx⟩
  have h := hgap _ (show H (min z.1 1,z.2) ∈ H '' collar K 1 from ⟨_,m,rfl⟩)
  rw [←jinside z mz] at h
  have far := close z
  rw [← dist_add_right (P z) (J z) (g z.2),he,dist_zero_left] at far
  exact far.not_ge h

end SingleWave.Degree

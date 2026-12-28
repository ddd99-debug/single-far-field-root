import PositiveKernel
import Mathlib.Analysis.Normed.Group.Quotient
noncomputable section
open Set Filter Topology
namespace Illumination

variable {a : ℝ} (p : 0 < a)
include p

theorem annihilator (T : V →L[ℝ] ℝ) (z : ∀ y, T (inside a y) = 0) (f : V) :
    T f = 0 := by
  have poly (P : Polynomial ℝ) : T (P.toContinuousMapOn I) = 0 := by
    induction P using Polynomial.induction_on' with
    | add P Q u v =>
      have t : (P+Q).toContinuousMapOn I = P.toContinuousMapOn I + Q.toContinuousMapOn I := by
        ext x
        simp
      rw [t,map_add,u,v,add_zero]
    | monomial n r =>
      have t : (Polynomial.monomial n r).toContinuousMapOn I = r • feature (n,0) := by
        ext x
        simp [feature,Polynomial.eval_monomial]
      rw [t,map_smul,vanish p T z,smul_zero]
  by_contra h
  have b := norm_pos_iff.mpr h
  have m : 0 < ‖T‖+1 := by positivity
  obtain ⟨P,hP⟩ := exists_polynomial_near_continuousMap _ _ f _ (div_pos b m)
  have l := (lt_div_iff₀ m).mp hP
  have w := T.le_opNorm (P.toContinuousMapOn I - f)
  rw [map_sub,poly,zero_sub,norm_neg] at w
  linarith only [w,l,norm_nonneg (P.toContinuousMapOn I-f)]

theorem dense (f : V) :
    f ∈ (Submodule.span ℝ (range (inside a))).topologicalClosure := by
  let M := Submodule.span ℝ (range (inside a))
  let N := M.topologicalClosure
  have cl : IsClosed (N : Set V) := M.isClosed_topologicalClosure
  let _ : NormedAddCommGroup (V ⧸ N) := Submodule.Quotient.normedAddCommGroup N (hS := cl)
  let Q : V →L[ℝ] (V ⧸ N) := ⟨N.mkQ,N.continuous_mkQ⟩
  by_contra u
  have k : Q f ≠ 0 := fun h => u ((Submodule.Quotient.mk_eq_zero N).mp h)
  obtain ⟨T,_,eT⟩ := exists_dual_vector ℝ (Q f) (norm_ne_zero_iff.mpr k)
  have t : T (Q f) ≠ 0 := by rw [eT]; exact norm_ne_zero_iff.mpr k
  apply t
  refine annihilator p (T.comp Q) ?_ f
  intro y
  have e : Q (inside a y) = 0 := (Submodule.Quotient.mk_eq_zero N).mpr
    (M.le_topologicalClosure (Submodule.subset_span (mem_range_self y)))
  rw [ContinuousLinearMap.comp_apply,e,map_zero]

theorem synthesis (f : V) {ε : ℝ} (hε : 0 < ε) :
    ∃ s : Finset Y, ∃ c : Y → ℝ, ‖(∑ y ∈ s, c y • inside a y) - f‖ < ε := by
  have h : f ∈ closure (↑(Submodule.span ℝ (range (inside a))) : Set V) := dense p f
  obtain ⟨g,hg,q⟩ := Metric.mem_closure_iff.mp h ε hε
  rw [dist_comm,dist_eq_norm] at q
  have m : ∀ g ∈ Submodule.span ℝ (range (inside a)),
      ∃ s : Finset Y, ∃ c : Y → ℝ, (∑ y ∈ s, c y • inside a y) = g := by
    intro g hg
    obtain ⟨u,hu,r⟩ := Submodule.mem_span_finite_of_mem_span hg
    classical
    choose w hw using fun i : u => show ∃ y, inside a y = i.val from hu i.property
    let s := Finset.univ.image w
    have sub : (u : Set V) ⊆ range (fun i : s => inside a i.val) := by
      intro x hx
      let j : u := ⟨x,hx⟩
      exact ⟨⟨w j,Finset.mem_image_of_mem w (Finset.mem_univ j)⟩,hw j⟩
    obtain ⟨d,e⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp
      (Submodule.span_mono sub r)
    let c (y : Y) := if hy : y ∈ s then d ⟨y,hy⟩ else 0
    refine ⟨s,c,?_⟩
    rw [← Finset.sum_attach]
    simpa [c,Finset.attach] using e
  obtain ⟨s,c,r⟩ := m g hg
  exact ⟨s,c,r.symm ▸ q⟩

end Illumination

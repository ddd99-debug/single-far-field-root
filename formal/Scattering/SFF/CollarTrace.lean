import SFF.TorusJump
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

def wall (M h z : ℝ) (u : State) := point M (h+u.1) z u.2
def collar (M h : ℝ) := Icc (0:ℝ) (reach M h/4) ×ˢ (univ : Set Pair)

variable {M h z : ℝ} (hp : 0 < h) (mr : h < M)

lemma transfer {T : Set State} {Y : State → Space} {f : Wave}
    (s : IsCompact T) (g : Continuous Y) (c : ContinuousOn (f ∘ Y) T) :
    ContinuousOn f (Y '' T) := by
  apply continuousOn_iff_isClosed.mpr
  intro t ht
  have j := c.preimage_isClosed_of_isClosed s.isClosed ht
  have v := s.of_isClosed_subset j inter_subset_left
  refine ⟨_,(v.image g).isClosed,?_⟩
  ext x
  constructor
  · rintro ⟨h,⟨a,ha,rfl⟩⟩
    exact ⟨⟨a,⟨ha,h⟩,rfl⟩,a,ha,rfl⟩
  · rintro ⟨⟨a,⟨ha,h⟩,rfl⟩,_⟩
    exact ⟨h,a,ha,rfl⟩

include hp mr

lemma collar_near {p : Pair} :
    wall M h z '' collar M h ∈ 𝓝[(tube axis M h z)ᶜ] (point M h z p) := by
  have m := reach_pos hp mr
  have j : reach M h ≤ M-h := min_le_right _ _
  have l : level M z (point M h z p) < (h+reach M h/4)^2 := by
    rw [point_level hp mr];nlinarith
  have e := ((level_c M z).tendsto _).eventually (gt_mem_nhds l)
  filter_upwards [mem_nhdsWithin_of_mem_nhds e,self_mem_nhdsWithin] with x hx h0
  have lo : h^2 ≤ level M z x := le_of_not_gt h0
  have hi : level M z x < (h+reach M h/4)^2 := hx
  let r := Real.sqrt (level M z x)
  have a : h ≤ r := (Real.le_sqrt (by positivity) (le_trans (sq_nonneg _) lo)).mpr lo
  have b : r < h+reach M h/4 := (Real.sqrt_lt (le_trans (sq_nonneg _) lo)
    (by positivity)).mpr hi
  obtain ⟨q,e⟩ := boundary_covered (hp.trans_le a) (show r < M by linarith) (z:=z) (x:=x)
    (Real.sq_sqrt (le_trans (sq_nonneg _) lo)).symm
  exact ⟨(r-h,q),⟨⟨by change 0 ≤ r-h;linarith,by change r-h ≤ _;linarith⟩,mem_univ _⟩,
    by simp only [wall,add_sub_cancel];exact e⟩

lemma off_wall {u : State} (a : 0 < u.1) (b : u.1 < reach M h/2) :
    wall M h z u ∉ frontier (tube axis M h z) := by
  rw [← surface_exact hp mr]
  rintro ⟨q,eq⟩
  have s := sep_pos hp mr a b z q
  change 0 < ‖wall M h z u - point M h z q‖ at s
  simp [eq] at s

theorem continuous_trace {f : Wave}
    (off : ∀ x ∉ frontier (tube axis M h z), ContinuousAt f x)
    (onFace : Continuous (fun p => f (point M h z p)))
    (limit : ∀ p, Tendsto (f ∘ wall M h z) (approaching p) (𝓝 (f (point M h z p)))) :
    ContinuousOn f (tube axis M h z)ᶜ := by
  have m := reach_pos hp mr
  have c : ContinuousOn (f ∘ wall M h z) (collar M h) := by
    rintro ⟨t,p⟩ ht
    obtain ⟨a,b⟩ := show 0 ≤ t ∧ t ≤ reach M h/4 from ht.1
    rcases a.eq_or_lt with e|e
    · subst t
      have g : ContinuousWithinAt (f ∘ wall M h z) {u : State | 0 < u.1} (0,p) := by
        unfold ContinuousWithinAt
        simpa only [Function.comp_apply,wall,add_zero,approaching] using limit p
      have k : ContinuousWithinAt (f ∘ wall M h z) {u : State | u.1 = 0} (0,p) := by
        apply (onFace.comp (continuous_snd (X:=ℝ))).continuousAt.continuousWithinAt.congr
        · rintro ⟨r,w⟩ (hr : r = 0)
          simp [wall,hr]
        · simp [wall]
      exact (k.union g).mono fun v hv => hv.1.1.eq_or_lt.imp_left Eq.symm
    · exact ((off _ (off_wall hp mr (u:=(t,p)) e (by change t < _;linarith))).comp
        (f:=wall M h z) (plus_c M h z).continuousAt).continuousWithinAt
  have d := transfer (show IsCompact (collar M h) from isCompact_Icc.prod isCompact_univ)
    (Y:=wall M h z) (plus_c M h z) c
  intro x _
  by_cases H : x ∈ frontier (tube axis M h z)
  · rw [← surface_exact hp mr] at H
    obtain ⟨p,rfl⟩ := H
    have b : point M h z p ∈ wall M h z '' collar M h :=
      ⟨(0,p),⟨left_mem_Icc.mpr (by positivity),mem_univ _⟩,by simp [wall]⟩
    exact (d _ b).mono_of_mem_nhdsWithin (collar_near hp mr)
  · exact (off x H).continuousWithinAt

end Jump
end Toroidal
end SingleWave.Physics

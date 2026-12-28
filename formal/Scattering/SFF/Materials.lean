import SFF.Joint

/-! Nonempty tori and the distinction between disconnected material and
    a connected exterior. These are properties of the sets in Shape. -/
noncomputable section
open Set InnerProductSpace
namespace SingleWave

def axis : Direction := ⟨EuclideanSpace.single 2 (1:ℝ),by simp⟩

lemma transverse (d : Direction) : ∃ v : Space, ‖v‖ = 1 ∧ inner ℝ d.val v = 0 := by
  obtain ⟨Q,h⟩ := align axis d
  let x : Space := EuclideanSpace.single 0 (1:ℝ)
  refine ⟨Q x,by simp [x],?_⟩
  rw [← h,Q.inner_map_map]
  simp [x,axis,EuclideanSpace.inner_single_left]

lemma tube_nonempty (d : Direction) {R h : ℝ} (z : ℝ) (hp : 0 < h) (hr : h < R) :
    (tube d R h z).Nonempty := by
  obtain ⟨v,hv,hn⟩ := transverse d
  refine ⟨R • v + z • d.val,?_⟩
  simp only [tube,mem_ofPred_eq,inner_add_right,real_inner_smul_right,hn,
    real_inner_self_eq_norm_sq,d.property,mul_zero,zero_add,one_pow,mul_one,
    add_sub_cancel_right,norm_smul,hv,Real.norm_eq_abs,abs_of_pos (hp.trans hr),
    sub_self,ne_eq,OfNat.ofNat_ne_zero,not_false_eq_true,zero_pow,add_zero]
  exact sq_pos_of_pos hp

variable {d : Direction} {A B C : Body}

lemma Rings.open_nonempty (h : Rings d C) : IsOpen C ∧ C.Nonempty := by
  obtain ⟨n,hn,R,r,z,hp,rfl,_⟩ := h
  constructor
  · apply isOpen_iUnion
    intro i
    unfold tube
    exact isOpen_lt (by fun_prop) continuous_const
  · let i : Fin n := ⟨0,hn⟩
    exact (tube_nonempty d (z i) (hp i).1 (hp i).2).mono (subset_iUnion _ i)

lemma BallLike.open_nonempty (h : BallLike A) : IsOpen A ∧ A.Nonempty := by
  obtain ⟨f,rfl⟩ := h
  exact ⟨Metric.isOpen_ball.preimage f.continuous, ⟨f.symm 0,by simp⟩⟩

theorem Shape.disconnected (h : Shape d A B C) :
    ¬ IsPreconnected (A ∪ C) ∧ ¬ IsPreconnected (B ∪ C) := by
  have dis : Disjoint B C := h.remote.disjoint.mono subset_closure subset_closure
  obtain ⟨co,x,hx⟩ := h.rings.open_nonempty
  have aux : ∀ E : Body, BallLike E → E ⊆ B → ¬ IsPreconnected (E ∪ C) := by
    intro E he eb pc
    obtain ⟨eo,y,hy⟩ := he.open_nonempty
    have ov : E ∩ C = ∅ := disjoint_iff_inter_eq_empty.mp (dis.mono_left eb)
    rcases isPreconnected_iff_subset_of_disjoint.mp pc E C eo co (Subset.refl _)
        (by simp [ov]) with l | r
    · exact Set.disjoint_left.mp dis (eb (l (Or.inr hx))) hx
    · exact Set.disjoint_left.mp dis (eb hy) (r (Or.inl hy))
  exact ⟨aux A h.inner (subset_trans subset_closure h.nested),aux B h.outer (Subset.refl B)⟩

theorem Counterpair.noninjective {k : ℝ} (h : Counterpair k d) :
    ∃ D₁ D₂, Admissible D₁ ∧ Admissible D₂ ∧ D₁ ≠ D₂ ∧
      ¬ IsPreconnected D₁ ∧ ¬ IsPreconnected D₂ ∧
      ∃ f, Physical k d D₁ f ∧ Physical k d D₂ f := by
  obtain ⟨A,B,C,s,ne,f,h₁,h₂⟩ := h
  exact ⟨_,_,s.first,s.second,ne,s.disconnected.1,s.disconnected.2,f,h₁,h₂⟩

end SingleWave

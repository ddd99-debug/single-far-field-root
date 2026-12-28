import SFF.CutRing
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

open RingArray

variable {A B C : Body} {d : Direction}

theorem BallLike.external (a : BallLike A) : IsPreconnected (Exterior A) := by
  obtain ⟨f,rfl⟩ := a
  rw [Exterior,←f.preimage_closure,closure_ball _ one_ne_zero,←preimage_compl,
    f.isPreconnected_preimage]
  have k : 1 < Module.rank ℝ Space := by
    rw [←Module.finrank_eq_rank];norm_num [Space]
  let s : ℝ × Space → Space := fun t => t.1 • t.2
  have h := (isPreconnected_Ioi (a := (1:ℝ))).prod (isPreconnected_sphere k 0 1)
  have w : Continuous s := continuous_fst.smul continuous_snd
  convert h.image s w.continuousOn using 1
  ext x
  simp only [mem_compl_iff,mem_closedBall,dist_zero_right,not_le,mem_image,Prod.exists,mem_prod,
    mem_Ioi,mem_sphere]
  constructor
  · intro p
    have pn := zero_lt_one.trans p
    refine ⟨‖x‖,‖x‖⁻¹ • x,⟨p,?_⟩,smul_inv_smul₀ pn.ne' _⟩
    rw [norm_smul,Real.norm_eq_abs,abs_of_pos (by positivity),inv_mul_cancel₀ pn.ne']
  · rintro ⟨r,y,⟨pr,ey⟩,rfl⟩
    simpa [s,norm_smul,ey,Real.norm_eq_abs,abs_of_pos (zero_lt_one.trans pr)] using pr

theorem BallLike.joint (a : BallLike A) (r : Rings d C) (g : Gap (closure A) (closure C)) :
    Bornology.IsBounded C ∧ IsConnected (Exterior (A ∪ C)) := by
  obtain ⟨n,_,R,h,z,p,rfl,k⟩ := r
  let E (i : Fin n) := tube d (R i) (h i) (z i)
  let U (s : Finset (Fin n)) := ⋃ i ∈ s, E i
  have ind (s : Finset (Fin n)) :
      Bornology.IsBounded (U s) ∧ IsPreconnected (Exterior (A ∪ U s)) := by
    induction s using Finset.induction_on with
    | empty => simpa [U] using a.external
    | @insert i s hi ih =>
      have id : U (insert i s) = U s ∪ E i := by simp [U,union_comm]
      rw [id,←union_assoc]
      have b := tube_bounded (p i).1 d (R i) (z i)
      refine ⟨ih.1.union b,?_⟩
      have c : IsCompact (closure (A ∪ U s)) := isCompact_iff_isClosed_bounded.mpr
        ⟨isClosed_closure,(a.bounded.union ih.1).closure⟩
      have j : Disjoint (closure (A ∪ U s)) (closure (E i)) := by
        rw [closure_union]
        refine disjoint_union_left.mpr ⟨g.disjoint.mono_right (closure_mono (subset_iUnion E i)),?_⟩
        have ei : U s ⊆ ⋃ j : ↥s, E j := by
          intro x hx
          obtain ⟨j,hj⟩ := mem_iUnion.mp hx
          obtain ⟨hj',l⟩ := mem_iUnion.mp hj
          exact mem_iUnion.mpr ⟨⟨j,hj'⟩,l⟩
        apply Disjoint.mono_left (closure_mono ei)
        rw [closure_iUnion_of_finite]
        exact disjoint_iUnion_left.mpr (fun j => k (fun t => hi (t ▸ j.property)))
      have l : (closure (A ∪ U s)).Nonempty :=
        a.open_nonempty.2.mono (subset_union_left.trans subset_closure)
      rw [Exterior,closure_union]
      exact avoid_ring c l ih.2 (p i).1 (p i).2 j
  have result : Bornology.IsBounded (⋃ i, E i) ∧ IsPreconnected (Exterior (A ∪ ⋃ i, E i)) :=
    by simpa [U] using ind Finset.univ
  obtain ⟨m,b⟩ := (at_infinity (a.bounded.union result.1)).exists
  exact ⟨result.1,⟨⟨_,b d⟩,result.2⟩⟩

theorem pair_admissible (a : BallLike A) (wa : Wall A) (r : Rings d C)
    (g : Gap (closure A) (closure C)) : Admissible (A ∪ C) :=
  joint_admissible a wa r (a.joint r g).1 g (a.joint r g).2

/-- The resulting two exteriors are connected separately. -/
theorem makeShape (a : BallLike A) (b : BallLike B) (wa : Wall A) (wb : Wall B)
    (n : closure A ⊆ B) (m : Gap (frontier A) (frontier B)) (r : Rings d C)
    (g : Gap (closure B) (closure C)) : Shape d A B C := by
  have l : Gap (closure A) (closure C) := by
    obtain ⟨δ,hδ,p⟩ := g
    exact ⟨δ,hδ,fun x hx => p x (subset_closure (n hx))⟩
  exact ⟨a,b,wa,wb,n,m,r,g,pair_admissible a wa r l,pair_admissible b wb r g⟩

end SingleWave

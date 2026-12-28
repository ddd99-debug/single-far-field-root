import SFF.TubeWall
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

variable {A B C : Body} {d : Direction}

lemma Wall.finite {ι : Type} [Finite ι] {D : ι → Body} (h : ∀ i, Wall (D i))
    (dis : Pairwise (fun i j => Disjoint (closure (D i)) (closure (D j)))) :
    Wall (⋃ i, D i) := by
  intro x hx
  have cl := hx.1
  rw [closure_iUnion_of_finite] at cl
  obtain ⟨i,hi⟩ := mem_iUnion.mp cl
  have he : ∀ᶠ y in 𝓝 x, ∀ j, y ∈ D j → j = i := by
    apply eventually_all.mpr
    intro j
    by_cases a : j = i
    · exact Eventually.of_forall (fun _ _ => a)
    have z : x ∈ (closure (D j))ᶜ := fun k => Set.disjoint_left.mp (dis a) k hi
    filter_upwards [isClosed_closure.isOpen_compl.mem_nhds z] with y hy
    exact fun ky => False.elim (hy (subset_closure ky))
  have hi' : x ∈ frontier (D i) := ⟨hi,fun b => hx.2 (interior_mono (subset_iUnion D i) b)⟩
  obtain ⟨f,a,b,c,r⟩ := h i x hi'
  refine ⟨f,a,b,c,?_⟩
  filter_upwards [r,he] with y hy t
  rw [←hy]
  refine ⟨?_,fun h => subset_iUnion D i h⟩
  intro l
  obtain ⟨j,hj⟩ := mem_iUnion.mp l
  exact t j hj ▸ hj

lemma Wall.union (a : Wall A) (b : Wall B) (d : Disjoint (closure A) (closure B)) :
    Wall (A ∪ B) := by
  intro x hx
  rcases frontier_union_subset A B hx with l|l
  · obtain ⟨f,r,s,t,e⟩ := a x l.1
    have k : x ∈ (closure B)ᶜ := fun h => Set.disjoint_left.mp d l.1.1 h
    refine ⟨f,r,s,t,?_⟩
    filter_upwards [e,isClosed_closure.isOpen_compl.mem_nhds k] with y hy ky
    have z : y ∉ B := fun h => ky (subset_closure h)
    simpa [z] using hy
  · obtain ⟨f,r,s,t,e⟩ := b x l.2
    have k : x ∈ (closure A)ᶜ := fun h => Set.disjoint_left.mp d h l.2.1
    refine ⟨f,r,s,t,?_⟩
    filter_upwards [e,isClosed_closure.isOpen_compl.mem_nhds k] with y hy ky
    have z : y ∉ A := fun h => ky (subset_closure h)
    simpa [z] using hy

theorem Rings.analytic (r : Rings d C) : Wall C := by
  obtain ⟨n,_,R,h,z,p,rfl,k⟩ := r
  exact Wall.finite (fun i => RingArray.tube_wall (p i).1 (p i).2 d (z i)) k

lemma BallLike.bounded (a : BallLike A) : Bornology.IsBounded A := by
  obtain ⟨f,rfl⟩ := a
  apply ((isCompact_closedBall (0:Space) 1).image f.symm.continuous).isBounded.subset
  intro x hx
  exact ⟨f x,ball_subset_closedBall hx,f.symm_apply_apply x⟩

/-- Once connectedness of the exterior is established, all the other
    admissibility conditions for the union follow from its pieces. -/
theorem joint_admissible (a : BallLike A) (w : Wall A) (r : Rings d C)
    (b : Bornology.IsBounded C) (g : Gap (closure A) (closure C))
    (e : IsConnected (Exterior (A ∪ C))) : Admissible (A ∪ C) :=
  ⟨a.open_nonempty.2.mono subset_union_left,a.bounded.union b,
    a.open_nonempty.1.union r.open_nonempty.1,w.union r.analytic g.disjoint,e⟩

end SingleWave

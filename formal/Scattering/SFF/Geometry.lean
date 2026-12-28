import SFF.Waves

/-! Geometric and scattering statements of the counterexample. -/
noncomputable section
open Set InnerProductSpace
namespace SingleWave

def tube (d : Direction) (R h z : ℝ) : Body :=
  {x | (‖x - (inner ℝ d.val x) • d.val‖ - R)^2 + (inner ℝ d.val x - z)^2 < h^2}

def Rings (d : Direction) (C : Body) : Prop :=
  ∃ n : ℕ, 0 < n ∧ ∃ R h z : Fin n → ℝ,
    (∀ i, 0 < h i ∧ h i < R i) ∧ C = ⋃ i, tube d (R i) (h i) (z i) ∧
    Pairwise fun i j => Disjoint (closure (tube d (R i) (h i) (z i)))
      (closure (tube d (R j) (h j) (z j)))

def Gap (A B : Body) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∀ x ∈ A, ∀ y ∈ B, δ ≤ ‖x - y‖

def BallLike (A : Body) : Prop :=
  ∃ f : Space ≃ₜ Space, A = f ⁻¹' Metric.ball (0 : Space) 1

structure Shape (d : Direction) (A B C : Body) : Prop where
  inner : BallLike A
  outer : BallLike B
  wallA : Wall A
  wallB : Wall B
  nested : closure A ⊆ B
  clearance : Gap (frontier A) (frontier B)
  rings : Rings d C
  remote : Gap (closure B) (closure C)
  first : Admissible (A ∪ C)
  second : Admissible (B ∪ C)

/-- Two solution witnesses with the *same* scattered field, up to arbitrary
    extensions into the material. This predicate does not assert uniqueness. -/
def Witness (k : ℝ) (d : Direction) : Prop :=
  ∃ A B C, Shape d A B C ∧ A ∪ C ≠ B ∪ C ∧
    ∃ u f, Solves k d (A ∪ C) u f ∧ Solves k d (B ∪ C) u f

/-- All sound-soft solutions for each obstacle have the specified pattern. -/
def Physical (k : ℝ) (d : Direction) (D : Body) (f : Pattern) : Prop :=
  (∃ u, Solves k d D u f) ∧ ∀ u g, Solves k d D u g → g = f

def Counterpair (k : ℝ) (d : Direction) : Prop :=
  ∃ A B C, Shape d A B C ∧ A ∪ C ≠ B ∪ C ∧
    ∃ f, Physical k d (A ∪ C) f ∧ Physical k d (B ∪ C) f

def MainStatement : Prop := ∀ k : ℝ, 0 < k → ∀ d : Direction, Counterpair k d

/-- The exterior uniqueness input, formulated for one fixed incidence. -/
def ExteriorUniqueness (k : ℝ) (d : Direction) : Prop :=
  ∀ D, Admissible D → ∀ u v f g, Solves k d D u f → Solves k d D v g →
    EqOn u v (Exterior D)

variable {k : ℝ} {d : Direction} {A B C : Body}

theorem Gap.disjoint (h : Gap A B) : Disjoint A B := by
  obtain ⟨δ,hδ,h⟩ := h
  apply Set.disjoint_left.mpr
  intro x hx hx'
  have b := h x hx x hx'
  rw [sub_self, norm_zero] at b
  exact hδ.not_ge b

theorem BallLike.has_frontier (h : BallLike A) : (frontier A).Nonempty := by
  obtain ⟨f,rfl⟩ := h
  rw [← f.preimage_frontier, frontier_ball (0 : Space) one_ne_zero]
  let x : Space := EuclideanSpace.single 0 (1:ℝ)
  refine ⟨f.symm x, ?_⟩
  simp [x]

theorem Shape.distinct (s : Shape d A B C) : A ∪ C ≠ B ∪ C := by
  obtain ⟨x,hx⟩ := s.inner.has_frontier
  have hxB : x ∈ B := s.nested hx.1
  have op : IsOpen A := by
    obtain ⟨f,eq⟩ := s.inner
    rw [eq]
    exact Metric.isOpen_ball.preimage f.continuous
  have out : x ∉ A := by rw [op.frontier_eq] at hx; exact hx.2
  have sep : x ∉ C := fun hc =>
    Set.disjoint_left.mp s.remote.disjoint (subset_closure hxB) (subset_closure hc)
  intro he
  have bad : x ∈ A ∪ C := he.symm ▸ (show x ∈ B ∪ C from Or.inl hxB)
  exact bad.elim out sep

theorem Witness.physical (w : Witness k d) (unique : ExteriorUniqueness k d) :
    Counterpair k d := by
  obtain ⟨A,B,C,s,ne,u,f,ha,hb⟩ := w
  refine ⟨A,B,C,s,ne,f, ⟨⟨u,ha⟩, ?_⟩, ⟨⟨u,hb⟩, ?_⟩⟩
  · intro v g hv
    apply hv.1.far.unique ha.1.far
    filter_upwards [at_infinity s.first.bounded] with r hr
    exact fun θ => unique _ s.first _ _ _ _ hv ha (hr θ)
  · intro v g hv
    apply hv.1.far.unique hb.1.far
    filter_upwards [at_infinity s.second.bounded] with r hr
    exact fun θ => unique _ s.second _ _ _ _ hv hb (hr θ)

end SingleWave

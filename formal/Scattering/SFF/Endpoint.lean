import SFF.Geometry
import SFF.Return

/-! From the local section and the return equation to two exterior solutions. -/
noncomputable section
open Set
namespace SingleWave

theorem join_fields {k : ℝ} {d : Direction} {A B C : Body}
    {w r : Wave} {f g : Pattern} (s : Shape d A B C)
    (hw : ExteriorWave k A w f) (hr : ExteriorWave k C r g)
    (central : ∀ x ∈ frontier A ∪ frontier B, plane k d x + r x + w x = 0)
    (remote : ∀ x ∈ frontier C, r x = -(plane k d x + w x)) :
    Solves k d (A ∪ C) (w+r) (f+g) ∧ Solves k d (B ∪ C) (w+r) (f+g) := by
  have combined := hw.add hr (s.first.bounded.subset subset_union_left)
    (s.first.bounded.subset subset_union_right)
  have inc : A ∪ C ⊆ B ∪ C :=
    union_subset_union (subset_trans subset_closure s.nested) (Subset.refl C)
  have ends : ∀ E : Body, frontier E ⊆ frontier A ∪ frontier B →
      ∀ x ∈ frontier (E ∪ C), plane k d x + (w+r) x = 0 := by
    intro E hE x hx
    rcases frontier_union_subset E C hx with ha | hc
    · rw [Pi.add_apply, add_comm (w x), ← add_assoc]
      exact central x (hE ha.1)
    · rw [Pi.add_apply, remote x hc.2, ← add_assoc, add_neg_cancel]
  exact ⟨⟨combined, ends A subset_union_left⟩, ⟨combined.restrict inc, ends B subset_union_right⟩⟩

/-- Central and remote solver outputs for one parameter value. No global
    boundary condition for the proposed combined solution is a field here. -/
structure Components (k : ℝ) (d : Direction) where
  A : Body
  B : Body
  C : Body
  shape : Shape d A B C
  q : Wave
  Q₁ : Wave
  Q₂ : Wave
  w : Wave
  f : Pattern
  scatter : Wave → Wave
  g : Pattern
  central_out : ExteriorWave k A w f
  torus_out : ExteriorWave k C (scatter (plane k d + w)) g
  dirichlet : ∀ x ∈ frontier C, scatter (plane k d + w) x = -(plane k d x + w x)
  superpose : ∀ x ∈ frontier A ∪ frontier B,
    scatter (plane k d + w) x = scatter (plane k d) x + scatter w x

variable {k : ℝ} {d : Direction}

def Components.load (D : Components k d) (c : ℂ) : Wave :=
  D.w + c.re • D.Q₁ + c.im • D.Q₂

/-- The local series is evaluated only on the two central walls. The remote
    input uses the outgoing wave and the finite controls, never the series. -/
structure Feedback (D : Components k d) (eval : Modes → Wave)
    (v t : Modes) (c : ℂ) : Prop where
  section_eq : ∀ x ∈ frontier D.A ∪ frontier D.B,
    D.q x + eval v x + D.load c x = 0
  return_eq : ∀ x ∈ frontier D.A ∪ frontier D.B,
    eval t x = plane k d x + D.scatter (plane k d) x - D.q x + D.scatter (D.load c) x

theorem Feedback.at_root {D : Components k d} {eval : Modes → Wave}
    {v t : Modes} {c : ℂ} (h : Feedback D eval v t c) (hv : v = t) (hc : c = 0) :
    Witness k d := by
  subst t c
  have load : D.load 0 = D.w := by simp [Components.load]
  refine ⟨D.A,D.B,D.C,D.shape,D.shape.distinct,D.w + D.scatter (plane k d + D.w),D.f + D.g,
    join_fields D.shape D.central_out D.torus_out ?_ D.dirichlet⟩
  intro x hx
  have z := h.section_eq x hx
  rw [h.return_eq x hx, load] at z
  rw [D.superpose x hx, ← z]
  abel

theorem Bounds.witness {P : Type} [MetricSpace P] {ρ K : ℝ} {A : Set P}
    {T : Modes × P → Modes} {c : Modes × P → ℂ} (b : Bounds ρ K A T c)
    (roots : Projected ρ A T c) (eval : Modes → Wave)
    (realize : ∀ p ∈ Domain ρ A, ∃ D : Components k d, Feedback D eval p.1 (T p) (c p)) :
    Witness k d := by
  obtain ⟨p,hp,_,_,hv,hc⟩ := b.full_root roots
  obtain ⟨D,hD⟩ := realize p hp
  exact hD.at_root hv hc

end SingleWave

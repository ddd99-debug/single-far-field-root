import SFF.Columns
import SFF.Flux

/-! Conditional reduction of Theorem 1.1. The paper's target is the closed
    proposition SingleWave.MainStatement. No declaration here proves it
    without hypotheses. -/
noncomputable section
open Set
namespace SingleWave

def oddFactor : ℕ → ℝ
  | 0 => 1
  | n+1 => (2*(n:ℝ)+3)*oddFactor n

/-- The regular zonal basis at k=1, with the limiting value at the origin. -/
def basis (l : ℕ) (x : Space) : ℝ :=
  if x = 0 then (if l = 0 then 1 else 0) else
  oddFactor l * Seed.sphJ l ‖x‖ * Seed.leg l (inner ℝ axis.val x / ‖x‖)

/-- v_l = a_l L^l in the scaled representation of X_L. -/
def term (L : ℝ) (v : Modes) (x : Space) (l : ℕ) : ℂ :=
  v l * ((basis l x / L^l : ℝ) : ℂ)

def evaluate (L : ℝ) (v : Modes) (x : Space) : ℂ := ∑' l, term L v x l

def Converges (L : ℝ) (v : Modes) (S : Body) :=
  ∀ x ∈ S, Summable (term L v x)

/-- Open construction problem at unit wave number. The two matrices in
    the error bounds are the residuals of the full shifted systems. -/
structure Construction where
  ρ : ℝ
  K : ℝ
  L : ℝ
  Lpos : 0 < L
  T : Modes × ℂ → Modes
  c : Modes × ℂ → ℂ
  analytic_bounds : Bounds ρ K annulus T c
  leftSystem : Seed.Columns (2/25)
  rightSystem : Seed.Columns (9/100)
  left_valid : 0 < leftSystem.matrix.det
  right_valid : rightSystem.matrix.det < 0
  t : ℝ
  active : t ≠ 0
  inner_error : ∀ χ, ‖c (0,point innerU χ) - t * leftSystem.matrix.loop χ‖ <
    ‖(t:ℂ) * leftSystem.matrix.loop χ‖
  outer_error : ∀ χ, ‖c (0,point outerU χ) - t * rightSystem.matrix.loop χ‖ <
    ‖(t:ℂ) * rightSystem.matrix.loop χ‖
  assemble : ∀ p ∈ Domain ρ annulus, ∃ D : Components 1 axis,
    Converges L p.1 (frontier D.A ∪ frontier D.B) ∧
    Converges L (T p) (frontier D.A ∪ frontier D.B) ∧
    Feedback D (evaluate L) p.1 (T p) (c p)

def Construction.loops (h : Construction) : LoopData h.c :=
  ⟨h.leftSystem.matrix,h.rightSystem.matrix,h.t,h.left_valid,h.right_valid,
    h.active,h.inner_error,h.outer_error⟩

theorem Construction.normalized (h : Construction) (degree : AnnularContinuation) :
    Witness 1 axis := by
  obtain ⟨p,hp,_,_,hv,hc⟩ := h.analytic_bounds.joint_root h.loops degree
  obtain ⟨D,_,_,feedback⟩ := h.assemble p hp
  exact feedback.at_root hv hc

/-- The reductions meet here. Continuation proves the last two inputs
    and specializes this implication to from_construction. -/
theorem reduction (h : Construction) (degree : AnnularContinuation)
    (green : ∀ k : ℝ, 0 < k → ∀ d : Direction, Green k d) : MainStatement := by
  intro k hk d
  exact ((h.normalized degree).rescale k hk d).of_green hk (green k hk d)

end SingleWave

import SFF.FieldDevice
import SFF.ManyBodyInverse
noncomputable section
open Set Filter Topology Metric
namespace SingleWave.Zonal

def AngularEquation.plus {r : ℝ} {u v f g : ℝ → ℂ}
    (a : AngularEquation r u f) (b : AngularEquation r v g) :
    AngularEquation r (fun x => u x + v x) (fun x => f x + g x) where
  slopeF x := a.slopeF x + b.slopeF x
  diff x hx := (a.diff x hx).add (b.diff x hx)
  divergence x hx := by
    simp_rw [mul_add]
    exact (a.divergence x hx).add (b.divergence x hx)

def Regular.plus {R : ℝ} (u v : Regular R) : Regular R where
  F z x := u.F z x + v.F z x
  G z x := u.G z x + v.G z x
  H z x := u.H z x + v.H z x
  cf := ContinuousOn.add u.cf v.cf
  cg := ContinuousOn.add u.cg v.cg
  ch := ContinuousOn.add u.ch v.ch
  fg z hz x hx := (u.fg z hz x hx).add (v.fg z hz x hx)
  gh z hz x hx := (u.gh z hz x hx).add (v.gh z hz x hx)
  pde r hr := by
    have q := (u.pde r hr).plus (v.pde r hr)
    convert! q using 1
    funext x
    ring
end SingleWave.Zonal

namespace SingleWave.Scattering
open Zonal

/-- A density on the fixed meridians determines a radiating potential,
    its boundary limit and its regular continuation on the central ball.
    The trace operator T includes the jump term and every interaction. -/
structure Layer (E : Type) [NormedAddCommGroup E] [NormedSpace ℂ E] (A : Op E)
    (L : ℝ) (C : Body) where
  T : Op E
  perturb : Perturbation A T
  restrictLoad : Wave →ₗ[ℂ] E
  boundary : E →ₗ[ℂ] Wave
  potential : E →ₗ[ℂ] Wave
  pattern : E → Pattern
  radiation : ∀ σ, ExteriorWave 1 C (potential σ) (pattern σ)
  jump : ∀ σ, EqOn (potential σ) (boundary (T σ)) (frontier C)
  interiorField : E → Regular (6*L)
  real_values : ∀ σ x, ‖x‖ ≤ L → (interiorField σ).realField x = potential σ x
  sample : ℝ → E →L[ℂ] ℂ
  imaginary : ∀ σ x, x ∈ unit → (interiorField σ).trace x = sample x σ

namespace Layer
variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
    {A : Op E} {L : ℝ} {C : Body} (B : Layer E A L C)

/-- The load need only have a representable trace on C. -/
def admissible (f : Wave) : Prop :=
  EqOn (B.boundary (B.restrictLoad f)) f (frontier C)

theorem sum {f g : Wave} (a : B.admissible f) (b : B.admissible g) : B.admissible (f+g) := by
  intro x hx
  rw [map_add,map_add,Pi.add_apply,a hx,b hx,Pi.add_apply]

def rhs (f : Wave) := -B.restrictLoad f
def density (f : Wave) := Ring.inverse B.T (B.rhs f)
def scattered (f : Wave) := B.potential (B.density f)
def returned (f : Wave) := B.interiorField (B.density f)

lemma superpose (f g : Wave) : B.scattered (f+g) = B.scattered f + B.scattered g := by
  simp only [scattered,density,rhs,map_add,neg_add]

lemma at_target (f : Wave) (x : Space) (hx : ‖x‖ ≤ L) :
    (B.returned f).realField x = B.scattered f x :=
  B.real_values _ x hx

variable [CompleteSpace E]

/-- The entire boundary condition follows from inversion, including
    repeated scattering. The load is not prescribed as a density. -/
theorem exterior {f : Wave} (h : B.admissible f) :
    ExteriorWave 1 C (B.scattered f) (B.pattern (B.density f)) ∧
    ∀ x ∈ frontier C, B.scattered f x = -(f x) := by
  refine ⟨B.radiation _,fun x hx => ?_⟩
  rw [scattered,B.jump _ hx,density,B.perturb.solves,rhs,map_neg,Pi.neg_apply,h hx]

theorem scattered_bound (f : Wave) {x : ℝ} (hx : x ∈ unit) :
    ‖(B.returned f).trace x‖ ≤ ‖B.sample x‖ * (2 * ‖Ring.inverse A‖ * ‖B.rhs f‖) := by
  rw [returned,B.imaginary _ x hx]
  apply ((B.sample x).le_opNorm _).trans
  apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
  exact ((Ring.inverse B.T).le_opNorm _).trans
    (mul_le_mul_of_nonneg_right B.perturb.full_bound (norm_nonneg _))

theorem interaction_error (f : Wave) {x : ℝ} (hx : x ∈ unit) :
    ‖(B.returned f).trace x - B.sample x (Ring.inverse A (B.rhs f))‖ ≤
      ‖B.sample x‖ * (2*‖Ring.inverse A‖^2 * ‖B.T-A‖ * ‖B.rhs f‖) := by
  rw [returned,B.imaginary _ x hx,← map_sub]
  exact ((B.sample x).le_opNorm _).trans
    (mul_le_mul_of_nonneg_left (B.perturb.load_error _) (norm_nonneg _))

end Layer
end SingleWave.Scattering

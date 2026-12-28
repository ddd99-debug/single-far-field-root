import SFF.Layer
noncomputable section
open Set Filter Topology Metric
namespace SingleWave.Scattering
open Zonal

/-- One geometry and central solution before the layer equation is solved. -/
structure Setup (E : Type) [NormedAddCommGroup E] [NormedSpace ℂ E] (P : Op E) (L : ℝ) where
  A : Body
  B : Body
  C : Body
  shape : Shape axis A B C
  inside : ∀ x ∈ frontier A ∪ frontier B, ‖x‖ ≤ L
  q : Wave
  Q₁ : Wave
  Q₂ : Wave
  w : Wave
  f : Pattern
  central_out : ExteriorWave 1 A w f
  layer : Layer E P L C
  planeTrace : layer.admissible (plane 1 axis)
  outTrace : layer.admissible w
  offset : Regular (6*L)
  incident : ∀ x : Space, ‖x‖ ≤ L → offset.realField x = plane 1 axis x - q x

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
    {P : Op E} {L ρ : ℝ} {c : Parameter → ℂ}

namespace Setup
variable (s : Setup E P L)

def load (z : ℂ) := s.w + z.re • s.Q₁ + z.im • s.Q₂
def light := s.offset.plus (s.layer.returned (plane 1 axis))
def back (z : ℂ) := s.layer.returned (s.load z)

variable [CompleteSpace E]

def components : Components 1 axis where
  A := s.A
  B := s.B
  C := s.C
  shape := s.shape
  q := s.q
  Q₁ := s.Q₁
  Q₂ := s.Q₂
  w := s.w
  f := s.f
  scatter := s.layer.scattered
  g := s.layer.pattern (s.layer.density (plane 1 axis+s.w))
  central_out := s.central_out
  torus_out := (s.layer.exterior (s.layer.sum s.planeTrace s.outTrace)).1
  dirichlet := (s.layer.exterior (s.layer.sum s.planeTrace s.outTrace)).2
  superpose x _ := congrFun (s.layer.superpose _ _) x

omit [CompleteSpace E] in
lemma direct (x : Space) (hx : ‖x‖ ≤ L) :
    s.light.realField x = plane 1 axis x + s.layer.scattered (plane 1 axis) x - s.q x := by
  change s.offset.realField x + (s.layer.returned (plane 1 axis)).realField x = _
  rw [s.incident x hx,s.layer.at_target _ x hx]
  abel

def primaryError (x : ℝ) :=
  ‖s.offset.trace x + s.layer.sample x (Ring.inverse P (s.layer.rhs (plane 1 axis)))‖

def additionalError (x : ℝ) := ‖s.layer.sample x‖ *
  (2*‖Ring.inverse P‖^2 * ‖s.layer.T-P‖ * ‖s.layer.rhs (plane 1 axis)‖)

lemma light_estimate {x} (hx : x ∈ unit) :
    ‖s.light.trace x‖ ≤ s.primaryError x + s.additionalError x := by
  let a := s.layer.sample x (Ring.inverse P (s.layer.rhs (plane 1 axis)))
  change ‖s.offset.trace x + (s.layer.returned (plane 1 axis)).trace x‖ ≤ _
  have e : s.offset.trace x + (s.layer.returned (plane 1 axis)).trace x =
      (s.offset.trace x + a) + ((s.layer.returned (plane 1 axis)).trace x - a) := by abel
  rw [e]
  exact (norm_add_le ..).trans (add_le_add le_rfl (s.layer.interaction_error _ hx))

end Setup

/-- Bounds on kernels and loads before solving the interacting equation. -/
structure Realization (P : Op E) (L ρ : ℝ) (c : Parameter → ℂ) where
  S : Parameter → Setup E P L
  central : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (S p).A ∪ frontier (S p).B,
    (S p).q x + evaluate L p.1 x + (S p).load (c p) x = 0
  primary : ∀ p ∈ Domain ρ annulus, ∀ x ∈ unit, (S p).primaryError x ≤ ρ/48
  interactions : ∀ p ∈ Domain ρ annulus, ∀ x ∈ unit, (S p).additionalError x ≤ ρ/48
  feedback : ∀ p ∈ Domain ρ annulus, ∀ x ∈ unit, ‖(S p).layer.sample x‖ *
    (2 * ‖Ring.inverse P‖ * ‖(S p).layer.rhs ((S p).load (c p))‖) ≤ ρ/24
  operator : ContinuousOn (fun p => (S p).layer.T) (Domain ρ annulus)
  sample : ∀ x ∈ unit, ContinuousOn (fun p => (S p).layer.sample x) (Domain ρ annulus)
  offset : ∀ x ∈ unit, ContinuousOn (fun p => (S p).offset.trace x) (Domain ρ annulus)
  first : ContinuousOn (fun p => (S p).layer.rhs (plane 1 axis)) (Domain ρ annulus)
  second : ContinuousOn (fun p => (S p).layer.rhs ((S p).load (c p))) (Domain ρ annulus)

namespace Realization
variable [CompleteSpace E] (r : Realization P L ρ c)

lemma cont {g : Parameter → Wave} {x : ℝ} (hx : x ∈ unit)
    (b : ContinuousOn (fun p => (r.S p).layer.rhs (g p)) (Domain ρ annulus)) :
    ContinuousOn (fun p => ((r.S p).layer.returned (g p)).trace x) (Domain ρ annulus) := by
  have q := Perturbation.varies r.operator b (fun p _ => (r.S p).layer.perturb)
  apply ((r.sample x hx).clm_apply q).congr
  intro p _
  exact (r.S p).layer.imaginary _ x hx

def device : FieldDevice L ρ c where
  family p := (r.S p).components
  inside p _ := (r.S p).inside
  central := r.central
  light := {
    field := fun p => (r.S p).light
    bound := by
      intro p hp x hx
      exact ((r.S p).light_estimate hx).trans
        ((add_le_add (r.primary p hp x hx) (r.interactions p hp x hx)).trans_eq (by ring))
    varies := fun x hx => (r.offset x hx).add
      (r.cont (g := fun _ => plane 1 axis) hx r.first) }
  back := {
    field := fun p => (r.S p).back (c p)
    bound := fun p hp x hx => ((r.S p).layer.scattered_bound _ hx).trans (r.feedback p hp x hx)
    varies := fun _ hx => r.cont (g := fun p => (r.S p).load (c p)) hx r.second }
  direct p _ x hx := (r.S p).direct x ((r.S p).inside x hx)
  bounced p _ x hx := (r.S p).layer.at_target _ _ ((r.S p).inside x hx)

end Realization

/-- The central iteration and physical layer data are still inputs. -/
theorem from_layers [CompleteSpace E] {τ δ A K H : ℝ}
    (w : Newton.Iterates verifiedSystems τ δ A K H) (hL : 0 < L)
    (layers : ∀ t ∈ Ioo (0:ℝ) τ, ∀ ρ ∈ Ioc (0:ℝ) δ,
      ∃ P : Op E, Nonempty (Realization P L ρ (w.control t))) :
    MainStatement := by
  apply from_fields w hL
  intro t ht ρ hρ
  obtain ⟨P,⟨r⟩⟩ := layers t ht ρ hρ
  exact ⟨r.device⟩

end SingleWave.Scattering

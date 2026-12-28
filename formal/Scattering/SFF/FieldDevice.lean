import SFF.RealReadout
import SFF.Verified
noncomputable section
open Set Filter Topology Metric
namespace SingleWave
open Zonal

/-- The two inputs here are fields on the local ball. Their spherical
    coefficients are computed from the fields, with no projection data. -/
structure Response (L ρ : ℝ) where
  field : Parameter → Regular (6*L)
  bound : ∀ p ∈ Domain ρ annulus, ∀ x ∈ unit, ‖(field p).trace x‖ ≤ ρ/24
  varies : ∀ x ∈ unit, ContinuousOn (fun p => (field p).trace x) (Domain ρ annulus)

namespace Response
variable {L ρ : ℝ} (r : Response L ρ)

def data (pos : 0 < L) : AngularData ρ where
  angles p := (r.field p).trace
  bounded := r.bound
  regular p _ := (r.field p).cf.slice (node_in pos)
  varies := r.varies

def coefficients (pos : 0 < L) : TraceFamily L ρ := (r.data pos).family L

lemma evaluate_eq (pos : 0 < L) {p} (hp : p ∈ Domain ρ annulus) (x : Space) (hx : ‖x‖ ≤ L) :
    evaluate L ((r.coefficients pos).value p) x = (r.field p).realField x :=
  (r.field p).readout pos ((r.data pos).eqn L hp) x hx

end Response

/-- A real-space version of the two remaining boundary value problems.
    Only the values and regularity of the two returned fields are requested.
    The complex coefficients, both series and the compact tails are derived. -/
structure FieldDevice (L ρ : ℝ) (c : Parameter → ℂ) where
  light : Response L ρ
  back : Response L ρ
  family : Parameter → Components 1 axis
  inside : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B, ‖x‖ ≤ L
  central : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B,
    (family p).q x + evaluate L p.1 x + (family p).load (c p) x = 0
  direct : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B,
    (light.field p).realField x =
      plane 1 axis x + (family p).scatter (plane 1 axis) x - (family p).q x
  bounced : ∀ p ∈ Domain ρ annulus,
    ∀ x ∈ frontier (family p).A ∪ frontier (family p).B,
    (back.field p).realField x = (family p).scatter ((family p).load (c p)) x

def FieldDevice.toDevice {L ρ : ℝ} {c : Parameter → ℂ}
    (D : FieldDevice L ρ c) (h : 0 < L) : Device L ρ c where
  light := D.light.coefficients h
  back := D.back.coefficients h
  family := D.family
  inside := D.inside
  central := D.central
  direct p hp x hx :=
    (D.light.evaluate_eq h hp _ (D.inside p hp x hx)).trans (D.direct p hp x hx)
  bounced p hp x hx :=
    (D.back.evaluate_eq h hp _ (D.inside p hp x hx)).trans (D.bounced p hp x hx)

theorem from_fields {τ δ A K H L : ℝ}
    (w : Newton.Iterates verifiedSystems τ δ A K H) (hL : 0 < L)
    (D : ∀ t ∈ Ioo (0:ℝ) τ, ∀ ρ ∈ Ioc (0:ℝ) δ, Nonempty (FieldDevice L ρ (w.control t))) :
    MainStatement := by
  apply from_iterates w hL
  exact fun t ht ρ hρ => (D t ht ρ hρ).map (fun q => q.toDevice hL)

end SingleWave

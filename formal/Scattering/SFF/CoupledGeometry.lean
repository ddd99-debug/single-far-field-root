import SFF.JointResponse
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open Toroidal.Duality RingArray
variable {C : Body} {L u : ℝ} {v : Modes}

/-- The same physical ring solver works with the whole small-input
    family of shapes, including the two regular control loads. -/
theorem devices {J : Type} [Fintype J] [Nonempty J] {β : J → ℝ} {B : ℝ} (P : Plan β B) :
    ∀ᶠ R : ℝ in atTop, ∀ z, ∃ _ : Solver (P.union axis R z),
      ∀ L : ℝ, 30 ≤ L → ∀ u ∈ parameter, ∀ v : Modes, Small v →
      Shape axis (material L u a v) (material L u b v) (P.union axis R z) := by
  filter_upwards [all_shapes P,P.geometry axis 8] with R hr g
  exact fun z => ⟨(ring_solver (g z).1).some,hr z⟩

variable (S : Solver C) (hl : 30 ≤ L) (hu : u ∈ parameter) (hv : Small v)
    (sh : Shape axis (material L u a v) (material L u b v) C)

def device (S : Solver C) (hl : 30 ≤ L) (hu : u ∈ parameter) (hv : Small v)
    (sh : Shape axis (material L u a v) (material L u b v) C) (χ : ℝ) :
    Components 1 axis where
  A := material L u a v
  B := material L u b v
  C := C
  shape := sh
  q := Physics.q 0 axis u χ
  Q₁ := Qfield 1 u χ
  Q₂ := Qfield 2 u χ
  w := w 0 axis u χ
  f := farSeed 0 axis u χ
  scatter := S.returned
  g := (S.S (plane 1 axis + w 0 axis u χ)).2
  central_out := outgoing hl hu (.inl rfl) hv χ
  torus_out := (S.original u χ).1
  dirichlet := (S.original u χ).2.2
  superpose x _ := congrFun (S.split u χ) x

lemma secondary_response (χ : ℝ) (c : ℂ) :
    let d := device S hl hu hv sh χ
    ExteriorWave 1 d.C (d.scatter (d.load c)) (S.S (d.load c)).2 ∧
      ∀ x ∈ frontier d.C, d.scatter (d.load c) x = -(d.load c x) :=
  ⟨(S.secondary u χ c).1,(S.secondary u χ c).2.2⟩

end Deform
end Central
end SingleWave.Physics

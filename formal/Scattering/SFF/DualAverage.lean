import SFF.SincIdentity
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)
local instance : MeasurableSpace Direction := borel Direction
local instance : BorelSpace Direction := ⟨rfl⟩
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _
variable (l : Density N →L[ℂ] ℂ) (v : ∀ τ ∈ attainable D, l τ = 0)

def pairing (l : Density N →L[ℂ] ℂ) := l.toLinearMap.comp (orbit (N:=N))
include v in
lemma pairing_bound : ∃ C : ℝ, 0 ≤ C ∧ ∀ f : TestSpace N,
    ‖pairing l f‖ ≤ C * ∫ p, ‖f p‖ ∂turns N := by
  obtain ⟨C,c,b⟩ := domination D l (fun f => v _ (has_eq D f))
  exact ⟨C,c,fun f => (b _).trans (mul_le_mul_of_nonneg_left (orbit_est f) c)⟩

open Spherical

def shiftedPlane (x : Space) : C(Direction, TestSpace N) :=
  ContinuousMap.curry (⟨fun p => beam (x-D.surface p.2,p.1.val),by
    have a := surface_c D
    exact beam_diff.continuous.comp (by fun_prop)⟩ : C(Direction × Param N,ℂ))

lemma translate_plane (x : Space) (θ : Direction) :
    shiftedPlane D x θ = beam (x,θ.val) • planeTest D θ := by
  apply ContinuousMap.ext
  intro p
  change exp (I*↑(inner ℝ (x-D.surface p) θ.val)) =
    exp (I*↑(inner ℝ x θ.val))*exp (-I*↑(inner ℝ θ.val (D.surface p)))
  rw [inner_sub_left,real_inner_comm θ.val (D.surface p),ofReal_sub,← exp_add]
  ring_nf

def integralPlane (x : Space) : TestSpace N := ∫ θ, shiftedPlane D x θ ∂ω
lemma integralPlane_val (x : Space) (p : Param N) :
    integralPlane D x p = spherical (x - D.surface p) :=
  ContinuousMap.integral_apply ((shiftedPlane D x).continuous.integrable_of_hasCompactSupport
    (μ:=ω) (isClosed_tsupport _).isCompact) p

include v in
theorem dual_average (x : Space) : pairing l (integralPlane D x) = 0 := by
  obtain ⟨_,c,b⟩ := pairing_bound D l v
  let L : TestSpace N →L[ℂ] ℂ := ⟨pairing l,norm_c _ c b⟩
  have t := (shiftedPlane D x).continuous.integrable_of_hasCompactSupport
    (μ:=ω) (isClosed_tsupport _).isCompact
  change L (∫ θ, shiftedPlane D x θ ∂ω) = 0
  rw [← L.integral_comp_comm t]
  have k (θ : Direction) : L (shiftedPlane D x θ) = 0 := by
    rw [translate_plane,map_smul,show L (planeTest D θ) = 0 from annihilator D l v θ,smul_zero]
  simp_rw [k]
  exact integral_zero _ _

end Duality
end Toroidal
end SingleWave.Physics

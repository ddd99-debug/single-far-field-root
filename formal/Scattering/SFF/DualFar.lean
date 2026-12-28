import SFF.TransferProbe
import SFF.SourceOrbit
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

lemma probe_wave (L : TestSpace N →ₗ[ℂ] ℂ) {C : ℝ} (c : 0 ≤ C)
    (b : ∀ f : TestSpace N, ‖L f‖ ≤ C * ∫ p, ‖f p‖ ∂turns N)
    (a : ∀ x ∈ D.body, probe D L x = 0) :
    ExteriorWave 1 D.body (probe D L) (fun θ => fourPi * L (planeTest D θ)) := by
  obtain ⟨α,β,fa,fb,e⟩ := represent (turns N) L b
  let z := -(1+I)*↑C
  have t := (bounded D).closure.subset (frontier_subset_closure (s:=D.body))
  have k := add t (add t (multiple D α 1) (multiple D β I)) (multiple D (turns N) z)
  have eq : (fun θ => fourPi * L (planeTest D θ)) =
      farIntegral α (monopoles D.surface 1) + farIntegral β (monopoles D.surface I) +
        farIntegral (turns N) (monopoles D.surface z) := by
    funext θ
    rw [e,Pi.add_apply,Pi.add_apply,exact_far,exact_far,exact_far]
    simp only [planeTest,ContinuousMap.coe_mk,z]
    ring
  rw [eq]
  apply extend_off D k (probe_c D L c b a)
  intro x hx
  rw [probe,dif_pos hx,e,Pi.add_apply,Pi.add_apply,exact_pot,exact_pot,exact_pot,one_mul]
  rfl

lemma annihilator (l : Density N →L[ℂ] ℂ) (v : ∀ τ ∈ attainable D, l τ = 0)
    (θ : Direction) : l (orbit (planeTest D θ)) = 0 := by
  let L := l.toLinearMap.comp (orbit (N:=N))
  obtain ⟨C,c,b⟩ := domination D l (fun f => v _ (has_eq D f))
  have a (x) (hx : x ∈ D.body) : probe D L x = 0 := by
    have hf : x ∉ frontier D.body := by rw [D.body_open.frontier_eq];exact fun h => h.2 hx
    rw [probe,dif_pos hf]
    exact v _ (probe_sources D hx hf)
  have k := probe_wave D L c (fun f => (b (orbit f)).trans
    (mul_le_mul_of_nonneg_left (orbit_est f) c)) a
  have e : EqOn (probe D L) 0 (frontier D.body) := by
    intro x hx
    rw [probe,dif_neg (not_not.mpr hx)]
    rfl
  have eq := Energy.General.same_far one_pos (bounded D) D.body_open k zero e
  have z : fourPi * L (planeTest D θ) = 0 := congrFun eq θ
  exact (mul_eq_zero.mp z).resolve_left nonzero

theorem all_angles (θ : Direction) : orbit (planeTest D θ) ∈ attainable D :=
  sufficient D _ (fun l v => annihilator D l v θ)

end Duality
end Toroidal
end SingleWave.Physics

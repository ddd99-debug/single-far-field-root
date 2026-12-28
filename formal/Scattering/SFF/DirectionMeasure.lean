import SFF.RingScattering
import SFF.GraphDevice
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex Metric MeasureTheory
namespace SingleWave.Physics
namespace Spherical
open Superposition
open Central.Deform (dir dir_con dir_val)
local instance : MeasurableSpace Direction := borel Direction
local instance : BorelSpace Direction := ⟨rfl⟩
local instance : CompactSpace Direction := by
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [show {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 by ext; simp]
  exact isCompact_sphere _ _

def base : Measure Space := volume.restrict (closedBall 0 1)
instance : IsFiniteMeasure base := ⟨by
  rw [base,Measure.restrict_apply_univ]
  exact (isCompact_closedBall _ _).measure_lt_top⟩
lemma meas : Measurable dir :=
  measurable_of_continuousOn_compl_singleton 0 fun _ hx => (dir_con hx).continuousWithinAt
def ω : Measure Direction := base.map dir
instance : IsFiniteMeasure ω := by unfold ω;infer_instance
def mass := ω.real univ
lemma mass_ne : mass ≠ 0 := by
  have p := isOpen_ball.measure_pos (volume : Measure Space)
    (show (ball (0:Space) 1).Nonempty from ⟨0,mem_ball_self one_pos⟩)
  unfold mass Measure.real
  apply ENNReal.toReal_ne_zero.mpr
  refine ⟨?_,measure_ne_top _ _⟩
  rw [ω,Measure.map_apply meas MeasurableSet.univ,preimage_univ,base,Measure.restrict_apply_univ]
  exact (p.trans_le (measure_mono ball_subset_closedBall)).ne'

def beam (p : Space × Space) := exp (I*↑(inner ℝ p.1 p.2))
def spherical := pot ω (fun θ : Direction => θ.val) beam
lemma expr (x) : spherical x = ∫ θ : Direction, beam (x,θ.val) ∂ω := rfl

lemma invariant (Q : Orthogonal) (x : Space) : spherical (Q x) = spherical x := by
  have g := Q.measurePreserving.restrict_preimage (measurableSet_closedBall
    (x:=(0:Space)) (ε:=(1:ℝ)))
  have e : Q ⁻¹' closedBall 0 1 = closedBall 0 1 := by ext;simp only [mem_preimage,mem_closedBall,dist_zero_right,Q.norm_map]
  rw [e] at g
  have u (x : Space) : spherical x = ∫ v, beam (x,(dir v).val) ∂base := by
    rw [expr,ω,integral_map meas.aemeasurable]
    unfold beam;fun_prop
  rw [u,u]
  refine (g.integral_comp Q.toHomeomorph.measurableEmbedding
    (fun v => beam (Q x,(dir v).val))).symm.trans ?_
  apply integral_congr_ae
  have a : ∀ᵐ v ∂base, v ≠ 0 := ae_restrict_of_ae (by simp [ae_iff])
  filter_upwards [a] with v hv
  have l : Q v ≠ 0 := (map_ne_zero_iff Q Q.injective).mpr hv
  simp only [beam,dir_val l,dir_val hv,Q.norm_map,real_inner_smul_right,Q.inner_map_map]

end Spherical
end SingleWave.Physics

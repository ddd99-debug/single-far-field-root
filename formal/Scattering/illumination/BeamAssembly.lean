import UniformSynthesis
import SFF.BeamGeometry
noncomputable section
open Set Filter Topology Real
open SingleWave SingleWave.RingArray
namespace Illumination

/-- Trace at radius 2ia. The second factor is the entire J₀ series at
    imaginary transverse argument, written as a function of its square. -/
theorem trace_eq {a : ℝ} (p : 0 < a) (y : Y) (x : I) :
    inside a y x = Real.exp (-2*a*cos (angle y)*x.val) *
      cylinder (a^2 * sin (angle y)^2 * (1-x.val^2)) := by
  rw [inside,beam_eq p,direction,show sin (angle y)^2 = 1-y.val^2 by
    have q := sin_sq_add_cos_sq (angle y)
    rw [direction] at q
    linarith]
  simp [inc]

variable {D : Type} [Fintype D]

lemma amplitudes_bounded (c : D → Y → ℝ) (s : Finset Y) (M : ℝ) :
    ∃ K : ℝ, ∀ z : D → ℂ, (∑ d, ‖z d‖) ≤ M → ∀ y : s, ‖amplitude c z y‖ ≤ K := by
  obtain ⟨K,k⟩ := (Set.finite_range (fun y : s => ∑ d, M*‖(c d y:ℂ)‖)).bddAbove
  refine ⟨K,?_⟩
  intro z hz y
  apply le_trans _ (k (mem_range_self y))
  apply le_trans (norm_sum_le ..)
  apply Finset.sum_le_sum
  intro d hd
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_right ((Finset.single_le_sum (f := fun d => ‖z d‖)
    (fun _ _ => norm_nonneg _) hd).trans hz) (norm_nonneg _)

def leading {s : Finset Y} {K : ℝ} (P : Plan (fun y : s => angle y) K)
    (R : ℝ) (w : s → ℂ) (y : s) : ℂ :=
  ∑ i : Fin (P.N y), rot ((1-cos (angle y))*P.r R ⟨y,i⟩ w)*Disk.coefficient (angle y)

/-- A single list of angles and fixed multiplicities works uniformly over
    all bounded complex coefficients. This is a statement about the full
    leading sum at finite radii. The interaction error is separate. -/
theorem finite_illumination {a : ℝ} (p : 0 < a) (F : D → V)
    {ε M : ℝ} (he : 0 < ε) (hm : 0 ≤ M) (d : Direction) (L : ℝ) :
    ∃ s : Finset Y, s.Nonempty ∧ ∃ c : D → Y → ℝ, ∃ K : ℝ,
    ∃ P : Plan (fun y : s => angle y) K, ∀ᶠ R : ℝ in atTop,
      ∀ z : D → ℂ, (∑ i, ‖z i‖) ≤ M →
        let w := fun y : s => amplitude c z y
        Rings d (P.union d R w) ∧
        Gap (Metric.closedBall (0 : Space) L) (closure (P.union d R w)) ∧
        ∀ x : I, ‖(∑ y : s, leading P R w y * (inside a y x:ℂ)) -
          ∑ i, z i * (F i x:ℂ)‖ < ε := by
  obtain ⟨s,ns,c,b⟩ := uniform p F he hm
  obtain ⟨K,k⟩ := amplitudes_bounded c s M
  obtain ⟨y,hy⟩ := ns
  let _ : Nonempty s := ⟨⟨y,hy⟩⟩
  obtain ⟨P⟩ := make_plan (fun y : s => valid y) K
  refine ⟨s,⟨y,hy⟩,c,K,P,?_⟩
  filter_upwards [P.geometry d L] with R hr
  intro z hz
  let w := fun y : s => amplitude c z y
  refine ⟨(hr w).1,(hr w).2,?_⟩
  intro x
  have r (y : s) : leading P R w y = amplitude c z y := P.exact_phase R y w (k z hz y)
  change ‖(∑ y : s, leading P R w y * (inside a y x:ℂ)) - _‖ < ε
  simp_rw [r]
  have v := b z hz x
  rw [← Finset.sum_attach s] at v
  exact v

end Illumination

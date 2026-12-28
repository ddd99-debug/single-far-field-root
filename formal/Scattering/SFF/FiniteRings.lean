import SFF.RingGeometry
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray

def group (d : Direction) (β h : ℝ) {N : ℕ} (r : Fin N → ℝ) :=
  ⋃ i, donut d (r i) β h

/-- A fixed finite family at one angle and tube radius. The complex number c
    is the disk coefficient. The equality concerns the leading phases only. -/
theorem finite_rings (d : Direction) {β : ℝ} (hb : β ∈ Ioo 0 π)
    {h k : ℝ} (p : 0 < h) (kp : 0 < k) {c : ℂ} (hc : c ≠ 0) (B L : ℝ) :
    ∃ N : ℕ, 0 < N ∧ ∃ r : Fin N → ℂ → ℝ,
      (∀ i, Continuous (r i)) ∧
      (∀ z : ℂ, let C := group d β h (fun i => r i z)
        Rings d C ∧ Bornology.IsBounded C ∧
          Gap (Metric.closedBall (0 : Space) L) (closure C)) ∧
      ∀ z : ℂ, ‖z‖ ≤ B → ∑ i, rot ((k*(1-cos β))*r i z)*c = z := by
  have t := sin_pos_of_pos_of_lt_pi hb.1 hb.2
  have w : 0 < k*(1-cos β) := by
    have l := Real.cos_lt_cos_of_nonneg_of_le_pi le_rfl hb.2.le hb.1
    rw [Real.cos_zero] at l
    exact mul_pos kp (sub_pos.mpr l)
  let D := max (max (h/sin β) (2*h)) (L+h+1)
  obtain ⟨N,hN,r,hr,b,g,ph⟩ := phases_to_radii w hc B D
  refine ⟨N,hN,r,hr,?_,ph⟩
  intro z
  have a (i : Fin N) : h/sin β < r i z :=
    lt_of_le_of_lt ((le_max_left ..).trans (le_max_left ..)) (b i z)
  have q (i : Fin N) : 0 < r i z := lt_trans (div_pos p t) (a i)
  have s (i j : Fin N) (l : i < j) : r i z + 2*h < r j z := by
    have u : 2*h ≤ D := (le_max_right ..).trans (le_max_left ..)
    linarith [g i j l z z]
  refine ⟨⟨N,hN,fun i => r i z*sin β,fun _ => h,fun i => -(r i z*cos β),
    fun i => ⟨p,(div_lt_iff₀ t).mp (a i)⟩,rfl,?_⟩,bounded d p β q,1,one_pos,?_⟩
  · intro i j e
    rcases lt_or_gt_of_ne e with l|l
    · exact distinct p (q i) (s i j l) d
    · exact (distinct p (q j) (s j i l) d).symm
  · intro x hx y hy
    rw [group,closure_iUnion_of_finite] at hy
    obtain ⟨i,hi⟩ := mem_iUnion.mp hy
    have l : L+h+1 ≤ D := le_max_right ..
    rw [Metric.mem_closedBall,dist_zero_right] at hx
    linarith [b i z,(abs_le.mp (within p (q i) hi)).1,norm_sub_norm_le y x,norm_sub_rev y x]

end SingleWave.RingArray

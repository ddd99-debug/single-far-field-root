import SFF.WeightEnergy
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

variable {R u m : ℝ} {v : Seq}
def cost (v : Seq) (m : ℝ) (n : ℕ) := 4*v n^2+4*(2000*wt 70 n*m)^2

lemma cost_sum (p : 1 ≤ R) (s : Hilbert R v) (m : ℝ) :
    Summable (fun i => sqWeight R i * cost v m i) :=
  (add_energy s (wt_energy p) 4 (4*(2000*m)^2)).congr (fun n => by unfold cost;ring)

theorem weighted_inverse (h : u ∈ parameter) (p : 1 ≤ R)
    (b : ∀ i, |v i| ≤ m) (s : Hilbert R (shiftedRow u v)) : Hilbert R v := by
  let f (n : ℕ) := if n < 35 then v n^2 else cost (shiftedRow u v) m n
  have hf : Summable (fun i => sqWeight R i*f i) :=
    has_energy_of_tail (cost_sum p s m) (fun i hi => if_neg hi.not_gt)
  have nn (n : ℕ) : 0 ≤ f n := by unfold f cost; split <;> positivity
  refine (remove_cutoff (weight_mild p) nn hf b ?_).1
  intro n
  unfold f
  split
  · exact le_add_of_nonneg_right (by positivity)
  · exact quadratic_cost (by rw [abs_sub_comm];exact forward (small_u h) (by omega) b)

theorem weighted_direct (h : u ∈ parameter) (p : 1 < R)
    (s : Hilbert R v) : Hilbert R (shiftedRow u v) := by
  obtain ⟨m,b⟩ := s.bdd p
  have nn := weight_mild p.le
  have e := peak_sum nn (v := v) s
  have y := (cost_sum p.le s m).add (e.mul_left 0.01)
  unfold Hilbert
  rw [←summable_nat_add_iff 35] at y ⊢
  apply y.of_nonneg_of_le (fun _ => mul_nonneg (nn.nn _) (sq_nonneg _))
  intro n
  change _ ≤ sqWeight R (n+35)*_ + 0.01*(sqWeight R (n+35)*_)
  rw [mul_left_comm (0.01:ℝ),←mul_add]
  exact mul_le_mul_of_nonneg_left (quadratic_cost (forward (small_u h) (by omega) b)) (nn.nn _)

end SingleWave.Seed

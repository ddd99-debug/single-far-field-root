import SFF.ReducedDerivative
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric
variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
  (W : Submodule ℂ E) (K : E →L[ℂ] E)
  (k : IsCompactOperator K) (h : ∀ x, x - K x ∈ W)

variable [CompleteSpace E]
include k h
theorem decomposition :
    ∃ F : Submodule ℂ E, FiniteDimensional ℂ F ∧ F ≤ W ∧
    ∀ x ∈ W, ∃ y : E, ‖y‖ ≤ 2 * ‖x‖ ∧ x - (y - K y) ∈ F := by
  classical
  obtain ⟨F,ff,fw,d⟩ := net W K k h
  let V := W.topologicalClosure
  choose f hf b using d
  let g (x : E) := if t : x ∈ V then K x - f x t else 0
  have a (x) (hx : x ∈ V) : g x ∈ V ∧ ‖g x‖ ≤ 1/2 * ‖x‖ ∧ K x - g x ∈ F := by
    have e : K x ∈ V := by simpa using V.sub_mem hx (W.le_topologicalClosure (h x))
    have s := hf x hx
    rw [show g x = K x - f x hx from dif_pos hx]
    exact ⟨V.sub_mem e (W.le_topologicalClosure (fw s)),b x hx,by simpa using s⟩
  refine ⟨F,ff,fw,?_⟩
  intro x hw
  have hx := W.le_topologicalClosure hw
  let r (n : ℕ) := g^[n] x
  have step (n) : r (n+1) = g (r n) := Function.iterate_succ_apply' _ _ _
  have mem (n) : r n ∈ V := by
    induction n with
    | zero => exact hx
    | succ n ih => rw [step];exact (a _ ih).1
  have p (n) : ‖r n‖ ≤ (1/2)^n * ‖x‖ := by
    induction n with
    | zero => simp [r]
    | succ n ih =>
      rw [step,pow_succ',mul_assoc]
      exact (a _ (mem n)).2.1.trans (mul_le_mul_of_nonneg_left ih (by norm_num))
  have s : Summable r := ((summable_geometric_of_lt_one
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).mul_right ‖x‖).of_norm_bounded p
  have sr : Summable (fun n => ‖r n‖) := Summable.of_nonneg_of_le
    (fun _ => norm_nonneg _) p
    ((summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).mul_right ‖x‖)
  have l := (s.hasSum.tendsto_sum_nat)
  have y := (K.continuous.continuousAt.tendsto.comp l).sub
    (l.sub (tendsto_const_nhds (x:=x)) |>.add s.tendsto_atTop_zero)
  have t : K (∑' n, r n) - ((∑' n, r n) - x + 0) ∈ F := by
    refine F.closed_of_finiteDimensional.mem_of_tendsto y (.of_forall fun n => ?_)
    change K (∑ i ∈ Finset.range n, r i) - ((∑ i ∈ Finset.range n, r i) - x + r n) ∈ F
    rw [map_sum,show (∑ i ∈ Finset.range n, r i) - x + r n =
        ∑ i ∈ Finset.range n, r (i+1) by
          apply add_right_cancel (b:=r 0)
          rw [← Finset.sum_range_succ' r,Finset.sum_range_succ,show r 0 = x from rfl];abel,
      ← Finset.sum_sub_distrib]
    exact F.sum_mem fun i _ => by rw [step];exact (a _ (mem i)).2.2
  refine ⟨∑' n, r n,?_,?_⟩
  · calc
      _ ≤ ∑' n : ℕ, (1/2:ℝ)^n * ‖x‖ :=
        (norm_tsum_le_tsum_norm sr).trans (sr.tsum_le_tsum p
          ((summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).mul_right ‖x‖))
      _ = _ := by
        rw [tsum_mul_right,tsum_geometric_of_lt_one (by norm_num) (by norm_num)];norm_num
  convert! t using 1
  abel

end Duality
end Toroidal
end SingleWave.Physics

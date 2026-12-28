import SFF.CutEstimate
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Module Metric ArrayData Singular Disk

variable {N : ℕ} (D : ArrayData N)
def volume (σ : Density N) := ∑ i, wt (σ i)
lemma volume_pos (σ : Density N) : 0 ≤ volume σ := Finset.sum_nonneg fun _ _ => wt_pos _

lemma cross_est (B : C(Turn × Pair,ℂ)) (f : Meridian) :
    ‖integralOp B f‖ ≤ ‖B‖ * wt f := by
  refine (ContinuousMap.norm_le _ (mul_nonneg (norm_nonneg _) (wt_pos f))).mpr fun a => ?_
  rw [integralOp_apply,wt,← integral_const_mul]
  refine (norm_integral_le_integral_norm _).trans (integral_mono
    (kernel_int (B.curry a) f).norm ((wt_int f).const_mul _) ?_)
  intro q
  dsimp only
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_right (B.norm_coe_le_norm (a,q)) (norm_nonneg _)

lemma block_split (i j : Fin N) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ f : Meridian, ∃ g : Meridian,
      (i ≠ j → g = 0) ∧ ‖g‖ ≤ 1/4*‖f‖ ∧ wt g ≤ 1/4*wt f ∧ ‖D.block i j f - g‖ ≤ B*wt f := by
  by_cases h : i = j
  · subst i
    obtain ⟨B,p,f⟩ := split_self (D.self_weak j)
    refine ⟨B,p,fun x => ?_⟩
    obtain ⟨g,u,v,e⟩ := f x
    rw [block,dif_pos rfl]
    exact ⟨g,fun t => False.elim (t rfl),u,v,e⟩
  rw [block,dif_neg h]
  refine ⟨_,norm_nonneg (D.crossKernel h),fun x => ⟨0,fun _ => rfl,by simp,?_,?_⟩⟩
  · simpa [wt] using mul_nonneg (by norm_num : (0:ℝ) ≤ 1/4) (wt_pos x)
  rw [sub_zero]
  exact cross_est _ _

theorem split_matrix :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ f : Density N, ∃ g : Density N,
      ‖g‖ ≤ 1/4*‖f‖ ∧ volume g ≤ 1/4*volume f ∧ ‖D.boundaryOp f - g‖ ≤ B*volume f := by
  choose C c ex using block_split D
  obtain ⟨M,h⟩ := (finite_range (fun p : Fin N × Fin N => C p.1 p.2)).bddAbove
  let B := max M 0
  have p : 0 ≤ B := le_max_right .. 
  refine ⟨B,p,fun f => ?_⟩
  choose g k a b e using (fun i j => ex i j (f i))
  refine ⟨fun j => g j j,(pi_norm_le_iff_of_nonneg (by positivity)).mpr
    (fun j => (a j j).trans (mul_le_mul_of_nonneg_left (norm_le_pi_norm f j) (by norm_num))),
    ?_,(pi_norm_le_iff_of_nonneg (mul_nonneg p (volume_pos _))).mpr (fun j => ?_)⟩
  · unfold volume;rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun j _ => b j j
  · change ‖(∑ i, D.column i j) f - g j j‖ ≤ _
    have eq : ∑ i, g i j = g j j := Finset.sum_eq_single_of_mem j (Finset.mem_univ _)
      (fun i _ hij => k i j hij)
    rw [sum_apply,← eq,← Finset.sum_sub_distrib,volume,Finset.mul_sum]
    refine (norm_sum_le ..).trans (Finset.sum_le_sum fun i _ => (e i j).trans ?_)
    exact mul_le_mul_of_nonneg_right (le_max_of_le_left (h (mem_range_self (i,j)))) (wt_pos _)

end Duality
end Toroidal
end SingleWave.Physics

import SFF.CutSurface
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {W : Pair → Pair → ℂ} (w : Weak W) {C : ℝ}
    (c : 0 ≤ C) (b : ∀ p q, ‖W p q‖ ≤ C * major p q)

include b
lemma near_est (n : ℕ) (f : Meridian) (p : Pair) :
    ‖(thin_weak w n).operator f p.1‖ ≤ C * ∫ q, mix n f p q ∂ν := by
  rcases p with ⟨a,u⟩
  rw [Weak.op_value,show (∫ q, mix n f (a,u) q ∂ν) = _ from folded n f a u,← integral_const_mul]
  refine (norm_integral_le_integral_norm _).trans (integral_mono
    ((thin_weak w n).paired _ f).norm ((mix_row n f (a,0)).const_mul _) ?_)
  intro q
  dsimp only
  rw [norm_mul,← mul_assoc]
  exact mul_le_mul_of_nonneg_right (thin_bound b n _ _) (norm_nonneg _)

include c
lemma upper_est (n : ℕ) (f : Meridian) :
    ‖(thin_weak w n).operator f‖ ≤ C*mass n * ‖f‖ := by
  rw [mul_assoc]
  exact (ContinuousMap.norm_le _ (mul_nonneg c (mul_nonneg (mass_pos _) (norm_nonneg _)))).mpr
    fun a => (near_est w b n f (a,0)).trans (mul_le_mul_of_nonneg_left (mix_sup n f _) c)

omit c in
lemma lower_est (n : ℕ) (f : Meridian) :
    wt ((thin_weak w n).operator f) ≤ C*mass n * wt f := by
  rw [mul_assoc,← mix_total,← integral_const_mul]
  exact integral_mono (wt_int _) ((mix_int n f).integral_prod_left.const_mul C)
    (near_est w b n f)

lemma regular_est (n : ℕ) (f : Meridian) :
    ‖w.operator f - (thin_weak w n).operator f‖ ≤ C*n * wt f := by
  refine (ContinuousMap.norm_le _ (mul_nonneg (by positivity) (wt_pos f))).mpr fun a => ?_
  rw [ContinuousMap.sub_apply,Weak.op_value,Weak.op_value,
    ← integral_sub (w.paired _ f) ((thin_weak w n).paired _ f),wt,← integral_const_mul]
  refine (norm_integral_le_integral_norm _).trans (integral_mono
    ((w.paired (a,0) f).sub ((thin_weak w n).paired (a,0) f)).norm ((wt_int f).const_mul _) ?_)
  intro q
  dsimp only
  rw [← sub_mul,norm_mul]
  exact mul_le_mul_of_nonneg_right (far_bound c b n ..) (norm_nonneg _)

omit c b in
lemma split_self (w : Weak W) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ f : Meridian, ∃ g : Meridian,
      ‖g‖ ≤ 1/4*‖f‖ ∧ wt g ≤ 1/4*wt f ∧ ‖w.operator f - g‖ ≤ B*wt f := by
  obtain ⟨C,c,b⟩ := w.bound
  obtain ⟨n,hn⟩ := ((mass_vanish.const_mul C).eventually (gt_mem_nhds
    (show C*0 < 1/4 by norm_num))).exists
  exact ⟨C*n,by positivity,fun f => ⟨_,
    (upper_est w c b n f).trans (mul_le_mul_of_nonneg_right hn.le (norm_nonneg _)),
    (lower_est w b n f).trans (mul_le_mul_of_nonneg_right hn.le (wt_pos _)),
    regular_est w c b n f⟩⟩

end Duality
end Toroidal
end SingleWave.Physics

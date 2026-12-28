import SFF.NormalGain
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
namespace Singular

lemma ric0 (r : ℝ) : ‖ric 0 r‖ = 1 := by
  rw [ric_wave,blade,norm_mul,mul_comm I,norm_exp_ofReal_mul_I,norm_neg,norm_I,one_mul]
lemma ric1 {r : ℝ} (p : 0 < r) : ‖ric 1 r‖ ≤ 1 + r⁻¹ := by
  rw [ric_wave,blade,norm_mul,mul_comm I,norm_exp_ofReal_mul_I,one_mul]
  exact (norm_sub_le ..).trans (by simp [abs_of_pos p])

lemma combined_bound {x y v : Space} (h : x ≠ y) (nv : ‖v‖ = 1) {c : ℝ}
    (g : |inner ℝ v (x-y)| ≤ c*R y x^2) :
    ‖combined y v x‖ ≤ ‖fourPi⁻¹‖*(2+c)*(R y x)⁻¹ := by
  have p := rn h
  have j : |inner ℝ v (x-y)| ≤ R y x := by
    simpa [R,nv] using abs_real_inner_le_norm v (x-y)
  have m : ‖multipole y 1 (axial y v) x‖ ≤ (1+c)*(R y x)⁻¹ := by
    simp only [multipole,Pi.mul_apply,axial,lift,Function.comp_apply,radialMode,norm_mul,
      norm_div,norm_pow,norm_real,Real.norm_eq_abs,abs_of_pos p]
    refine (mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right (ric1 p)
      (by positivity)) (abs_nonneg _)).trans ?_
    field_simp
    norm_num
    nlinarith [mul_le_mul_of_nonneg_right j p.le]
  have l : ‖multipole y 0 unitMode x‖ = (R y x)⁻¹ := by
    simp [multipole,lift,unitMode,radialMode,ric0,abs_of_pos p]
  rw [combined,Pi.add_apply]
  apply (norm_add_le ..).trans
  rw [Pi.smul_apply,Pi.smul_apply,norm_smul,norm_smul,norm_div,norm_I,one_div,
    ← norm_inv,l]
  linarith only [mul_le_mul_of_nonneg_left m (norm_nonneg fourPi⁻¹)]

variable {M h : ℝ} (hp : 0 < h) (mr : h < M)

def surfaceKernel (M h z : ℝ) (p q : Pair) :=
  (area M h q:ℂ) * combined (point M h z q) (normal q) (point M h z p)

include hp mr in
theorem self_bound (z : ℝ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ p q : Pair, ‖surfaceKernel M h z p q‖ ≤ C * major p q := by
  have mp := reach_pos hp mr
  let c := (2*reach M h)⁻¹
  have cp : 0 < c := by unfold c;positivity
  obtain ⟨B,b⟩ := isCompact_univ.exists_bound_of_continuousOn (area_c M h).continuousOn
  refine ⟨max 0 B * (‖fourPi⁻¹‖*(2+c)) * (4*reach M h)⁻¹,by positivity,fun p q => ?_⟩
  by_cases pq : p = q
  · subst q
    simp [surfaceKernel,major,combined,multipole,axial,lift,radialMode,R]
  have g := normal_gain hp mr z p q
  have t := combined_bound ((point_injective hp mr z).ne pq) (norm_normal q)
    ((le_inv_mul_iff₀ (by positivity : 0 < 2*reach M h)).mpr g)
  rw [surfaceKernel,norm_mul,norm_real,major,dist_comm q p]
  have k := lower hp mr z p q
  have i := one_div_le_one_div_of_le
    (mul_pos (show 0 < 4*reach M h by positivity) (dist_pos.mpr pq)) k
  simp only [one_div] at i
  rw [mul_inv] at i
  have := rn ((point_injective hp mr z).ne pq)
  apply (mul_le_mul_of_nonneg_left t (norm_nonneg (area M h q))).trans
  change ‖area M h q‖ * (‖fourPi⁻¹‖ * (2+c) * _) ≤ _
  rw [mul_assoc (max 0 B * _),mul_assoc (max 0 B)]
  exact mul_le_mul (le_max_of_le_right (b q (mem_univ q)))
    (mul_le_mul_of_nonneg_left i (by positivity)) (by positivity) (by positivity)

end Singular
end Toroidal
end SingleWave.Physics

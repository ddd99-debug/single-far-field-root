import SFF.ContinuationField
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

/-- Dimensionless coordinates v_i = a_i L^i. The factor four is the
    imaginary radius 4L used inside the larger ball of radius 6L. -/
def Envelope (M : ℝ) (v : Modes) : Prop :=
  ∀ i : ℕ, ‖v i‖ * 4^i ≤ (2*i+1:ℝ)*M

namespace Envelope
def budget (M : ℝ) (i : ℕ) := (2*i+1:ℝ)*(1/2:ℝ)^i*M

lemma total (M : ℝ) : HasSum (budget M) (6*M) := by
  have a := hasSum_coe_mul_geometric_of_norm_lt_one (r := (1/2:ℝ)) (by norm_num)
  have b := hasSum_geometric_of_lt_one (r := (1/2:ℝ)) (by norm_num) (by norm_num)
  have h := ((a.mul_left 2).add b).mul_right M
  norm_num at h
  exact h.congr_fun (fun i => by unfold budget;ring)

variable {x y : Modes} {M N : ℝ}

theorem add (a : Envelope M x) (b : Envelope N y) : Envelope (M+N) (x+y) := by
  intro i
  rw [lp.coeFn_add,Pi.add_apply,mul_add]
  apply le_trans (mul_le_mul_of_nonneg_right (norm_add_le ..) (by positivity))
  rw [add_mul]
  exact add_le_add (a i) (b i)

theorem bound (a : Envelope M x) (i : ℕ) : 2^i * ‖x i‖ ≤ budget M i := by
  have h := mul_le_mul_of_nonneg_right (a i) (by positivity : 0 ≤ (1/2:ℝ)^i)
  rw [mul_assoc,←mul_pow,show (4:ℝ)*(1/2)=2 by norm_num] at h
  unfold budget
  linarith

theorem small (a : Envelope M x) : ‖x‖ ≤ 6*M := by
  rw [norm_one,←(total M).tsum_eq]
  exact (mode_sum x).tsum_le_tsum (fun i => (le_mul_of_one_le_left (norm_nonneg _)
    (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2))).trans (a.bound i)) (total M).summable

theorem wide (a : Envelope M x) : Wide (6*M) x := by
  let f : ℕ → ℂ := fun i => (2^i:ℝ) • x i
  have le (i) : ‖f i‖ ≤ budget M i := by
    simpa [f,norm_smul,Real.norm_eq_abs,abs_of_nonneg (by positivity : 0 ≤ (2:ℝ)^i)]
      using a.bound i
  have m : Memℓp f 1 := by
    apply (memℓp_gen_iff (p := 1) (by simp)).mpr
    simpa using (total M).summable.of_nonneg_of_le (fun i => norm_nonneg (f i)) le
  let u : Modes := ⟨f,m⟩
  refine ⟨u,?_,?_⟩
  · rw [norm_one,←(total M).tsum_eq]
    exact (mode_sum u).tsum_le_tsum le (total M).summable
  intro i
  change x i = (1/2:ℝ)^i • ((2:ℝ)^i • x i)
  rw [smul_smul,←mul_pow,show (1/2:ℝ)*2 = 1 by norm_num,one_pow,one_smul]

/-- Uniform decay promotes scalar continuity to norm continuity on an
    arbitrary parameter set, with no compactness of the parameter ball. -/
theorem continuous {P : Type} [TopologicalSpace P] {A : Set P} {T : P → Modes}
    (a : ∀ p ∈ A, Envelope M (T p)) (h : ∀ i, ContinuousOn (fun p => T p i) A) :
    ContinuousOn T A := by
  intro p hp
  apply tendsto_iff_norm_sub_tendsto_zero.mpr
  let b := budget M
  have le (r) (hr : r ∈ A) (i : ℕ) : ‖T r i‖ ≤ b i :=
    (le_mul_of_one_le_left (norm_nonneg _) (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2))).trans
      ((a r hr).bound i)
  have t : Tendsto (fun r => ∑' i, ‖T r i - T p i‖) (𝓝[A] p) (𝓝 (∑' _ : ℕ, (0:ℝ))) := by
    apply tendsto_tsum_of_dominated_convergence (f := fun r i => ‖T r i - T p i‖)
      (g := fun _ => 0) ((total M).summable.add (total M).summable)
    · intro i
      have hc : Tendsto (fun r => T r i) (𝓝[A] p) (𝓝 (T p i)) := h i p hp
      simpa using (hc.sub (tendsto_const_nhds (x := T p i))).norm
    · filter_upwards [self_mem_nhdsWithin] with r hr
      intro i
      rw [norm_norm]
      exact (norm_sub_le _ _).trans (add_le_add (le r hr i) (le p hp i))
  simpa only [norm_one,lp.coeFn_sub,Pi.sub_apply,tsum_zero] using t

end Envelope
end SingleWave

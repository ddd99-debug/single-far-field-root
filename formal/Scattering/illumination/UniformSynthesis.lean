import BeamDensity
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
noncomputable section
open Set Filter Topology
namespace Illumination

def angle (y : Y) := Real.arccos (-y.val)
lemma valid (y : Y) : angle y ∈ Ioo 0 Real.pi := by
  have a := y.property
  exact ⟨Real.arccos_pos.mpr (by linarith [a.1]),
    Real.arccos_lt_pi.mpr (by linarith [a.2])⟩

lemma direction (y : Y) : Real.cos (angle y) = -y.val :=
  Real.cos_arccos (by linarith [y.property.2]) (by linarith [y.property.1])

variable {D : Type} [Fintype D] {a : ℝ} (p : 0 < a)
include p

lemma common (F : D → V) {δ : ℝ} (hd : 0 < δ) :
    ∃ s : Finset Y, s.Nonempty ∧ ∃ c : D → Y → ℝ, ∀ d x,
      |(∑ y ∈ s, c d y * inside a y x) - F d x| < δ := by
  classical
  choose t b w using fun d => synthesis p (F d) hd
  let y₀ : Y := ⟨0,by norm_num [Y]⟩
  let s := insert y₀ (Finset.univ.biUnion t)
  refine ⟨s,⟨y₀,Finset.mem_insert_self ..⟩,
    fun d y => if y ∈ t d then b d y else 0,?_⟩
  intro d x
  have h : t d ⊆ s := fun y hy => Finset.mem_insert_of_mem
    (Finset.mem_biUnion.mpr ⟨d,Finset.mem_univ d,hy⟩)
  have g := ((ContinuousMap.norm_lt_iff _ hd).mp (w d)) x
  rw [Finset.sum_subset h (f := fun y =>
    (if y ∈ t d then b d y else 0) * inside a y x) (by intro y _ hy; simp [hy]) |>.symm]
  simp only [ContinuousMap.sub_apply,ContinuousMap.sum_apply,
    ContinuousMap.smul_apply,smul_eq_mul,Real.norm_eq_abs] at g
  simpa [Finset.sum_ite_mem] using g

def amplitude (c : D → Y → ℝ) (z : D → ℂ) (y : Y) := ∑ d, z d * (c d y:ℂ)

omit p in
lemma stable (c : D → Y → ℝ) (y : Y) : Continuous (fun z => amplitude c z y) := by
  unfold amplitude
  fun_prop

theorem uniform (F : D → V) {ε M : ℝ} (he : 0 < ε) (hm : 0 ≤ M) :
    ∃ s : Finset Y, s.Nonempty ∧ ∃ c : D → Y → ℝ, ∀ z : D → ℂ,
      (∑ d, ‖z d‖) ≤ M → ∀ x : I,
        ‖(∑ y ∈ s, amplitude c z y * (inside a y x:ℂ)) - ∑ d, z d * (F d x:ℂ)‖ < ε := by
  let δ := ε/(M+1)
  have hd : 0 < δ := by unfold δ; positivity
  obtain ⟨s,ne,c,k⟩ := common p F hd
  refine ⟨s,ne,c,?_⟩
  intro z hz x
  have line (d : D) :
      ‖(∑ y ∈ s, z d * (c d y:ℂ) * (inside a y x:ℂ)) - z d * (F d x:ℂ)‖ ≤ ‖z d‖*δ := by
    simp_rw [mul_assoc,←Finset.mul_sum,←mul_sub,←Complex.ofReal_mul,←Complex.ofReal_sum,
      ←Complex.ofReal_sub]
    rw [norm_mul,Complex.norm_real,Real.norm_eq_abs]
    exact mul_le_mul_of_nonneg_left (k d x).le (norm_nonneg _)
  simp_rw [amplitude,Finset.sum_mul]
  rw [Finset.sum_comm,←Finset.sum_sub_distrib]
  apply lt_of_le_of_lt ((norm_sum_le ..).trans (Finset.sum_le_sum (fun d _ => line d)))
  rw [← Finset.sum_mul]
  have m : (M+1)*δ = ε := mul_div_cancel₀ _ (by positivity)
  exact (mul_lt_mul_of_pos_right (by linarith : (∑ d, ‖z d‖) < M+1) hd).trans_eq m

end Illumination

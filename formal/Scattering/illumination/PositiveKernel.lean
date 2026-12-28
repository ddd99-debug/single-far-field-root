import Illumination
import Mathlib.Topology.Order.ProjIcc
noncomputable section
open Set Filter Topology
namespace Illumination

abbrev Y := Ioo (-1:ℝ) 1
def inc (y : Y) : I := ⟨y.val,Ioo_subset_Icc_self y.property⟩
def inside (a : ℝ) (y : Y) := beam a (inc y)

lemma end_values (g : V) (h : ∀ y : Y, g (inc y) = 0) : g = 0 := by
  have k : (-1:ℝ) ≤ 1 := by norm_num
  have c : Continuous (IccExtend k g) := continuous_IccExtend_iff.mpr g.continuous
  have e : EqOn (IccExtend k g) (fun _ => 0) (Ioo (-1:ℝ) 1) := by
    intro x hx
    rw [IccExtend_of_mem k g (Ioo_subset_Icc_self hx)]
    exact h ⟨x,hx⟩
  have j := e.closure c continuous_const
  rw [closure_Ioo (by norm_num : (-1:ℝ) ≠ 1)] at j
  ext x
  have v := j x.property
  rw [IccExtend_of_mem _ _ x.property] at v
  exact v

variable {a : ℝ} (p : 0 < a) (T : V →L[ℝ] ℝ)
include p

lemma dual_major : Summable (fun i => (weight a i * T (feature i)) • feature i) := by
  apply ((summable_weight p).mul_right ‖T‖).of_norm_bounded
  intro i
  have b := ((feature i).norm_le zero_le_one).mpr (control i)
  have m := (T.le_opNorm (feature i)).trans (mul_le_of_le_one_right (norm_nonneg _) b)
  rw [norm_smul,norm_mul,Real.norm_eq_abs (weight _ _),abs_of_pos (positive p _)]
  exact (mul_le_of_le_one_right (mul_nonneg (positive p _).le (norm_nonneg _)) b).trans
    (mul_le_mul_of_nonneg_left m (positive p _).le)

lemma energy (z : ∀ y, T (inside a y) = 0) :
    HasSum (fun i => weight a i * (T (feature i))^2) 0 := by
  have s := dual_major p T
  have g : (∑' i, (weight a i * T (feature i)) • feature i : V) = 0 := by
    apply end_values
    intro y
    rw [← ContinuousMap.tsum_apply s,← z y,inside,beam,T.map_tsum (major p (inc y))]
    apply tsum_congr
    intro i
    rw [ContinuousMap.smul_apply,map_smul,smul_eq_mul,smul_eq_mul]
    ring
  have q := s.hasSum.mapL T
  rw [g,map_zero] at q
  apply q.congr_fun
  intro i
  simp only [map_smul,smul_eq_mul]
  ring

theorem vanish (z : ∀ y, T (inside a y) = 0) (i : Index) : T (feature i) = 0 := by
  have e := energy p T z
  have l := e.summable.le_tsum i (fun j _ => mul_nonneg (positive p j).le (sq_nonneg _))
  rw [e.tsum_eq] at l
  exact sq_eq_zero_iff.mp (le_antisymm
    (nonpos_of_mul_nonpos_right l (positive p i)) (sq_nonneg _))

end Illumination

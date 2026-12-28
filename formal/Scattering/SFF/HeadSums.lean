import SFF.HeadDenominator
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

open Finset
abbrev Square := Fin 32 → Fin 32 → ℝ

def asLinear (P : Square) : Head →ₗ[ℝ] Head where
  toFun z := fun i => ∑ j, P i j * z j
  map_add' x y := by
    funext i
    simp [mul_add,sum_add_distrib]
  map_smul' r x := by
    funext i
    simp [mul_sum,mul_left_comm]

def asCore (P : Square) : Core := ⟨asLinear P,(asLinear P).continuous_of_finiteDimensional⟩

def entry (u : ℝ) (j : Fin 32) (k : Fin 41) := upper u (Pi.single k 1) j

def residualEntry (u : ℝ) (P : Square) (i : Fin 32) (k : Fin 41) :=
  (if i.val = k.val then 1 else 0) - ∑ j, P i j * entry u j k

lemma row_sum {n : ℕ} (a b : Fin n → ℝ) :
    |∑ i, a i * b i| ≤ (∑ i, |a i|) * ‖b‖ := by
  rw [sum_mul]
  apply (abs_sum_le_sum_abs ..).trans
  apply sum_le_sum
  intro i _
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (norm_le_pi_norm b i) (abs_nonneg _)

lemma row_on_single (u : ℝ) (P : Square) (i : Fin 32) (k : Fin 41) :
    (Pi.single k (1:ℝ) : Window) ⟨i.val,by omega⟩ - asCore P (upper u (Pi.single k 1)) i =
    residualEntry u P i k := by
  unfold residualEntry
  congr 1
  rw [Pi.single_apply]
  simp [Fin.ext_iff,eq_comm]

lemma residual_eval (u : ℝ) (P : Square) (i : Fin 32) (z : Window) :
    z ⟨i.val,by omega⟩ - asCore P (upper u z) i =
    ∑ k, residualEntry u P i k * z k := by
  let L : Window →ₗ[ℝ] ℝ := LinearMap.proj ⟨i.val,by omega⟩ -
    (LinearMap.proj i).comp ((asLinear P).comp (topLinear u))
  have hz : z = ∑ k : Fin 41, z k • (Pi.single k (1:ℝ) : Window) := by
    ext k
    simp [Finset.sum_apply,Pi.single_apply]
  change L z = _
  conv => lhs;rw [hz,map_sum]
  apply sum_congr rfl
  intro k _
  rw [map_smul,smul_eq_mul,mul_comm,←row_on_single]
  rfl

/-- A purely finite test, with no input about a Banach-space norm. -/
structure RowSums (u : ℝ) (P : Square) : Prop where
  size : ∀ i, ∑ j, |P i j| ≤ 5623 / 1000
  error : ∀ i, ∑ j, |residualEntry u P i j| ≤ 288140/1000000

def RowSums.test {P : Square} {u : ℝ} (h : RowSums u P) : HeadTest u where
  R := asCore P
  nz := fun i => by rw [divisor,if_pos i.isLt];exact unshifted i.val
  size := by
    apply ContinuousLinearMap.opNorm_le_bound _ (by norm_num)
    intro z
    rw [pi_norm_le_iff_of_nonneg (by positivity)]
    intro i
    exact (row_sum (P i) z).trans (mul_le_mul_of_nonneg_right (h.size i) (norm_nonneg _))
  error := by
    intro z i
    rw [residual_eval]
    exact (row_sum _ _).trans (mul_le_mul_of_nonneg_right (h.error i) (norm_nonneg _))

def RowSums.columns {P : Square} {u : ℝ} (h : RowSums u P) (hu : |u| ≤ 1/10) :
    Columns u := h.test.columns hu

theorem full_inverse {P : Square} {u : ℝ} (h : RowSums u P) (hu : |u| ≤ 1/10) :
    IsUnit (actual hu) ∧ ‖Ring.inverse (actual hu)‖ ≤ 79/10 :=
  inverse_from_head h.test hu

end SingleWave.Seed

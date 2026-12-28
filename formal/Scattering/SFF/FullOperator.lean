import SFF.BlockRows
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

/-- Pack a head and a bounded tail without changing any row index. -/
def pack (v : Seq) (c : ℝ) (h : ∀ i, 32 ≤ i → |v i| ≤ c) : Rows :=
  (fun i => v i.val,⟨fun i => v (i+32),memℓp_infty_iff.mpr ⟨c,by
    rintro y ⟨i,rfl⟩
    exact h _ (by omega)⟩⟩)

lemma pack_read (v c h) (n) : readRow (pack v c h) n = v n := by
  unfold readRow
  split
  · rfl
  · change v (n-32+32) = _
    rw [Nat.sub_add_cancel (by omega)]

variable {u : ℝ} (hu : |u| ≤ 1/10)

def actualL (hu : |u| ≤ 1/10) : Rows →ₗ[ℝ] Rows where
  toFun v := pack (row u v) (1.04*‖v‖) (row_large hu v)
  map_add' v w := by
    apply readRow_injective
    funext i
    rw [show ∀ x y : Rows, readRow (x+y) = mix 1 1 (readRow x) (readRow y) by
      intro x y;simpa using read_mix 1 1 x y]
    simp only [mix,pack_read]
    simpa using row_mix u 1 1 v w i
  map_smul' c v := by
    apply readRow_injective
    funext i
    simp only [RingHom.id_apply,pack_read]
    have e (x : Rows) : readRow (c • x) = mix c 0 (readRow x) (readRow x) := by
      simpa using read_mix c 0 x x
    rw [e]
    simp only [mix,pack_read]
    simpa using row_mix u c 0 v v i

lemma actual_top (hu : |u| ≤ 1/10) (v) : (actualL hu v).1 = upper u (first v) := by
  funext i
  rw [upper_eq]
  rfl

def actual (hu : |u| ≤ 1/10) : Operator :=
  (actualL hu).mkContinuous (‖topBlock u‖+1.04) (by
    intro v
    rw [Prod.norm_def (actualL hu v),actual_top]
    have p := norm_nonneg v
    have s := norm_nonneg (topBlock u)
    refine max_le ?_ ?_
    · apply ((topBlock u).le_opNorm (first v)).trans
      exact mul_le_mul (by linarith) (first_norm v) (norm_nonneg _) (by positivity)
    · apply (lp.norm_le_of_forall_le' (1.04*‖v‖)
        (fun i => row_large hu v (i+32) (by omega))).trans
      exact mul_le_mul_of_nonneg_right (by linarith) p)

theorem actual_read (hu : |u| ≤ 1/10) (v : Rows) (i : ℕ) :
    readRow (actual hu v) i = wallRow u (readRow v) (i+3) / divisor u i :=
  pack_read (row u v) (1.04*‖v‖) (row_large hu v) i

/-- The only estimates in this record concern explicit finite-dimensional
    data. The final nine input coordinates are not set to zero. -/
structure HeadTest (u : ℝ) where
  R : Core
  nz : ∀ i : Fin 32, divisor u i.val ≠ 0
  size : ‖R‖ ≤ 5623 / 1000
  error : ∀ z : Window, ∀ i : Fin 32,
    |z ⟨i.val,by omega⟩ - R (upper u z) i| ≤ 288140/1000000 * ‖z‖

namespace HeadTest
variable (f : HeadTest u)
include f

lemma pre_bound : ‖pre f.R‖ ≤ 5623/1000 := by
  apply ContinuousLinearMap.opNorm_le_bound _ (by norm_num)
  intro v
  change ‖(f.R v.1,v.2)‖ ≤ _
  rw [Prod.norm_def]
  exact max_le ((f.R.le_opNorm v.1).trans (mul_le_mul f.size (norm_fst_le _)
    (norm_nonneg _) (by norm_num))) ((norm_snd_le v).trans
      (le_mul_of_one_le_left (norm_nonneg _) (by norm_num)))

lemma pre_error (hu : |u| ≤ 1/10) :
    ‖1 - pre f.R * actual hu‖ ≤ 288140/1000000 := by
  apply ContinuousLinearMap.opNorm_le_bound _ (by norm_num)
  intro v
  change ‖(v.1-f.R (actualL hu v).1,v.2-(actualL hu v).2)‖ ≤ _
  rw [Prod.norm_def,actual_top]
  refine max_le ?_ ?_
  · rw [pi_norm_le_iff_of_nonneg (by positivity)]
    intro i
    have he := f.error (first v) i
    have e : first v ⟨i.val,by omega⟩ = v.1 i := by simp [first,readRow,i.isLt]
    rw [e] at he
    exact he.trans (mul_le_mul_of_nonneg_left (first_norm v) (by norm_num))
  · apply lp.norm_le_of_forall_le (by positivity)
    intro i
    change |v.2 i - row u v (i+32)| ≤ _
    have h : |row u v (i+32) - readRow v (i+32)| ≤ 0.04*‖v‖ :=
      shifted_bound (by omega) hu (read_bound v)
    simp [readRow] at h
    rw [abs_sub_comm]
    linarith [norm_nonneg v]

def shifted (f : HeadTest u) (hu : |u| ≤ 1/10) : Shifted u where
  B := actual hu
  R := f.R
  bounds := ⟨f.pre_error hu,f.pre_bound⟩
  nonzero n := if h : n < 32 then f.nz ⟨n,h⟩ else
    (tail_denominator hu (le_of_not_gt h)).1
  full := actual_read hu

end HeadTest
end SingleWave.Seed

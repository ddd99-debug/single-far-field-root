import SFF.TrueInverse
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def drift (n : ℕ) := (divisor 1 n - divisor 0 n) / divisor 0 n

lemma slope_limit {n : ℕ} (hn : 32 ≤ n) : |(ratio n).im| ≤ 1/10*(ratio n).re := by
  linarith [(compare_real hn).2.2,positive_real hn]

lemma drift_small (n : ℕ) : |drift n| ≤ 1 := by
  by_cases t : n < 32
  · simp [drift,divisor,t]
  have hn := le_of_not_gt t
  have a := slope_limit hn
  have l := slope_limit (show 32 ≤ n+3 by omega)
  have p := lower_lead n
  have d : divisor 0 n < 0 := by
    linarith [diag_upper (u := 0) (by norm_num) hn,positive_real hn]
  rw [drift,abs_div,div_le_one (abs_pos.mpr d.ne),abs_of_neg d,abs_le]
  have h₁ : 0 ≤ up3 n * beta := mul_nonneg (by linarith) beta_pos.le
  have h₂ : 0 ≤ up3 n * -alpha := mul_nonneg (by linarith) (by linarith [boundsAlpha.2])
  have y := (abs_le.mp a)
  have z := (abs_le.mp l)
  simp only [divisor,if_neg t,diag_formula]
  constructor <;> linarith only [mul_le_mul_of_nonneg_left y.1 h₁,
    mul_le_mul_of_nonneg_left y.2 h₁,mul_le_mul_of_nonneg_left z.1 h₂,
    mul_le_mul_of_nonneg_left z.2 h₂]

lemma drift_eq (u : ℝ) (n) : 1+u*drift n = divisor u n / divisor 0 n := by
  have d := divisor_nonzero (u := 0) (by norm_num) n
  unfold drift
  field_simp
  simp only [divisor,diag_formula]
  split_ifs <;>ring

lemma row_norm_le {v : Rows} {c : ℝ} (hc : 0 ≤ c) (h : ∀ n, |readRow v n| ≤ c) :
    ‖v‖ ≤ c := by
  rw [Prod.norm_def,max_le_iff]
  constructor
  · apply (pi_norm_le_iff_of_nonneg hc).mpr
    intro i
    simpa [readRow,i.isLt] using h i.val
  · apply lp.norm_le_of_forall_le hc
    intro i
    simpa [readRow] using h (i+32)

lemma read_add (v w : Rows) : readRow (v+w) = mix 1 1 (readRow v) (readRow w) := by
  simpa using read_mix 1 1 v w

lemma read_mul (c : ℝ) (v : Rows) (n) : readRow (c • v) n = c * readRow v n := by
  simpa [mix] using congrFun (read_mix c 0 v v) n

def act (v : Rows) (i) := drift i * readRow v i
lemma act_le (v : Rows) (i) : |act v i| ≤ ‖v‖ := by
  rw [act,abs_mul]
  exact (mul_le_of_le_one_left (abs_nonneg _) (drift_small _)).trans (read_bound ..)

def diagonal (v : Rows) := pack (act v) ‖v‖ (fun i _ => act_le v i)
lemma read_diag (v : Rows) (i) : readRow (diagonal v) i = drift i * readRow v i :=
  pack_read (act v) ‖v‖ (fun j _ => act_le v j) i

def driftL : Rows →ₗ[ℝ] Rows where
  toFun := diagonal
  map_add' x y := by
    apply readRow_injective
    funext i
    rw [read_diag,read_add,read_add]
    simp [mix,read_diag,mul_add]
  map_smul' c v := by
    apply readRow_injective
    funext i
    rw [read_diag,read_mul,RingHom.id_apply,read_mul,read_diag]
    ring

lemma diag_le (v) : ‖driftL v‖ ≤ 1*‖v‖ := by
  rw [one_mul]
  apply row_norm_le (norm_nonneg _)
  intro i
  change |readRow (diagonal v) i| ≤ _
  rw [read_diag]
  exact act_le v i

def driftOp := driftL.mkContinuous 1 diag_le
def normalize (u : ℝ) : Operator := 1 + u • driftOp

lemma unit_normalize {u : ℝ} (h : |u| ≤ 1/10) : IsUnit (normalize u) := by
  have h' : ‖driftOp‖ ≤ 1 := driftOp.opNorm_le_bound (by norm_num) diag_le
  have s : ‖-(u • driftOp)‖ < 1 := by
    rw [norm_neg,norm_smul,Real.norm_eq_abs]
    exact (mul_le_mul h h' (norm_nonneg _) (by norm_num)).trans_lt (by norm_num)
  simpa [sub_neg_eq_add,normalize] using isUnit_one_sub_of_norm_lt_one s

lemma normalize_read (u) (v) (i) :
    readRow (normalize u v) i = (divisor u i / divisor 0 i) * readRow v i := by
  rw [←drift_eq]
  change readRow (v + u • diagonal v) i = _
  rw [read_add]
  simp [mix,read_mul,read_diag]
  ring

end SingleWave.Seed

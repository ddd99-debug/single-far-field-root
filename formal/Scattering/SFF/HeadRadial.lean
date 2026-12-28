import SFF.InfiniteColumns
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def jr (x : ℝ) (n : ℕ) := J n x * x^n / df n

lemma jr_field {x : ℝ} (hx : 0 < x) (n) :
    sphJ n x = jr x n * df n / x^(n+1) := by
  have := df_pos n
  rw [sphJ,jr]
  field_simp
  ring

lemma jr_bound {x : ℝ} (hx : 0 < x) (n : ℕ) :
    |jr x n| ≤ x^(2*n+1)/(df (n+1)*df n) := by
  have d := df_pos n
  have j := df_pos (n+1)
  rw [jr,abs_div,abs_mul,abs_of_pos d,abs_of_pos (pow_pos hx _)]
  have e := regular_J_bound n x hx
  rw [←df_eq] at e
  apply le_trans (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_right e (pow_nonneg hx.le n)) d.le)
  rw [div_mul_eq_mul_div,←pow_add,show n+1+n=2*n+1 by omega]
  field_simp
  exact le_rfl

lemma jr_a (n) : |jr a n| ≤ 1 := by
  have h (i) : 1 ≤ df i := by
    induction i with
    | zero => exact le_rfl
    | succ i ih =>
      rw [df]
      exact one_le_mul_of_one_le_of_one_le (by simp) ih
  apply (jr_bound a_pos n).trans
  rw [div_le_iff₀ (mul_pos (df_pos _) (df_pos _)),one_mul]
  exact (pow_le_one₀ a_pos.le (by linarith [boundsA.2])).trans
    (one_le_mul_of_one_le_of_one_le (h _) (h _))

def jointMajor (n) := (5:ℝ)^(2*n+1)/(df (n+1)*df n)^2

lemma jointly (n) : |jr a n * jr b n| ≤ jointMajor n := by
  rw [abs_mul]
  have d := df_pos n
  have j := df_pos (n+1)
  have ta := a_pos
  apply le_trans (mul_le_mul (jr_bound a_pos n) (jr_bound b_pos n) (abs_nonneg _) (by positivity))
  rw [div_mul_div_comm,←mul_pow,←sq,product,jointMajor]
  exact div_le_div_of_nonneg_right
    (pow_le_pow_left₀ (by linarith [boundsT.1]) (by linarith [boundsT.2]) _) (by positivity)

lemma joint_decay {n : ℕ} (hn : 3 ≤ n) : jointMajor n ≤ 0.1 := by
  induction n,hn using Nat.le_induction with
  | base => norm_num [jointMajor,df]
  | succ n hn ih =>
    apply le_trans _ ih
    have d := df_pos n
    have p : (3:ℝ) ≤ n := by exact_mod_cast hn
    have e : 5 ≤ (2*((n:ℝ)+1)+1)*(2*n+1) := by nlinarith
    unfold jointMajor
    rw [show 2*(n+1)+1=2*n+1+2 by omega,pow_add _ (2*n+1),df]
    push_cast
    rw [df]
    field_simp
    nlinarith [pow_le_pow_left₀ (by norm_num) e 2]

lemma jr_one {x : ℝ} (hx : 0 < x) : jr x 1 = sin x - x*cos x := by
  simp [jr,J,F,df]
  field_simp

lemma product_minor {n : ℕ} (hn : 1 ≤ n) :
    |jr a n*jr b n| ≤ (if n ≤ 2 then 2 else 0.1) := by
  by_cases h : n ≤ 2
  · rw [if_pos h]
    interval_cases n
    · rw [jr_one a_pos,jr_one b_pos,abs_mul]
      have ca : |sin a-a*cos a| ≤ 0.2 := by
        rw [abs_le]
        constructor <;> nlinarith [boundsA.1,boundsA.2,sin_box.1,sin_box.2,cos_box.1,cos_box.2]
      have cb : |sin b-b*cos b| ≤ 10 := by
        apply (abs_sub ..).trans
        rw [abs_mul,abs_of_pos b_pos]
        linarith [abs_sin_le_one b,mul_le_mul_of_nonneg_left (abs_cos_le_one b) b_pos.le,boundsB.2]
      exact (mul_le_mul ca cb (abs_nonneg _) (by norm_num)).trans (by norm_num)
    · exact (jointly 2).trans (by norm_num [jointMajor,df])
  rw [if_neg h]
  exact (jointly _).trans (joint_decay (by omega))

end SingleWave.Seed

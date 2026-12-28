import SFF.TailY
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def err (n : ℕ) := 4*7^(2*n+1) / (df (n+1)*df n)
def tiny : ℝ := 1/10^34

lemma err_step (n : ℕ) : err (n+1) = 49 * err n / den n := by
  have := df_pos n
  simp only [err,df,Nat.cast_succ,den]
  rw [show 2*(n+1)+1=2*n+1+2 by omega,pow_add _ (2*n+1),
    show 2*((n:ℝ)+1)+1=2*n+3 by ring]
  field_simp
  ring

lemma err_small {n : ℕ} (hn : 32 ≤ n) : err n ≤ tiny := by
  induction n,hn using Nat.le_induction with
  | base => norm_num [err,df,tiny]
  | succ n hn h =>
    rw [err_step,div_le_iff₀ (den_pos n)]
    have dn : 49 ≤ den n := by
      have h' : 32 ≤ (n:ℝ) := by exact_mod_cast hn
      unfold den
      nlinarith
    have t : 0 < tiny := by unfold tiny;positivity
    nlinarith

def smallRatio (x : ℝ) (n : ℕ) := sphJ n x / -sphY n x

theorem Region.tiny_ratio {x : ℝ} (h : Region x) {n : ℕ} (hn : 32 ≤ n) :
    |smallRatio x n| ≤ tiny := by
  have xp := h.pos
  have dp := df_pos n
  have d := df_pos (n+1)
  have c : |sphJ n x| ≤ x^n/df (n+1) := by
    rw [le_div_iff₀ d,df_eq,mul_comm,←abs_of_pos (oddFactor_pos n),←abs_mul]
    exact radial_bound n xp
  rw [smallRatio,abs_div,abs_of_pos (h.irregular_pos hn)]
  apply le_trans _ (err_small hn)
  apply le_trans _ (show (x^n/df (n+1)) / ((1/2)*df n / x^(n+1)) ≤ err n from ?_)
  · rw [div_le_div_iff₀ (h.irregular_pos hn) (by positivity)]
    exact mul_le_mul c (h.irregular_bounds hn).1 (by positivity) (by positivity)
  · have bp := pow_le_pow_left₀ xp.le h.small (2*n+1)
    unfold err
    rw [div_div_eq_mul_div]
    field_simp
    have q' : x^n*x^(n+1) ≤ 7^(2*n+1) := by rw [←pow_add,show n+(n+1)=2*n+1 by omega];exact bp
    nlinarith [show 0 ≤ (7:ℝ)^(2*n+1) by positivity]

def principal (n) := (ir b n / ir a n)*q^(n+1)

lemma principal_eq {n : ℕ} (hn : 32 ≤ n) : principal n = -sphY n b / -sphY n a := by
  have ha : 0 < ir a n := by linarith [(inner_region.ir_range hn).1]
  have ta := a_pos
  have tb := b_pos
  have d := df_pos n
  rw [principal,q,ir_field a_pos,ir_field b_pos,div_pow]
  field_simp

lemma principal_bound {n : ℕ} (hn : 32 ≤ n) :
    (1/4)*q^(n+1) ≤ principal n ∧ principal n ≤ 4*q^(n+1) := by
  obtain ⟨p,t⟩ := inner_region.ir_range hn
  obtain ⟨f,g⟩ := outer_region.ir_range hn
  have d : 0 < ir a n := by linarith
  have pq : 0 < q := by linarith [boundsQ.1]
  exact ⟨mul_le_mul_of_nonneg_right ((le_div_iff₀ d).mpr (by linarith)) (by positivity),
    mul_le_mul_of_nonneg_right ((div_le_iff₀ d).mpr (by linarith)) (by positivity)⟩

lemma principal_pos {n : ℕ} (hn : 32 ≤ n) : 0 < principal n := by
  rw [principal_eq hn]
  exact div_pos (outer_region.irregular_pos hn) (inner_region.irregular_pos hn)

end SingleWave.Seed

import SFF.Start32
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

/-- A telescoping lower barrier for the scaled irregular solution avoids
    taking the limit of an infinite product. -/
def floorY (n : ℕ) := 1/2 + 26/(2*n+1:ℝ)

lemma floor_range {n : ℕ} (hn : 31 ≤ n) : 1/2 ≤ floorY n ∧ floorY n ≤ 1 := by
  have h : (31:ℝ) ≤ n := by exact_mod_cast hn
  unfold floorY
  constructor
  · exact le_add_of_nonneg_right (by positivity)
  · have : 26/(2*n+1:ℝ) ≤ 1/2 := (div_le_iff₀ (by positivity)).mpr (by linarith)
    linarith

lemma floor_eq (n : ℕ) : floorY (n+1) = floorY n - 52/den n := by
  unfold floorY den
  push_cast
  rw [show (2:ℝ)*(n+1)+1=2*n+3 by ring]
  field_simp
  ring

structure Region (x : ℝ) : Prop where
  pos : 0 < x
  small : x ≤ 7
  init : Initial x

theorem inner_region : Region a := ⟨a_pos,by linarith [boundsA.2],start_a⟩
theorem outer_region : Region b := ⟨b_pos,by linarith [boundsB.2],start_b⟩

namespace Region
variable {x : ℝ} (h : Region x)
include h

theorem propagate (n : ℕ) (hn : 31 ≤ n) :
    0 < ir x n ∧ floorY n ≤ ir x (n+1) ∧ ir x (n+1) ≤ 2 ∧
      0.97 * ir x n ≤ ir x (n+1) ∧ ir x (n+1) ≤ ir x n := by
  induction n, hn using Nat.le_induction with
  | base =>
    have i := h.init
    exact ⟨i.pos,(floor_range le_rfl).2.trans i.low,i.high,i.lower,i.upper⟩
  | succ n hn ih =>
    obtain ⟨p,l,u,d,_⟩ := ih
    have hp : 0 < ir x (n+1) := by linarith
    have j : (31:ℝ) ≤ n := by exact_mod_cast hn
    have big : 3969 ≤ den n := by unfold den;nlinarith
    have loss : x^2 * ir x n ≤ 51 * ir x (n+1) := by
      have a : x^2 ≤ 49 := by nlinarith [h.pos,h.small]
      nlinarith [mul_le_mul_of_nonneg_right a p.le]
    have dn := den_pos n
    have bound : 0.97 ≤ 1-51/den n := by
      have : 51/den n ≤ 0.03 := (div_le_iff₀ dn).mpr (by linarith)
      linarith
    have e : (1-51/den n)*ir x (n+1) ≤ ir x (n+2) := by
      rw [ir_step h.pos,sub_mul,one_mul,div_mul_eq_mul_div]
      exact sub_le_sub_left (div_le_div_of_nonneg_right loss dn.le) _
    have decr : ir x (n+2) ≤ ir x (n+1) := by
      rw [ir_step h.pos]
      exact sub_le_self _ (by positivity)
    refine ⟨hp,?_,decr.trans u,(mul_le_mul_of_nonneg_right bound hp.le).trans e,decr⟩
    apply le_trans _ ((mul_le_mul_of_nonneg_left l
      (show 0 ≤ 1-51/den n by linarith)).trans e)
    rw [floor_eq,sub_mul,one_mul,div_mul_eq_mul_div]
    exact sub_le_sub_left (div_le_div_of_nonneg_right (by linarith [(floor_range hn).2]) dn.le) _

theorem ir_range {n : ℕ} (hn : 32 ≤ n) : 1/2 ≤ ir x n ∧ ir x n ≤ 2 := by
  cases n with
  | zero => omega
  | succ m =>
    have hi : 31 ≤ m := by omega
    have p := h.propagate m hi
    exact ⟨(floor_range hi).1.trans p.2.1,p.2.2.1⟩

theorem irregular_bounds {n : ℕ} (hn : 32 ≤ n) :
    (1/2)*df n / x^(n+1) ≤ -sphY n x ∧ -sphY n x ≤ 2*df n/x^(n+1) := by
  rw [ir_field h.pos]
  have t := df_pos n
  have p := h.pos
  obtain ⟨l,u⟩ := h.ir_range hn
  constructor <;> gcongr

theorem irregular_pos {n : ℕ} (hn : 32 ≤ n) : 0 < -sphY n x := by
  have t := df_pos n
  have p := h.pos
  exact lt_of_lt_of_le (by positivity) (h.irregular_bounds hn).1

end Region
end SingleWave.Seed

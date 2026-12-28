import SFF.ComplexDamp
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open scoped ComplexConjugate
namespace Collar

def move (L u s : ℝ) (v : Modes) (m x : ℂ) : ℂ :=
  drift x + project u (extension L v m (s+x)) (conj (extension L v (conj m) (s+conj x)))

def iterate (L u s : ℝ) (v : Modes) (n : ℕ) (m : ℂ) :=
  (move L u s v m)^[n] 0

lemma advance (L u s : ℝ) (v : Modes) (n : ℕ) (m : ℂ) :
    iterate L u s v (n+1) m = move L u s v m (iterate L u s v n m) :=
  Function.iterate_succ_apply' _ _ _

lemma real_step (L u s : ℝ) (v : Modes) (θ : Direction) (n : ℕ) :
    iterate L u s v n (μ θ) = (step L u s v θ n : ℂ) := by
  induction n with
  | zero => simp [iterate,step]
  | succ n ih =>
    have e : step L u s v θ (n+1) = update L u s v θ (step L u s v θ n) :=
      Function.iterate_succ_apply' _ _ _
    rw [advance,ih,e,move,conj_ofReal,conj_ofReal,project_real]
    simp [update,damp,drift,amp,extension]


variable {L u s : ℝ} {v : Modes} {m : ℂ}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)
  (hm : m ∈ region)

include hl hu hs hv hm
lemma move_lip {x y : ℂ} (hx : ‖x‖ ≤ 1/4) (hy : ‖y‖ ≤ 1/4) :
    ‖move L u s v m y - move L u s v m x‖ ≤ 1/2 * ‖y-x‖ := by
  have d := regular_lipschitz hl hm v (shifted_norm hs hx) (shifted_norm hs hy)
  have k := regular_lipschitz hl (flip hm) v
    (shifted_norm hs (x:=conj x) (by simpa using hx))
    (shifted_norm hs (x:=conj y) (by simpa using hy))
  rw [add_sub_add_left_eq_sub] at d
  rw [add_sub_add_left_eq_sub,← map_sub,norm_conj] at k
  have j : ∀ a b c d, project u a b - project u c d = project u (a-c) (b-d) :=
    fun _ _ _ _ => by unfold project;ring
  rw [move,move,add_sub_add_comm,j]
  refine (norm_add_le ..).trans ?_
  refine (add_le_add (drift_lip hx hy) (project_norm hu _ _)).trans ?_
  rw [← map_sub,norm_conj]
  linarith [mul_le_mul_of_nonneg_right hv (norm_nonneg (y-x)),norm_nonneg (y-x)]

lemma move_into {x : ℂ} (hx : ‖x‖ ≤ 1/4) : ‖move L u s v m x‖ ≤ 1/4 := by
  have p := move_lip hl hu hs hv hm (x:=0) (by norm_num) hx
  rw [sub_zero] at p
  have e : ‖move L u s v m 0‖ ≤ 1/16 := by
    have z := (shifted_norm hs (x:=0) (by norm_num)).trans (by norm_num : (8:ℝ) ≤ 19/2)
    rw [move,show drift 0 = 0 by simp [drift],zero_add,map_zero]
    refine (project_norm hu _ _).trans ?_
    rw [norm_conj]
    linarith [(extended_bound hl hm v z).trans hv,(extended_bound hl (flip hm) v z).trans hv]
  linarith [norm_sub_norm_le (move L u s v m x) (move L u s v m 0)]

lemma stays (n : ℕ) : ‖iterate L u s v n m‖ ≤ 1/4 := by
  induction n with
  | zero => norm_num [iterate]
  | succ n ih =>
    rw [iterate,Function.iterate_succ_apply']
    exact move_into hl hu hs hv hm ih

lemma increments (n : ℕ) :
    ‖iterate L u s v (n+1) m - iterate L u s v n m‖ ≤ (1/2)^n * (1/4) := by
  induction n with
  | zero =>
    rw [show iterate L u s v 0 m = 0 from rfl,sub_zero,pow_zero,one_mul]
    exact stays hl hu hs hv hm _
  | succ n ih =>
    rw [advance L u s v n,advance]
    exact (move_lip hl hu hs hv hm (stays hl hu hs hv hm n) (stays hl hu hs hv hm (n+1))).trans
      ((mul_le_mul_of_nonneg_left ih (by norm_num)).trans_eq (by rw [pow_succ];ring))

end Collar

end Deform
end Central
end SingleWave.Physics

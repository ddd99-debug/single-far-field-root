import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import SFF.BesselSeries
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

lemma fineT : 4.9251682410713849040 < T ∧ T < 4.9251682410713849044 := by
  have p : (3.14159265358979323846:ℝ)^2 < π^2 := by gcongr;exact pi_gt_d20
  have t : π^2 < (3.14159265358979323847:ℝ)^2 := by gcongr;exact pi_lt_d20
  rcases boundsT with ⟨ha,hb⟩
  constructor
  · by_contra! e
    nlinarith only [quadratic,p,e,ha]
  · by_contra! e
    nlinarith only [quadratic,t,e,hb]

lemma fineA : 0.704804705259230243 < a ∧ a < 0.704804705259230245 := by
  have h := product
  unfold b at h
  have ap := a_pos
  have bp := Real.pi_pos
  constructor
  · by_contra! e
    have g : a * (a+2*π) ≤ 0.704804705259230243 * (0.704804705259230243+2*3.14159265358979323847) :=
      by gcongr;exact pi_lt_d20.le
    linarith [fineT.1]
  · by_contra! e
    have g : 0.704804705259230245 * (0.704804705259230245+2*3.14159265358979323846) ≤ a * (a+2*π) :=
      by gcongr;exact pi_gt_d20.le
    linarith [fineT.2]

lemma fineB : 6.98799001243881671 < b ∧ b < 6.98799001243881673 := by
  unfold b
  constructor <;> linarith [fineA.1,fineA.2,pi_gt_d20,pi_lt_d20]

lemma series_error (j : ℕ) {x v : ℝ} (hx : 0 ≤ x) (hu : x ≤ 1)
    (h : HasSum (fun n : ℕ => (-1:ℝ)^n * x^(2*n+j) / ↑((2*n+j)!)) v) (N : ℕ) :
    |v - ∑ n ∈ Finset.range N, (-1:ℝ)^n * (x^(2*n+j) / ↑((2*n+j)!))| ≤
      x^(2*N+j) / ↑((2*N+j)!) := by
  let f (n : ℕ) := x^(2*n+j) / ↑((2*n+j)!)
  have le : Antitone f := by
    intro n m e
    have l : 2*n+j ≤ 2*m+j := by omega
    unfold f
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    exact mul_le_mul (pow_le_pow_of_le_one hx hu l) (by exact_mod_cast Nat.factorial_le l)
      (by positivity) (by positivity)
  have sum : HasSum (fun n => (-1:ℝ)^n * f n) v :=
    h.congr_fun fun n => by unfold f;ring
  have fs : Summable f := by
    have ha := sum.summable.abs
    apply ha.congr
    intro n
    rw [abs_mul,abs_pow,abs_neg,abs_one,one_pow,one_mul,abs_of_nonneg (by unfold f; positivity)]
  simpa only [sum.tsum_eq] using alternating_series_error_bound f le fs N

set_option maxHeartbeats 800000 in
lemma sin_box : 0.64788507844796737 ≤ sin a ∧ sin a ≤ 0.64788507844796738 := by
  have t := series_error 1 (by norm_num) (by norm_num)
    (Real.hasSum_sin 0.704804705259230244) 10
  norm_num [Finset.sum_range_succ,Nat.factorial] at t
  have h := Real.abs_sin_sub_sin_le a 0.704804705259230244
  have j : |a-0.704804705259230244| ≤ 0.000000000000000001 := by
    rw [abs_le];constructor <;>linarith [fineA.1,fineA.2]
  constructor <;> linarith [(abs_le.mp t).1,(abs_le.mp t).2,
    (abs_le.mp (h.trans j)).1,(abs_le.mp (h.trans j)).2]

set_option maxHeartbeats 800000 in
lemma cos_box : 0.76173809483606053 ≤ cos a ∧ cos a ≤ 0.76173809483606055 := by
  have t := series_error 0 (by norm_num) (by norm_num)
    (by simpa using Real.hasSum_cos 0.704804705259230244) (x := 0.704804705259230244)
    (v := cos 0.704804705259230244) 10
  norm_num [Finset.sum_range_succ,Nat.factorial] at t
  have h := Real.abs_cos_sub_cos_le a 0.704804705259230244
  have j : |a-0.704804705259230244| ≤ 0.000000000000000001 := by
    rw [abs_le];constructor <;>linarith [fineA.1,fineA.2]
  constructor <;> linarith [(abs_le.mp t).1,(abs_le.mp t).2,
    (abs_le.mp (h.trans j)).1,(abs_le.mp (h.trans j)).2]

end SingleWave.Seed

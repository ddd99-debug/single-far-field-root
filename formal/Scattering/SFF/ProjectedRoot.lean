import SFF.ProjectedStep
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open scoped NNReal
def correction (L u s : ℝ) (v : Modes) (θ : Direction) :=
  Classical.epsilon fun x => x ∈ zone ∧ update L u s v θ x = x
def step (L u s : ℝ) (v : Modes) (θ : Direction) (n : ℕ) :=
  (update L u s v θ)^[n] 0

variable {u L s : ℝ} {v : Modes}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)

include hl hu hs hv

lemma fixed (θ : Direction) :
    correction L u s v θ ∈ zone ∧ update L u s v θ (correction L u s v θ) = correction L u s v θ := by
  let f := update L u s v θ
  have c : LipschitzOnWith (1/2:ℝ≥0) f zone := by
    apply lipschitzOnWith_iff_dist_le_mul.mpr
    intro x hx y hy
    simpa [Real.dist_eq,f] using contraction hl hu hs hv θ hy hx
  have z := intermediate_value_Icc' (by norm_num : (-1/4:ℝ) ≤ 1/4)
    (c.continuousOn.sub continuousOn_id)
  have ha := (into hl hu hs hv θ (x:=-1/4) (by norm_num [zone])).1
  have hb := (into hl hu hs hv θ (x:=1/4) (by norm_num [zone])).2
  obtain ⟨x,hx,h⟩ := z (show (0:ℝ) ∈ Icc (f (1/4)-1/4) (f (-1/4)-(-1/4)) from
    ⟨sub_nonpos.mpr hb,sub_nonneg.mpr ha⟩)
  apply Classical.epsilon_spec (p:=fun x => x ∈ zone ∧ update L u s v θ x = x)
  exact ⟨x,hx,sub_eq_zero.mp h⟩

lemma step_zone (θ : Direction) (n : ℕ) : step L u s v θ n ∈ zone := by
  induction n with
  | zero => norm_num [step,zone]
  | succ n ih =>
    rw [step,Function.iterate_succ_apply']
    exact into hl hu hs hv θ ih

theorem geometric (θ : Direction) (n : ℕ) :
    |step L u s v θ n - correction L u s v θ| ≤ (1/2:ℝ)^n * (1/4) := by
  have e := fixed hl hu hs hv θ
  induction n with
  | zero => simpa [step] using zone_iff.mp e.1
  | succ n ih =>
    have c := contraction hl hu hs hv θ e.1 (step_zone hl hu hs hv θ n)
    rw [e.2] at c
    rw [step,Function.iterate_succ_apply']
    exact c.trans ((mul_le_mul_of_nonneg_left ih (by norm_num)).trans_eq
      (by rw [pow_succ];ring))

theorem converges :
    TendstoUniformly (fun n θ => step L u s v θ n) (correction L u s v) atTop := by
  have e := (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2)
    (by norm_num)).mul_const (1/4:ℝ)
  rw [zero_mul] at e
  refine Metric.tendstoUniformly_iff.mpr fun ε he => ?_
  filter_upwards [e.eventually (gt_mem_nhds he)] with n hn
  intro θ
  rw [dist_comm,Real.dist_eq]
  exact (geometric hl hu hs hv θ n).trans_lt hn

theorem only (θ : Direction) {x : ℝ} (hx : x ∈ zone) (e : update L u s v θ x = x) :
    x = correction L u s v θ := by
  obtain ⟨p,k⟩ := fixed hl hu hs hv θ
  have b := contraction hl hu hs hv θ p hx
  rw [e,k] at b
  exact sub_eq_zero.mp (abs_eq_zero.mp (by linarith [abs_nonneg (x-correction L u s v θ)]))

theorem size (θ : Direction) : |correction L u s v θ| ≤ 4 * cost v := by
  let x := correction L u s v θ
  obtain ⟨p,k⟩ := fixed hl hu hs hv θ
  have b := contraction hl hu hs hv θ (x:=0) (by norm_num [zone]) p
  rw [k,sub_zero] at b
  have c := amp_bound hl v θ
    ((norm_shift hs (x:=0) (by norm_num [zone])).trans (by norm_num : (8:ℝ)≤10))
  have d : |update L u s v θ 0| ≤ 2*cost v := by
    rw [update,show damp 0 = 0 by simp [damp],zero_add]
    exact (pi_bound hu _).trans (mul_le_mul_of_nonneg_left c zero_le_two)
  linarith [abs_sub_abs_le_abs_sub x (update L u s v θ 0)]

end Deform
end Central
end SingleWave.Physics

import Mathlib.Analysis.SpecialFunctions.Trigonometric.Sinc
import SFF.WaveBound
noncomputable section
open Set Filter Topology Real Metric
namespace SingleWave
open Seed

lemma leg_cont (n : ℕ) : Continuous (leg n) := by
  induction n using Nat.twoStepInduction with
  | zero => exact continuous_const
  | one => exact continuous_id
  | more n a b =>
    change Continuous (fun x => leg (n+2) x)
    simp only [leg]
    fun_prop

theorem basis_cont (n : ℕ) : Continuous (basis n) := by
  apply continuous_iff_continuousAt.mpr
  intro x
  by_cases hx : x = 0
  · subst x
    cases n with
    | zero =>
      have eq : basis 0 = fun x => sinc ‖x‖ := by
        funext y
        by_cases hy : y = 0
        · simp [hy,basis]
        simp [basis,hy,sinc_of_ne_zero (norm_ne_zero_iff.mpr hy),oddFactor,sphJ,J,F,leg]
      rw [eq]
      exact (continuous_sinc.comp continuous_norm).continuousAt
    | succ n =>
      rw [ContinuousAt,show basis (n+1) 0 = 0 by simp [basis]]
      apply (tendsto_zero_iff_abs_tendsto_zero _).mpr
      apply squeeze_zero (fun _ => abs_nonneg _) (basis_bound (n+1))
      simpa using (show Continuous (fun y : Space => ‖y‖^(n+1)) by fun_prop).tendsto 0
  have hr := norm_pos_iff.mpr hx
  have hc : ContinuousAt (J n) ‖x‖ := (deriv_pair 1 0 n _ hr).1.continuousAt
  have hd : ContinuousAt (sphJ n) ‖x‖ := hc.div continuousAt_id hr.ne'
  refine ContinuousAt.congr ?_ (f := fun y : Space =>
    oddFactor n * sphJ n ‖y‖ * leg n (inner ℝ axis.val y / ‖y‖)) ?_
  · exact (continuousAt_const.mul (hd.comp continuous_norm.continuousAt)).mul
      ((leg_cont n).continuousAt.comp ((continuousAt_const.inner continuousAt_id).div
        continuous_norm.continuousAt hr.ne'))
  · filter_upwards [continuousAt_id.eventually_ne hx] with y hy
    exact (if_neg hy).symm

lemma mode_sum (v : Modes) : Summable fun i => ‖v i‖ := by
  simpa using (memℓp_gen_iff (p := 1) (by simp)).mp v.property

variable {L : ℝ} (hL : 0 < L) {x : Space}
include hL

lemma term_bound (v : Modes) (hx : ‖x‖ ≤ L) (l : ℕ) : ‖term L v x l‖ ≤ ‖v l‖ := by
  rw [term,norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_div,abs_of_pos (pow_pos hL _)]
  exact mul_le_of_le_one_right (norm_nonneg _) ((div_le_one (pow_pos hL _)).mpr
    ((basis_bound _ _).trans (pow_le_pow_left₀ (norm_nonneg _) hx _)))

theorem converges_on (v : Modes) {S : Body} (h : ∀ x ∈ S, ‖x‖ ≤ L) : Converges L v S :=
  fun _ hx => (mode_sum v).of_norm_bounded (term_bound hL v (h _ hx))

theorem uniform_series (v : Modes) :
    TendstoUniformlyOn (fun t : Finset ℕ => fun x => ∑ l ∈ t, term L v x l)
      (evaluate L v) atTop (closedBall (0:Space) L) :=
  tendstoUniformlyOn_tsum (f := fun i x => term L v x i) (mode_sum v)
    (fun _ _ hx => term_bound hL v (by simpa [mem_closedBall] using hx) _)

theorem series_cont (v : Modes) : ContinuousOn (evaluate L v) (closedBall (0:Space) L) := by
  refine continuousOn_tsum (f := fun i x => term L v x i) ?_ (mode_sum v)
    (fun _ _ hx => term_bound hL v (by simpa [mem_closedBall] using hx) _)
  intro i
  exact (continuous_const.mul (Complex.continuous_ofReal.comp
    ((basis_cont i).div_const _))).continuousOn

lemma eval_bound (v : Modes) (hx : ‖x‖ ≤ L) : ‖evaluate L v x‖ ≤ ‖v‖ := by
  have t := term_bound hL v hx
  have s := (mode_sum v).of_norm_bounded t
  rw [norm_one]
  exact (norm_tsum_le_tsum_norm s.norm).trans (s.norm.tsum_le_tsum t (mode_sum v))

lemma eval_lipschitz (v w : Modes) (hx : ‖x‖ ≤ L) :
    ‖evaluate L v x - evaluate L w x‖ ≤ ‖v-w‖ := by
  have s (u) := (mode_sum u).of_norm_bounded (term_bound hL u hx)
  have eq : evaluate L v x - evaluate L w x = evaluate L (v-w) x := by
    unfold evaluate
    rw [←(s v).tsum_sub (s w)]
    exact tsum_congr (fun i => (sub_mul (v i) (w i) _).symm)
  rw [eq]
  exact eval_bound hL _ hx

theorem eval_tail {K : ℝ} {v : Modes} (h : Wide K v) (hx : ‖x‖ ≤ L) (n : ℕ) :
    ‖evaluate L v x - evaluate L (cut n v) x‖ ≤ (1/2:ℝ)^(n+1)*K :=
  (eval_lipschitz hL _ _ hx).trans (exact_tail h n)

end SingleWave

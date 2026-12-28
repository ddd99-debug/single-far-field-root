import Mathlib.Analysis.Complex.LocallyUniformLimit
import SFF.BesselSeries
noncomputable section
open Set Filter Topology
open scoped Nat
namespace SingleWave.Seed

/-- Dependence on the squared complex radius. -/
def rc (n m : ℕ) := oddFactor n * coeff n m
def rt (n : ℕ) (q : ℂ) (m : ℕ) := (rc n m : ℂ) * (-q)^m
def profile (n : ℕ) (q : ℂ) := ∑' m, rt n q m

lemma rc_pos (n m : ℕ) : 0 < rc n m := mul_pos (oddFactor_pos _) (coeff_pos ..)

lemma rc_shift (n m : ℕ) :
    rc n (m+1) = rc n m / ((2*n+2*m+3)*(2*m+2):ℝ) := by
  rw [rc,rc,coeff_shift,coeff_succ]
  field_simp

lemma rc_major (n m : ℕ) : rc n m ≤ (1/6:ℝ)^m / ↑(m !) := by
  induction m with
  | zero => simp [rc,coeff_zero]
  | succ m ih =>
    rw [rc_shift,Nat.factorial_succ,pow_succ]
    push_cast
    apply le_trans (div_le_div_of_nonneg_right ih (by positivity))
    field_simp
    nlinarith [show (0:ℝ) ≤ (n:ℝ)*m by positivity]

lemma term_major (n m : ℕ) {R : ℝ} {q : ℂ} (h : ‖q‖ ≤ R) :
    ‖rt n q m‖ ≤ (R/6)^m / ↑(m !) := by
  rw [rt,norm_mul,norm_pow,norm_neg,Complex.norm_real,Real.norm_eq_abs,abs_of_pos (rc_pos ..)]
  apply le_trans (mul_le_mul (rc_major n m) (pow_le_pow_left₀ (norm_nonneg _) h m)
    (by positivity) (by positivity))
  rw [div_mul_eq_mul_div,←mul_pow,one_div,inv_mul_eq_div]

lemma exponential (R : ℝ) : HasSum (fun m : ℕ => (R/6)^m / ↑(m !)) (Real.exp (R/6)) := by
  rw [Real.exp_eq_exp_ℝ]
  exact NormedSpace.expSeries_div_hasSum_exp _

lemma rt_summable (n) (q : ℂ) : Summable (rt n q) :=
  (exponential ‖q‖).summable.of_norm_bounded (fun m => term_major n m le_rfl)

theorem profile_bound (n) (q : ℂ) : ‖profile n q‖ ≤ Real.exp (‖q‖/6) := by
  rw [←(exponential ‖q‖).tsum_eq]
  have h := (rt_summable n q).norm
  exact (norm_tsum_le_tsum_norm h).trans
    (h.tsum_le_tsum (fun m => term_major n m le_rfl) (exponential ‖q‖).summable)

theorem entire (n : ℕ) : Differentiable ℂ (profile n) := by
  intro q
  let R := ‖q‖+1
  have h : DifferentiableOn ℂ (profile n) (Metric.ball 0 R) :=
    Complex.differentiableOn_tsum_of_summable_norm (F := fun m q => rt n q m)
      (exponential R).summable (fun m => by unfold rt;fun_prop)
      Metric.isOpen_ball (fun m z hz => term_major n m
        (by simpa [Metric.mem_ball] using (le_of_lt (Metric.mem_ball.mp hz))))
  exact h.differentiableAt (Metric.isOpen_ball.mem_nhds (by simp [R]))

lemma profile_zero (n) : profile n 0 = 1 := by
  rw [profile,tsum_eq_single 0]
  · simp [rt,rc,coeff_zero]
  · intro i hi
    simp [rt,hi]

lemma imaginary (n : ℕ) (r : ℝ) :
    ∃ b : ℝ, 1 ≤ b ∧ profile n (-(r:ℂ)^2) = b := by
  let f (m : ℕ) := rc n m * (r^2)^m
  have h (m : ℕ) : rt n (-(r:ℂ)^2) m = (f m:ℂ) := by simp [rt,f]
  have s : Summable f := by
    have t := (rt_summable n (-(r:ℂ)^2)).congr h
    exact Complex.summable_ofReal.mp t
  refine ⟨∑' m, f m,?_,?_⟩
  · have p (i) : 0 ≤ f i := mul_nonneg (rc_pos ..).le (pow_nonneg (sq_nonneg _) _)
    simpa [f,rc,coeff_zero] using s.le_tsum 0 (fun i _ => p i)
  · exact ((Complex.hasSum_ofReal.mpr s.hasSum).congr_fun h).tsum_eq

lemma profile_real (n : ℕ) {r : ℝ} (hr : 0 < r) :
    (r:ℂ)^n * profile n ((r:ℂ)^2) = ((oddFactor n * sphJ n r:ℝ):ℂ) := by
  have h := Complex.hasSum_ofReal.mpr (((jt_sum n hr).div_const r).mul_left (oddFactor n))
  have e : HasSum (fun m => (r:ℂ)^n * rt n ((r:ℂ)^2) m)
      ((oddFactor n * sphJ n r:ℝ):ℂ) := by
    apply h.congr_fun
    intro m
    rw [rt,rc,jt]
    push_cast
    rw [neg_eq_neg_one_mul ((r:ℂ)^2),mul_pow,←pow_mul,pow_succ (r:ℂ),pow_add]
    have := Complex.ofReal_ne_zero.mpr hr.ne'
    field_simp
  exact (((rt_summable n ((r:ℂ)^2)).hasSum.mul_left ((r:ℂ)^n))).unique e

end SingleWave.Seed

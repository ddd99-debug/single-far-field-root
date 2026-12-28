import SFF.BandBound
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

lemma beta_pos : 0 < beta := by linarith [boundsBeta.1]
lemma alpha_small : |alpha| ≤ 0.02625*beta := by
  rw [abs_of_neg (by linarith [boundsAlpha.2] : alpha < 0)]
  linarith [boundsAlpha.1,boundsBeta.1]

lemma alpha_term {x y : ℝ} (h : |x| ≤ y) : |alpha*x| ≤ (0.02625*beta)*y := by
  rw [abs_mul]
  exact mul_le_mul alpha_small h (abs_nonneg _) ((abs_nonneg _).trans alpha_small)

lemma beta_term {x y : ℝ} (h : |x| ≤ y) : |beta*x| ≤ beta*y := by
  rw [abs_mul,abs_of_pos beta_pos]
  exact mul_le_mul_of_nonneg_left h beta_pos.le

variable {u m : ℝ} {n : ℕ} {v : Seq}

lemma er_m (hn : 32 ≤ n) (h : ∀ i, |v i| ≤ m) :
    |Er (M v) (n+3)| ≤ 0.005*((ratio n).re*m) := by
  rw [Er,abs_mul,abs_of_pos (positive_real (show 32 ≤ n+3 by omega))]
  have hp := positive_real hn
  have hm := (abs_nonneg _).trans (h 0)
  apply (mul_le_mul (re_upper hn 3) (m_bound h _ (by omega))
    (abs_nonneg _) (by positivity)).trans
  linarith only [mul_nonneg hp.le hm]

lemma ei_m (hn : 32 ≤ n) (h : ∀ i, |v i| ≤ m) :
    |Ei (M v) (n+3)| ≤ 4*ι*((ratio n).re*m) := by
  rw [Ei,abs_mul]
  have hp := positive_real hn
  apply (mul_le_mul (small_im hn (n+3) (by omega)) (m_bound h _ (by omega))
    (abs_nonneg _) (mul_nonneg (by unfold ι;positivity) hp.le)).trans
  exact le_of_eq (by ring)

theorem offdiag (hn : 32 ≤ n) (hu : |u| ≤ 1/10) (h : ∀ i, |v i| ≤ m) (z : v n = 0) :
    |wallRow u v (n+3)| ≤ 0.04 * |divisor u n| * m := by
  have p := positive_real hn
  have b' := beta_pos
  have j : 0 ≤ ι := by unfold ι;positivity
  have hm := (abs_nonneg _).trans (h n)
  have d := mul_le_mul_of_nonneg_right (diag_beta hu hn) hm
  have a : |Ei v (n+3)| ≤ ι*(ratio n).re*m := by
    rw [Ei,abs_mul]
    exact mul_le_mul (small_im hn _ (by omega)) (h _) (abs_nonneg _) (by positivity)
  have g := alpha_term a
  have t := (abs_sub _ _).trans
    (add_le_add (alpha_term (er_m hn h)) (beta_term (er_band hn h z)))
  have k := (abs_add_le ..).trans
    (add_le_add (alpha_term (ei_m hn h)) (beta_term (ei_band hn (fun i _ => h i))))
  have l := beta_term (two_bands hn h)
  have w : |u^2+(1/10)^2| ≤ 0.02 := by
    rw [abs_of_nonneg (by positivity)]
    nlinarith [(abs_le.mp hu).1,(abs_le.mp hu).2]
  rw [wallRow,mul_assoc (u^2+(1/10)^2)]
  apply (four ..).trans
  rw [abs_mul (1/10:ℝ),abs_of_pos (by norm_num : (0:ℝ)<1/10),
    abs_mul u,abs_mul (u^2+(1/10)^2)]
  have r := add_le_add (add_le_add
    (add_le_add g (mul_le_mul_of_nonneg_left t (by norm_num : (0:ℝ) ≤ 1/10)))
    (mul_le_mul hu k (abs_nonneg _) (by norm_num))) (mul_le_mul w l (abs_nonneg _) (by norm_num))
  apply r.trans
  rw [abs_of_neg (show divisor u n < 0 by linarith [diag_upper hu hn])]
  unfold ι
  linarith only [d,mul_nonneg (mul_pos b' p).le hm]

theorem shifted_bound (hn : 32 ≤ n) (hu : |u| ≤ 1/10) (h : ∀ i, |v i| ≤ m) :
    |wallRow u v (n+3) / divisor u n - v n| ≤ 0.04*m := by
  let w := mix 1 (-(v n)) v (delta n)
  have hw (i) : |w i| ≤ m := by
    by_cases hi : i = n
    · simpa [w,mix,delta,hi] using (abs_nonneg _).trans (h i)
    · simpa [w,mix,delta,hi] using h i
  have z : w n = 0 := by simp [w,mix,delta]
  have q := offdiag hn hu hw z
  have hd := (tail_denominator hu hn).1
  rw [div_sub' hd,abs_div,div_le_iff₀ (abs_pos.mpr hd)]
  have e : wallRow u w (n+3) = wallRow u v (n+3) - v n*divisor u n := by
    unfold w
    rw [wall_mix,divisor,if_neg hn.not_gt]
    unfold mix
    ring
  rw [e,mul_comm (v n) (divisor u n)] at q
  linarith

end SingleWave.Seed

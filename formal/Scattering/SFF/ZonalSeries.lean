import SFF.AngularUnique
noncomputable section
open Set Filter Topology MeasureTheory
namespace SingleWave.Zonal
open Seed

def synth (a : ℕ → ℂ) (x : ℝ) := ∑' n, a n * leg n x

lemma term_le (c : ℂ) (n : ℕ) {x : ℝ} (hx : x ∈ unit) : ‖c * leg n x‖ ≤ ‖c‖ := by
  rw [norm_mul,Complex.norm_real,Real.norm_eq_abs]
  exact mul_le_of_le_one_right (norm_nonneg _) (leg_bound (abs_le.mpr hx) n)

theorem synth_cont {a : ℕ → ℂ} (h : Summable (fun n => ‖a n‖)) :
    ContinuousOn (synth a) unit :=
  continuousOn_tsum (f := fun n x => a n * leg n x)
    (fun n => (continuous_const.mul (Complex.continuous_ofReal.comp (leg_cont n))).continuousOn)
    h (fun n _ hx => term_le _ n hx)

theorem synth_moment {a : ℕ → ℂ} (h : Summable (fun n => ‖a n‖)) (n : ℕ) :
    moment (synth a) n = a n := by
  let F (m : ℕ) (x : ℝ) := a m * leg m x * leg n x
  have i (m : ℕ) : IntegrableOn (F m) unit := by
    have k (j : ℕ) := Complex.continuous_ofReal.comp (leg_cont j)
    exact ((continuous_const.mul (k m)).mul (k n)).continuousOn.integrableOn_Icc
  have b (m : ℕ) : ‖∫ x in unit, ‖F m x‖‖ ≤ ‖a m‖*2 := by
    have p (x) (hx : x ∈ unit) : ‖‖F m x‖‖ ≤ ‖a m‖ := by
      rw [norm_norm]
      exact (term_le _ n hx).trans (term_le _ m hx)
    have q := norm_setIntegral_le_of_norm_le_const (μ := volume)
      (f := fun x => ‖F m x‖) isCompact_Icc.measure_lt_top p
    norm_num [unit,Measure.real,Real.volume_Icc] at q ⊢
    exact q
  have w := integral_tsum_of_summable_integral_norm (F := F) (μ := volume.restrict unit)
    i ((h.mul_right 2).of_norm_bounded b)
  have e : moment (synth a) n = ∑' m, moment (fun x => a m * leg m x) n := by
    unfold moment synth
    simp_rw [← tsum_mul_right]
    simp_rw [Complex.real_smul,tsum_mul_left]
    exact congrArg (fun t : ℂ => ((((2*(n:ℝ)+1)/2:ℝ):ℂ))*t) w.symm
  rw [e,tsum_eq_single n (fun m ne => by rw [monomial_moment,if_neg ne]),
    monomial_moment,if_pos rfl]

theorem reconstruct {a : ℕ → ℂ} {φ : ℝ → ℂ} (h : Summable (fun n => ‖a n‖))
    (c : ContinuousOn φ unit) (e : ∀ n, moment φ n = a n) :
    EqOn φ (synth a) unit :=
  determine c (synth_cont h) (fun n => (e n).trans (synth_moment h n).symm)

end SingleWave.Zonal

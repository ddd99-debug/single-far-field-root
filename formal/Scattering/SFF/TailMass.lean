import SFF.TraceRange
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

def wt (f : Meridian) := ∫ p : Pair, ‖f p.1‖ ∂ν
lemma wt_pos (f : Meridian) : 0 ≤ wt f := integral_nonneg fun _ => norm_nonneg _
lemma wt_int (f : Meridian) : Integrable (fun p : Pair => ‖f p.1‖) ν :=
  (f.continuous.comp continuous_fst).norm.integrable_of_hasCompactSupport
    (isClosed_tsupport _).isCompact

def tail (n : ℕ) (p q : Pair) := major p q / (1 + n*dist q p)
lemma tail_pos (n : ℕ) (p q : Pair) : 0 ≤ tail n p q := by unfold tail major;positivity
lemma tail_le (n : ℕ) (p q : Pair) : tail n p q ≤ major p q :=
  div_le_self (by unfold major;positivity) (by simp;positivity)
lemma tail_int (n : ℕ) (p : Pair) : Integrable (tail n p) ν := by
  have t : Measurable (tail n p) := by unfold tail major;fun_prop
  exact (Singular.integrable p).mono' t.aestronglyMeasurable (.of_forall fun q => by
    rw [Real.norm_eq_abs,abs_of_nonneg (tail_pos ..)]
    exact tail_le ..)

def mass (n : ℕ) := ∫ q, tail n 0 q ∂ν
lemma mass_pos (n) : 0 ≤ mass n := integral_nonneg fun _ => tail_pos ..
lemma mass_eq (n) (p : Pair) : (∫ q, tail n p q ∂ν) = mass n := by
  rw [← integral_add_right_eq_self (μ:=ν) (tail n p) p]
  exact integral_congr_ae (.of_forall fun q => by simp [tail,major])
lemma tail_sym (n) (p q : Pair) : tail n p q = tail n q p := by
  unfold tail major;rw [dist_comm]

theorem mass_vanish : Tendsto mass atTop (𝓝 0) := by
  have t : Tendsto mass atTop (𝓝 (∫ _ : Pair, (0:ℝ) ∂ν)) := by
    apply tendsto_integral_filter_of_dominated_convergence (F:=fun n => tail n 0)
      (major 0) (.of_forall fun n => (tail_int n _).aestronglyMeasurable)
      (.of_forall fun n => .of_forall fun q => by
        rw [Real.norm_eq_abs,abs_of_nonneg (tail_pos ..)]
        exact tail_le ..) (Singular.integrable 0)
    filter_upwards [ae_off 0] with q hq
    exact tendsto_const_nhds.div_atTop (tendsto_atTop_add_const_left atTop 1
      (Tendsto.atTop_mul_const (dist_pos.mpr hq) tendsto_natCast_atTop_atTop))
  simpa using t

lemma folded (n) (f : Meridian) (a u : Turn) :
    (∫ q : Pair, tail n (a,u) q * ‖f q.1‖ ∂ν) =
    ∫ q : Pair, tail n (a,0) q * ‖f q.1‖ ∂ν := by
  rw [← integral_add_right_eq_self (μ:=ν)
    (fun q : Pair => tail n (a,u) q * ‖f q.1‖) (0,u)]
  refine integral_congr_ae (.of_forall fun q => ?_)
  have e : dist (q + (0,u)) (a,u) = dist q (a,0) := by
    simpa using dist_add_right q (a,(0:Turn)) (0,u)
  simp [tail,major,e]

end Duality
end Toroidal
end SingleWave.Physics

import SFF.IterationHolomorphic
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

open scoped ComplexConjugate
namespace Collar

def delta (L u s : ℝ) (v : Modes) (n : ℕ) (m : ℂ) :=
  iterate L u s v (n+1) m - iterate L u s v n m

def root (L u s : ℝ) (v : Modes) (m : ℂ) :=
  ∑' n, delta L u s v n m
lemma geometric_sum : Summable (fun n : ℕ => (1/2:ℝ)^n*(1/4)) :=
  (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_right _

variable {L u s : ℝ} {v : Modes} {m : ℂ}
  (hl : 30 ≤ L) (hu : u ∈ parameter) (hs : s = a ∨ s = b) (hv : Small v)
  (hm : m ∈ region)

include hl hu hs hv
lemma analytic_root : DifferentiableOn ℂ (root L u s v) region :=
  Complex.differentiableOn_tsum_of_summable_norm (F:=delta L u s v)
    geometric_sum (fun n => (analytic_steps hl hu hs hv (n+1)).sub
      (analytic_steps hl hu hs hv n)) isOpen_ball (fun n _ h => increments hl hu hs hv h n)

lemma limit (hm : m ∈ region) :
    Tendsto (fun n => iterate L u s v n m) atTop (𝓝 (root L u s v m)) := by
  have e : Summable (fun n => delta L u s v n m) :=
    geometric_sum.of_norm_bounded (increments hl hu hs hv hm)
  apply e.hasSum.tendsto_sum_nat.congr'
  exact .of_forall fun n => by
    dsimp only [delta]
    rw [Finset.sum_range_sub (fun j => iterate L u s v j m),show iterate L u s v 0 m = 0 from rfl,
      sub_zero]

theorem restrict_real (θ : Direction) :
    root L u s v (μ θ) = ↑(correction L u s v θ) := by
  have h := continuous_ofReal.continuousAt.tendsto.comp ((converges hl hu hs hv).tendsto_at θ)
  apply tendsto_nhds_unique (limit hl hu hs hv (axis_in θ))
  exact h.congr' (.of_forall fun n => (real_step L u s v θ n).symm)

theorem analytic_height {x : Space} (hx : x ≠ 0) :
    AnalyticAt ℝ (fun y : Space => height L u s v (dir y)) x := by
  have h := ((analytic_root hl hu hs hv).analyticAt (isOpen_ball.mem_nhds
    (axis_in (dir x)))).re_ofReal
  have b := h.comp (f:=fun y : Space => μ (dir y)) (angular_analytic hx)
  have e : (fun y => height L u s v (dir y)) =
      fun y => s + (root L u s v (μ (dir y))).re := by
    ext y
    rw [restrict_real hl hu hs hv,ofReal_re]
    rfl
  rw [e]
  exact analyticAt_const.add b

end Collar

end Deform
end Central
end SingleWave.Physics

import SFF.RadialScale
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics.Toroidal.Duality
namespace Decay
open Seed Metric

abbrev State := ℝ × ℝ × ℂ × ℂ × ℂ
def value (x : State) := scaled x.1 x.2.1 x.2.2.1 x.2.2.2.1 x.2.2.2.2
lemma value_cont : Continuous value := by
  have k (n : ℕ) : Continuous (blade n) := (blade_smooth n).continuous
  have z : Continuous ζ := by
    rw [show ζ = fun v : ℝ => (v:ℂ) + I*(1/10) by funext v;apply Complex.ext <;> norm_num [ζ]]
    fun_prop
  have g (n) : Continuous (Legendre12 n) := by
    by_cases h : n = 1
    · rw [show Legendre12 n = fun x => x by funext;rw [Legendre12,if_pos h]]
      exact continuous_id
    simp only [show Legendre12 n = fun x => (3*x^2-1)/2 by funext;rw [Legendre12,if_neg h]]
    fun_prop
  unfold value scaled correction osc weight P₃
  fun_prop

theorem incident_bound (B : ℝ) :
    ∃ A : ℝ, 0 < A ∧ ∀ u ∈ parameter, ∀ χ : ℝ, ∀ c : ℂ, ‖c‖ ≤ B →
      ∀ x : Space, 1 ≤ ‖x‖ → ‖controlled u χ c x‖ ≤ A / ‖x‖ := by
  obtain ⟨M,m⟩ := ((isCompact_Icc (a:=(2/25:ℝ)) (b:=9/100)).prod ((isCompact_Icc (a:=(-1:ℝ)) (b:=1)).prod ((isCompact_closedBall (0:ℂ) 1).prod
    ((isCompact_closedBall (0:ℂ) 1).prod (isCompact_closedBall (0:ℂ) B))))).exists_bound_of_continuousOn
      value_cont.continuousOn
  refine ⟨|M|+1,by positivity,fun u hu χ c hc x hx => ?_⟩
  have p := zero_lt_one.trans_le hx
  rw [le_div_iff₀' p,← Real.norm_of_nonneg p.le,← norm_real,← norm_mul,scale_exact
    (norm_pos_iff.mp p),norm_mul,phase_unit,one_mul]
  refine (m (u,SingleWave.Zonal.angle x,phase ‖x‖,(‖x‖:ℂ)⁻¹,c) ?_).trans
    (by linarith [le_abs_self M])
  refine ⟨hu,SingleWave.Zonal.angle_range x,?_,?_,?_⟩
  · simp [mem_closedBall,phase_unit]
  · rw [mem_closedBall,dist_zero_right,norm_inv,norm_real,Real.norm_of_nonneg p.le]
    exact inv_le_one_of_one_le₀ hx
  simpa [mem_closedBall] using hc

end Decay
end SingleWave.Physics.Toroidal.Duality

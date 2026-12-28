import SFF.RadialNewton
import SFF.BallWalls
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central

variable {y : Space} {s : ℝ}

def graph (s : ℝ) (y : Space) (θ : Direction) := radius s y θ • θ.val
def iterate (s : ℝ) (y : Space) (n : ℕ) (θ : Direction) := stepRadius s y θ n • θ.val

theorem convergence (h : ‖y‖ < s/2) :
    TendstoUniformly (iterate s y) (graph s y) atTop := by
  have hp := tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  have g := (hp.comp (tendsto_pow_atTop_atTop_of_one_lt (by decide : 1 < (2:ℕ)))).const_mul s
  rw [mul_zero] at g
  refine Metric.tendstoUniformly_iff.mpr (fun ε he => ?_)
  filter_upwards [g.eventually (gt_mem_nhds he)] with n hn
  intro θ
  obtain ⟨hnn,hb⟩ := radius_estimate h θ n
  rw [dist_comm,dist_eq_norm,iterate,graph,← sub_smul,norm_smul,θ.property,
    Real.norm_eq_abs,abs_of_nonneg hnn,mul_one]
  exact hb.trans_lt hn

lemma on_wall (h : ‖y‖ < s/2) (θ : Direction) (r : ℝ) (p : 0 < r) :
    r • θ.val ∈ frontier (ball y s) ↔ r = radius s y θ := by
  have hs : 0 < s := by linarith [norm_nonneg y]
  have hh := (limits h θ).1
  have b := (abs_le.mp (component_bound y θ)).2
  have g := Real.sq_sqrt (Real.sqrt_pos.mp (show 0 < Real.sqrt (discriminant s y θ) by
    linarith)).le
  rw [frontier_ball y hs.ne',mem_sphere,dist_eq_norm,← sq_eq_sq₀ (norm_nonneg _) hs.le,
    norm_sub_sq_real,norm_smul,θ.property,mul_one,Real.norm_eq_abs,sq_abs,real_inner_smul_left]
  unfold radius
  have a : 0 < r - component y θ + Real.sqrt (discriminant s y θ) := by linarith
  change r^2 - 2*(r*component y θ) + ‖y‖^2 = s^2 ↔ _
  set z := Real.sqrt (discriminant s y θ)
  unfold discriminant at g
  constructor
  · intro e
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show (r - (component y θ + z))*(r - component y θ + z) = 0 by
      linear_combination e - g)).resolve_right a.ne'
  · intro e
    rw [e]
    linear_combination g

lemma graph_wall (h : ‖y‖ < s/2) (θ : Direction) :
    graph s y θ ∈ frontier (ball y s) :=
  (on_wall h θ _ (show 0 < radius s y θ by
    unfold radius;linarith [(limits h θ).1,(abs_le.mp (component_bound y θ)).1])).mpr rfl

lemma graph_range (h : ‖y‖ < s/2) : range (graph s y) = frontier (ball y s) := by
  refine Subset.antisymm (range_subset_iff.mpr (graph_wall h)) (fun x hx => ?_)
  have p : 0 < ‖x‖ := by
    by_contra! hu
    obtain rfl := norm_eq_zero.mp (le_antisymm hu (norm_nonneg x))
    have hs : 0 < s := by linarith [norm_nonneg y]
    rw [frontier_ball y hs.ne',mem_sphere,dist_zero_left] at hx
    linarith
  let θ : Direction := ⟨‖x‖⁻¹ • x,by simp [norm_smul,p.ne']⟩
  have e : ‖x‖ • θ.val = x := smul_inv_smul₀ p.ne' _
  have eq := (on_wall h θ _ p).mp (by rwa [e])
  exact ⟨θ,by rw [graph,← eq,e]⟩

theorem two_limits (h : ‖y‖ < a/2) (d : Direction) (u χ : ℝ) :
    TendstoUniformly (iterate a y) (graph a y) atTop ∧
    TendstoUniformly (iterate b y) (graph b y) atTop ∧
    range (graph a y) = frontier (ball y a) ∧ range (graph b y) = frontier (ball y b) ∧
    ExteriorWave 1 (ball y a) (w y d u χ) (farSeed y d u χ) ∧
    ExteriorWave 1 (ball y b) (w y d u χ) (farSeed y d u χ) ∧
    ∀ x ∈ range (graph a y) ∪ range (graph b y), Physics.q y d u χ x + w y d u χ x = 0 := by
  have t : ‖y‖ < b/2 := by linarith [boundsA.2,boundsB.1]
  refine ⟨convergence h,convergence t,graph_range h,graph_range t,?_⟩
  rw [graph_range h,graph_range t]
  exact two_spheres y d u χ

end Central
end SingleWave.Physics

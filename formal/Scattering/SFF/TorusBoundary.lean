import SFF.MeridianSurface
import Mathlib.Tactic.FinCases
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open MeasureTheory
namespace Toroidal

variable {M h z : ℝ}

lemma rho_pos (q : 0 < h) (r : h < M) (a : Turn) : 0 < rho M h a := by
  unfold rho
  nlinarith [cs_lower a]

lemma point_level (q : 0 < h) (r : h < M) (z : ℝ) (p : Pair) :
    level M z (point M h z p) = h^2 := by
  rw [point,level_cyl (rho_pos q r p.1),rho]
  linear_combination h^2 * circle_id p.1

lemma area_pos (q : 0 < h) (r : h < M) (p : Pair) : 0 < area M h p :=
  mul_pos (by positivity) (rho_pos q r p.1)

lemma tube_open (M h z : ℝ) : IsOpen (tube axis M h z) :=
  isOpen_lt (level_c M z) continuous_const

theorem point_frontier (q : 0 < h) (r : h < M) (z : ℝ) (p : Pair) :
    point M h z p ∈ frontier (tube axis M h z) := by
  rw [(tube_open M h z).frontier_eq]
  refine ⟨?_,(point_level q r z p).not_lt⟩
  have c : Continuous (fun t => point M t z p) := by unfold point rho;fun_prop
  apply mem_closure_of_tendsto (c.continuousWithinAt (s:=Iio h) (x:=h))
  filter_upwards [self_mem_nhdsWithin,mem_nhdsWithin_of_mem_nhds (lt_mem_nhds q)] with t ht qt
  change t < h at ht
  change 0 < t at qt
  change level M z (point M t z p) < h^2
  rw [point_level qt (ht.trans r)]
  nlinarith

lemma cylindrical (x : Space) (hx : 0 < ‖x - inner ℝ axis.val x • axis.val‖) :
    ∃ b, x = ‖x - inner ℝ axis.val x • axis.val‖ • edir b + inner ℝ axis.val x • axis.val := by
  let u := x - inner ℝ axis.val x • axis.val
  have ux : u 2 = 0 := by simp [u,axis,EuclideanSpace.inner_single_left]
  have eq : (u 0)^2 + (u 1)^2 = ‖u‖^2 := by
    rw [EuclideanSpace.norm_sq_eq]
    simp [Fin.sum_univ_three,ux]
  change 0 < ‖u‖ at hx
  obtain ⟨b,hc,hs⟩ := full_turn (u 0/‖u‖) (u 1/‖u‖) (by
    rw [div_pow,div_pow,← add_div,eq,div_self (by positivity)])
  refine ⟨b,?_⟩
  rw [← sub_eq_iff_eq_add]
  change u = ‖u‖ • edir b
  ext i
  fin_cases i <;> simp [edir,hc,hs,ux,mul_div_cancel₀ _ hx.ne']

theorem boundary_covered (q : 0 < h) (r : h < M) {x : Space} (hx : level M z x = h^2) :
    x ∈ range (point M h z) := by
  let t := inner ℝ axis.val x
  let ρ := ‖x - t • axis.val‖
  change (ρ-M)^2+(t-z)^2=h^2 at hx
  have g : 0 < ρ := by nlinarith [sq_nonneg (t-z)]
  obtain ⟨b,hb⟩ := cylindrical x g
  obtain ⟨a,ha,hd⟩ := full_turn ((ρ-M)/h) ((t-z)/h) (by
    rw [div_pow,div_pow,← add_div,hx,div_self (by positivity)])
  refine ⟨(a,b),?_⟩
  simp only [point,rho,ha,hd,mul_div_cancel₀ _ q.ne',add_sub_cancel]
  exact hb.symm

theorem surface_exact (q : 0 < h) (r : h < M) (z : ℝ) :
    range (point M h z) = frontier (tube axis M h z) := by
  refine Subset.antisymm (range_subset_iff.mpr (point_frontier q r z)) (fun x hx =>
    boundary_covered q r (frontier_lt_subset_eq (level_c M z) continuous_const hx))

end Toroidal
end SingleWave.Physics

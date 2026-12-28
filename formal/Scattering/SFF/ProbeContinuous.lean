import SFF.ComplexMeasure
import SFF.NearSurface
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

variable (L : TestSpace N →ₗ[ℂ] ℂ) {C : ℝ} (c : 0 ≤ C)
    (b : ∀ f : TestSpace N, ‖L f‖ ≤ C * ∫ p, ‖f p‖ ∂turns N)

open Classical in
def probe (x : Space) := if hx : x ∉ frontier D.body then L (rawTest D x hx) else 0
include c b
lemma norm_c : Continuous L := by
  suffices h : ∀ f, ‖L f‖ ≤ (C*((turns N).real univ)) * ‖f‖ from
    (L.mkContinuous _ h).continuous
  intro f
  rw [mul_assoc]
  refine (b f).trans (mul_le_mul_of_nonneg_left ?_ c)
  have t := integral_mono (int_c (turns N) f).norm (integrable_const ‖f‖)
    (fun p => f.norm_coe_le_norm p)
  simpa [integral_const,smul_eq_mul] using t

theorem probe_c (inside : ∀ x ∈ D.body, probe D L x = 0) :
    Continuous (probe D L) := by
  let g (n : ℕ) (x : Space) := L (smoothTest D n x)
  have cg (n : ℕ) : Continuous (g n) := (norm_c L c b).comp (smoothTest D n).continuous
  have e (n : ℕ) (x : Space) (hx : x ∉ frontier D.body) :
      dist (probe D L x) (g n x) ≤ C * (cost D * mass n) := by
    rw [probe,dif_pos hx,dist_eq_norm]
    unfold g
    rw [← map_sub]
    exact (b _).trans (mul_le_mul_of_nonneg_left (distance_est D hx n) c)
  have u : TendstoUniformly g (probe D L) atTop := by
    have k := (mass_vanish.const_mul (cost D)).const_mul C
    rw [mul_zero,mul_zero] at k
    refine Metric.tendstoUniformly_iff.mpr fun ε he => ?_
    filter_upwards [k.eventually (gt_mem_nhds he)] with n hn
    intro x
    by_cases hx : x ∉ frontier D.body
    · exact (e n x hx).trans_lt hn
    have f := not_not.mp hx
    rw [probe,dif_neg hx]
    have j : closure D.body ⊆ {y | dist (0:ℂ) (g n y) ≤ C*(cost D*mass n)} := by
      refine closure_minimal ?_ (isClosed_le (continuous_const.dist (cg n)) continuous_const)
      intro y hy
      have ny : y ∉ frontier D.body := by
        rw [D.body_open.frontier_eq]
        exact fun h => h.2 hy
      change dist (0:ℂ) _ ≤ _
      rw [← inside y hy]
      exact e n y ny
    exact lt_of_le_of_lt (j f.1) hn
  exact u.continuous (Eventually.of_forall cg).frequently

end Duality
end Toroidal
end SingleWave.Physics

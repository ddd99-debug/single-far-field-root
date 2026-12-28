import SFF.SoftSource
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

def factor (i : Fin N) := min 1 (2*reach (D.M i) (D.h i))

lemma positive (i : Fin N) : 0 < factor D i :=
  lt_min one_pos (mul_pos zero_lt_two (reach_pos (D.size i).1 (D.size i).2))

lemma nearest (i : Fin N) (x : Space) :
    ∃ p : Pair, ∀ q : Pair, factor D i * dist q p ≤ dist x (D.surface (i,q)) := by
  have t : Continuous (fun q => dist x (D.surface (i,q))) :=
    continuous_const.dist ((surface_c D).comp (continuous_const.prodMk continuous_id))
  obtain ⟨p,_,h⟩ := isCompact_univ.exists_isMinOn univ_nonempty t.continuousOn
  refine ⟨p,fun q => ?_⟩
  have a : dist x (D.surface (i,p)) ≤ dist x (D.surface (i,q)) := h (mem_univ q)
  have b : 4*reach (D.M i) (D.h i)*dist q p ≤ dist (D.surface (i,q)) (D.surface (i,p)) := by
    rw [dist_eq_norm (D.surface (i,q))]
    exact Singular.lower (D.size i).1 (D.size i).2 (D.z i) q p
  have j := dist_triangle (D.surface (i,q)) x (D.surface (i,p))
  rw [dist_comm _ x] at j
  unfold factor
  refine (mul_le_mul_of_nonneg_right (min_le_right 1 (2*reach (D.M i) (D.h i))) (dist_nonneg (x:=q) (y:=p))).trans ?_
  linarith

def cost (D : ArrayData N) := ∑ i : Fin N, (factor D i * factor D i)⁻¹

lemma distance_est {x : Space} (hx : x ∉ frontier D.body) (n : ℕ) :
    (∫ p, ‖(rawTest D x hx - smoothTest D n x) p‖ ∂turns N) ≤ cost D * mass n := by
  let f := rawTest D x hx - smoothTest D n x
  have c := f.continuous.norm.integrable_of_hasCompactSupport
    (μ:=turns N) (isClosed_tsupport _).isCompact
  unfold turns at c ⊢
  rw [integral_prod _ c,integral_count,cost,Finset.sum_mul]
  refine Finset.sum_le_sum fun i _ => ?_
  obtain ⟨p,b⟩ := nearest D i x
  have t : Integrable (fun q : Pair => ‖f (i,q)‖) ν :=
    (f.continuous.norm.comp (continuous_const.prodMk continuous_id)).integrable_of_hasCompactSupport
      (isClosed_tsupport _).isCompact
  rw [← mass_eq n p,← integral_const_mul]
  apply integral_mono_ae t ((tail_int n _).const_mul _)
  filter_upwards [ae_off p] with q hq
  exact decay (positive D i) (min_le_left ..) (dist_pos.mpr hq) _ _ (b q) n

lemma cost_pos : 0 ≤ cost D :=
  Finset.sum_nonneg fun i _ => (inv_pos.mpr (mul_pos (positive D i) (positive D i))).le

end Duality
end Toroidal
end SingleWave.Physics

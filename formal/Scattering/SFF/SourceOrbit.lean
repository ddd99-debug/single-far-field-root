import SFF.Attainable
import SFF.PointSources
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality

open Metric ArrayData Singular Disk

variable {N : ℕ}
variable (D : ArrayData N)

lemma inside_ring {x : Space} (hx : x ∈ D.body) :
    ∃ r t a, x = cyl r t a ∧ range (cyl r t) ⊆ D.body := by
  obtain ⟨i,h⟩ := mem_iUnion.mp hx
  let t := inner ℝ axis.val x
  let r := ‖x - t • axis.val‖
  change (r-D.M i)^2+(t-D.z i)^2 < D.h i^2 at h
  have hr : 0 < r := by
    have g := D.size i
    by_contra! bad
    nlinarith [g.1,g.2,sq_nonneg (t-D.z i)]
  obtain ⟨a,ha⟩ := cylindrical x hr
  refine ⟨r,t,a,ha,?_⟩
  rintro _ ⟨b,rfl⟩
  refine mem_iUnion.mpr ⟨i,?_⟩
  change level (D.M i) (D.z i) (r • edir b + t • axis.val) < _
  rwa [level_cyl hr]

lemma same_circle (r t s z : ℝ) (a b : Turn) :
    (∫ u, fundamental (cyl s z b) (cyl r t u) ∂μ) =
      ∫ u, fundamental (cyl r t a) (cyl s z u) ∂μ := by
  rw [← integral_add_right_eq_self (μ:=μ) (fun u => fundamental (cyl s z b) (cyl r t u)) (a+b)]
  rw [← integral_neg_eq_self (μ:=μ)
      (fun u => fundamental (cyl s z b) (cyl r t (u+(a+b))))]
  refine integral_congr_ae (.of_forall fun u => ?_)
  have e : dist (cyl s z b) (cyl r t (-u+(a+b))) = dist (cyl r t a) (cyl s z u) := by
    rw [dist_comm,dist_eq_norm,dist_eq_norm]
    have k := cyl_dist r t s z a u (b-u)
    rw [show a+(b-u) = -u+(a+b) by abel,add_sub_cancel] at k
    exact k
  simp only [fundamental,signal,e]

theorem probe_sources {x : Space} (hx : x ∈ D.body) (hf : x ∉ frontier D.body) :
    orbit (rawTest D x hf) ∈ attainable D := by
  obtain ⟨r,t,a,rfl,s⟩ := inside_ring D hx
  have c : Continuous (cyl r t) := by unfold cyl;fun_prop
  refine ⟨_,_,(freely μ (cyl r t) 1 c).restrict s,?_,?_⟩
  · intro R T u b _ _
    rw [exact_pot,exact_pot,same_circle r t R T a b,same_circle r t R T a u]
  rintro ⟨i,u,b⟩
  rw [exact_pot,one_mul,orbit_val]
  exact same_circle r t (rho (D.M i) (D.h i) u) (D.z i + D.h i*sn u) a b

end Duality
end Toroidal
end SingleWave.Physics

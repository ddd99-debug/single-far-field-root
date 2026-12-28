import SFF.RadiiControl
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray

open InnerProductSpace

def meridian (d : Direction) (x : Space) : ℂ :=
  ⟨‖x - (inner ℝ d.val x) • d.val‖,inner ℝ d.val x⟩

def site (R β : ℝ) : ℂ := ⟨R*sin β,-(R*cos β)⟩
def donut (d : Direction) (R β h : ℝ) := tube d (R*sin β) h (-(R*cos β))

lemma meridian_norm (d : Direction) (x : Space) : ‖meridian d x‖ = ‖x‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [Complex.sq_norm,meridian,Complex.normSq_mk,←sq,norm_sub_sq_real,
    real_inner_smul_right,real_inner_comm x d.val,norm_smul,d.property,
    Real.norm_eq_abs,mul_one,sq_abs]
  ring

lemma site_norm {R : ℝ} (p : 0 < R) (β : ℝ) : ‖site R β‖ = R := by
  apply (sq_eq_sq₀ (norm_nonneg _) p.le).mp
  rw [Complex.sq_norm,site,Complex.normSq_mk]
  linear_combination R^2 * sin_sq_add_cos_sq β

lemma donut_iff {d : Direction} {R β h : ℝ} (p : 0 < h) {x : Space} :
    x ∈ donut d R β h ↔ ‖meridian d x - site R β‖ < h := by
  rw [←sq_lt_sq₀ (norm_nonneg _) p.le,Complex.sq_norm,Complex.normSq_apply]
  simp only [donut,tube,mem_ofPred_eq,meridian,site,Complex.sub_re,Complex.sub_im,sq]

lemma within {d : Direction} {R β h : ℝ} (p : 0 < h) (q : 0 < R) {x : Space}
    (hx : x ∈ closure (donut d R β h)) : |‖x‖ - R| ≤ h := by
  have e : closure (donut d R β h) ⊆ {y | |‖y‖ - R| ≤ h} := by
    apply closure_minimal _ (isClosed_le (by fun_prop) continuous_const)
    intro y hy
    have a := (abs_norm_sub_norm_le (meridian d y) (site R β)).trans ((donut_iff p).mp hy).le
    rwa [meridian_norm,site_norm q] at a
  exact e hx

lemma distinct {R S β γ h : ℝ} (p : 0 < h) (q : 0 < R) (t : R+2*h < S) (d : Direction) :
    Disjoint (closure (donut d R β h)) (closure (donut d S γ h)) := by
  apply Set.disjoint_left.mpr
  intro x hx hy
  linarith [(abs_le.mp (within p q hx)).2,(abs_le.mp (within p (by linarith : 0 < S) hy)).1]

lemma bounded (d : Direction) {h : ℝ} (p : 0 < h) (β : ℝ) {N : ℕ} {r : Fin N → ℝ}
    (q : ∀ i, 0 < r i) : Bornology.IsBounded (⋃ i, donut d (r i) β h) := by
  obtain ⟨K,t⟩ := (Set.finite_range r).bddAbove
  refine isBounded_iff_forall_norm_le.mpr ⟨K+h,?_⟩
  intro x hx
  obtain ⟨i,hi⟩ := mem_iUnion.mp hx
  linarith [(abs_le.mp (within p (q i) (subset_closure hi))).2,
    show r i ≤ K from t (mem_range_self i)]

end SingleWave.RingArray

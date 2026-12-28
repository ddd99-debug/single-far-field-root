import SFF.CrossInteraction
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
namespace Singular
abbrev ν : Measure Pair := μ.prod μ

lemma turn_bound (a b : Turn) : dist a b ≤ 1 := by
  rw [dist_eq_norm]
  have t := AddCircle.norm_le_half_period 1 (x:=a-b) one_ne_zero
  norm_num at t
  linarith

lemma square_mass (p : Pair) {r : ℝ} (h : 0 ≤ r) :
    ν.real (closedBall p r) ≤ (2*r)^2 := by
  have hμ : μ = (volume : Measure Turn) := by
    simpa using (AddCircle.volume_eq_smul_haarAddCircle (T:=(1:ℝ))).symm
  have t : closedBall p r = closedBall p.1 r ×ˢ closedBall p.2 r := by
    ext q
    simp [Prod.dist_eq]
  rw [t,ν,measureReal_prod_prod,hμ,Measure.real,Measure.real,
    AddCircle.volume_closedBall,AddCircle.volume_closedBall,
    ENNReal.toReal_ofReal (le_min zero_le_one (by positivity)),← sq]
  exact pow_le_pow_left₀ (le_min zero_le_one (by positivity)) (min_le_right _ _) _

def major (p q : Pair) := (dist q p)⁻¹
def dyad (n : ℕ) := (1/2:ℝ)^n
def band (p : Pair) (n : ℕ) : Set Pair :=
  closedBall p (dyad n) ∩ {q | major p q ≤ (dyad (n+1))⁻¹}

lemma dp (n : ℕ) : 0 < dyad n := by unfold dyad;positivity
lemma cover (p : Pair) : ⋃ n, band p n = univ := by
  refine eq_univ_iff_forall.mpr fun q => mem_iUnion.mpr ?_
  by_cases h : q = p
  · subst q
    exact ⟨0,mem_closedBall_self (dp _).le,by simp [major,dyad]⟩
  · have b : dist q p ≤ 1 := by
      rw [Prod.dist_eq];exact max_le (turn_bound ..) (turn_bound ..)
    obtain ⟨n,hn,he⟩ := exists_nat_pow_near_of_lt_one (dist_pos.mpr h) b
      (by norm_num : (0:ℝ)<1/2) (by norm_num)
    exact ⟨n,he,one_div_le_one_div_of_le (dp (n+1)) hn.le |>
      (fun h => by simpa [one_div,major] using h)⟩

lemma band_bound (p : Pair) (n : ℕ) :
    ∫ q in band p n, ‖major p q‖ ∂ν ≤ 8*dyad n := by
  apply (le_abs_self _).trans
  rw [← Real.norm_eq_abs]
  refine (norm_setIntegral_le_of_norm_le_const (measure_lt_top ν (band p n))
    (C:=(dyad (n+1))⁻¹) ?_).trans ?_
  · intro q hq
    rw [norm_norm,Real.norm_eq_abs,abs_of_nonneg (show 0 ≤ major p q by unfold major;positivity)]
    exact hq.2
  · have b := (measureReal_mono (μ:=ν) (show band p n ⊆ closedBall p (dyad n)
      from inter_subset_left)).trans (square_mass p (dp _).le)
    refine (mul_le_mul_of_nonneg_left b (inv_nonneg.mpr (dp _).le)).trans_eq ?_
    rw [show dyad (n+1) = dyad n * (1/2) by simp [dyad,pow_succ]]
    have := dp n
    field_simp
    ring

theorem integrable (p : Pair) : Integrable (major p) ν := by
  rw [← integrableOn_univ,← cover p]
  apply integrableOn_iUnion_of_summable_integral_norm
  · intro n
    have t : Measurable (major p) := by unfold major;fun_prop
    have g : MeasurableSet (band p n) :=
      measurableSet_closedBall.inter (measurableSet_le t measurable_const)
    refine (integrable_const (μ:=ν.restrict (band p n)) ((dyad (n+1))⁻¹)).mono'
      t.aestronglyMeasurable ?_
    filter_upwards [ae_restrict_mem g] with q hq
    rw [Real.norm_eq_abs,abs_of_nonneg (show 0 ≤ major p q by unfold major;positivity)]
    exact hq.2
  · exact ((summable_geometric_of_lt_one (by norm_num : (0:ℝ)≤1/2) (by norm_num)).mul_left
      8).of_nonneg_of_le (fun _ => integral_nonneg fun _ => norm_nonneg _) (band_bound p)

end Singular
end Toroidal
end SingleWave.Physics

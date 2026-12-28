import SFF.TopForm
noncomputable section
open Set Filter Topology MeasureTheory Module
open scoped Real ContDiff
namespace SingleWave.Degree
variable {X : Type} [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X]

/-- A compactly supported divergence cannot have a single sign with strict
    inequality at an interior point. -/
theorem div_zero {ι : Type} [Fintype ι] (v : ι → X) (a : ι → ℝ) (G : ι → X → ℝ)
    (hG : ∀ i, ContDiff ℝ 1 (G i)) (hc : ∀ i, HasCompactSupport (G i))
    (nn : ∀ x, 0 ≤ ∑ i, a i * fderiv ℝ (G i) x (v i)) (x₀ : X) :
    ∑ i, a i * fderiv ℝ (G i) x₀ (v i) = 0 := by
  let : MeasurableSpace X := borel X
  let : BorelSpace X := ⟨rfl⟩
  let μ : Measure X := Measure.addHaar
  let D i := fun x => fderiv ℝ (G i) x (v i)
  have c : ∀ i, Continuous (D i) :=
    fun i => ((hG i).continuous_fderiv one_ne_zero).clm_apply continuous_const
  have j : ∀ i, Integrable (D i) μ :=
    fun i => (c i).integrable_of_hasCompactSupport ((hc i).fderiv_apply ℝ _)
  have z : ∀ i, ∫ x, D i x ∂μ = 0 := by
    intro i
    have t := integral_mul_fderiv_eq_neg_fderiv_mul_of_integrable
      (μ := μ) (g := G i) (f := fun _ => (1:ℝ)) (v := v i)
      (by simp) (by simp only [one_mul]; exact j i)
      (by simpa using (hG i).continuous.integrable_of_hasCompactSupport (μ := μ) (hc i))
      (fun _ _ => differentiableAt_const _) (fun x _ => (hG i).differentiable one_ne_zero x)
    simpa [D] using t
  by_contra hn
  have pos := integral_pos_of_integrable_nonneg_nonzero (μ := μ)
    (f := fun x => ∑ i, a i * D i x) (x := x₀)
    (continuous_finsetSum _ (fun i _ => continuous_const.mul (c i)))
    (integrable_finsetSum _ (fun i _ => (j i).const_mul _)) nn hn
  rw [integral_finsetSum _ (fun i _ => (j i).const_mul _)] at pos
  simp [integral_const_mul,z] at pos

open Energy

def weight (t : ℝ) := max 0 (t-2) * max 0 (3-t)
lemma band : Band 2 3 weight := by
  refine ⟨by unfold weight; fun_prop,fun s => mul_nonneg (le_max_left ..) (le_max_left ..),?_,?_⟩
  · intro s hs
    simp [weight,max_eq_left (sub_nonpos.mpr hs)]
  · intro s hs
    simp [weight,max_eq_left (sub_nonpos.mpr hs)]

def timeCut := primitive 3 weight

lemma time_smooth : ContDiff ℝ 1 timeCut := by
  rw [contDiff_one_iff_deriv]
  refine ⟨fun x => (band.dprim x).differentiableAt,?_⟩
  rw [show deriv timeCut = fun x => -weight x from funext fun x => (band.dprim x).deriv]
  exact band.cont.neg

def frame (X : Type) [NormedAddCommGroup X] [NormedSpace ℝ X] [FiniteDimensional ℝ X] :
    Fin (finrank ℝ X + 1) → ℝ × X :=
  Fin.cons (1,0) (fun i => (0,B X i))

variable {u : X → ℝ} {F : ℝ × X → X}

def part (u : X → ℝ) (F : ℝ × X → X) (i : Fin (finrank ℝ X + 1)) (z : ℝ × X) :=
  timeCut z.1 * pull u F z (i.removeNth (frame X))

lemma part_smooth (hu : ContDiff ℝ 1 u) (hF : ContDiff ℝ 2 F) (i) :
    ContDiff ℝ 1 (part u F i) :=
  (time_smooth.comp contDiff_fst).mul (pull_smooth hu hF _)

omit [FiniteDimensional ℝ X] in
lemma time_diff (z w : ℝ × X) :
    fderiv ℝ (fun y : ℝ × X => timeCut y.1) z w = -weight z.1 * w.1 := by
  have e := ((band.dprim z.1).comp_hasFDerivAt (f := @Prod.fst ℝ X) (𝕜 := ℝ) z hasFDerivAt_fst).fderiv
  change fderiv ℝ (primitive 3 weight ∘ Prod.fst) z w = _
  simp [e]

lemma mixed (hu : ContDiff ℝ 1 u) (hF : ContDiff ℝ 2 F) (z : ℝ × X) :
    ∑ i : Fin (finrank ℝ X + 1), -((-1:ℝ)^i.val) *
        fderiv ℝ (part u F i) z (frame X i) =
      weight z.1 * pull u F z (fun i => (0,B X i)) := by
  let P := fun i : Fin (finrank ℝ X + 1) => fun x => pull u F x (i.removeNth (frame X))
  have hd (i) : fderiv ℝ (part u F i) z (frame X i) =
      timeCut z.1 * fderiv ℝ (P i) z (frame X i) +
      P i z * (-weight z.1 * (frame X i).1) := by
    change fderiv ℝ ((fun y : ℝ × X => timeCut y.1) * P i) z (frame X i) = _
    rw [fderiv_mul (c := fun y : ℝ × X => timeCut y.1) (d := P i) ((time_smooth.comp contDiff_fst).differentiable one_ne_zero z)
      ((pull_smooth hu hF _).differentiable one_ne_zero z)]
    simp only [add_apply,smul_apply,smul_eq_mul,time_diff]
  simp_rw [hd,mul_add,neg_mul,←mul_assoc, mul_comm ((-1:ℝ)^_ ) (timeCut _)]
  rw [Finset.sum_add_distrib]
  have eq := pull_closed hu hF z (frame X)
  change ∑ i, (-1:ℝ)^i.val * fderiv ℝ (P i) z (frame X i) = 0 at eq
  simp only [Finset.sum_neg_distrib, mul_assoc,←Finset.mul_sum,eq,mul_zero,neg_zero,zero_add]
  rw [Fin.sum_univ_succ]
  simp [P,frame]
  ring

end SingleWave.Degree

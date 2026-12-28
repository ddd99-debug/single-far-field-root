import SFF.DeviceReturn
noncomputable section
open Set Filter Topology MeasureTheory
namespace SingleWave
open Seed

def divisorAt (L : ℝ) (n : ℕ) : ℂ :=
  (Complex.I*4)^n * profile n (-((4*L:ℝ):ℂ)^2)

lemma divisor_lower (L : ℝ) (n : ℕ) : (4:ℝ)^n ≤ ‖divisorAt L n‖ := by
  obtain ⟨b,hb,e⟩ := imaginary n (4*L)
  rw [divisorAt,e,norm_mul,norm_pow,norm_mul,Complex.norm_I,one_mul,
    Complex.norm_real,Real.norm_eq_abs,abs_of_pos (by linarith : 0 < b)]
  norm_num
  exact hb

lemma divisor_live (L : ℝ) (n : ℕ) : divisorAt L n ≠ 0 :=
  norm_pos_iff.mp (lt_of_lt_of_le (by positivity) (divisor_lower L n))

theorem recover {M : ℝ} {φ : ℝ → ℂ} (L : ℝ) (h : ∀ x ∈ Icc (-1:ℝ) 1, ‖φ x‖ ≤ M) :
    ∃! v : Modes, ProjectedTrace L v φ := by
  let f (i : ℕ) := moment φ i / divisorAt L i
  have b (i : ℕ) : ‖f i‖ ≤ Envelope.budget M i := by
    have t : ‖f i‖ * 4^i ≤ (2*i+1:ℝ)*M := by
      apply le_trans (mul_le_mul_of_nonneg_left (divisor_lower L i) (norm_nonneg _))
      rw [← norm_mul,show f i * divisorAt L i = moment φ i from div_mul_cancel₀ _ (divisor_live L i)]
      exact moment_bound h i
    have g := mul_le_mul_of_nonneg_right t (by positivity : 0 ≤ (1/2:ℝ)^i)
    rw [mul_assoc,←mul_pow,show (4:ℝ)*(1/2)=2 by norm_num] at g
    exact (le_mul_of_one_le_right (norm_nonneg _)
      (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2))).trans
      (g.trans_eq (by unfold Envelope.budget;ring))
  have m : Memℓp f 1 := by
    apply (memℓp_gen_iff (p := 1) (by simp)).mpr
    simpa using (Envelope.total M).summable.of_nonneg_of_le (fun i => norm_nonneg (f i)) b
  refine ⟨⟨f,m⟩,fun i => ?_,fun v hv => lp.ext (funext fun i => ?_)⟩
  · change moment φ i = f i * _ * _
    rw [mul_assoc]
    exact (div_mul_cancel₀ _ (divisor_live L i)).symm
  · change v i = moment φ i / divisorAt L i
    exact (eq_div_iff (divisor_live L i)).mpr (by rw [hv i,mul_assoc];rfl)

/-- Data only on the imaginary sphere. Neither a sequence of coefficients
    nor any moment identities are part of the input. -/
structure AngularData (ρ : ℝ) where
  angles : Parameter → ℝ → ℂ
  bounded : ∀ p ∈ Domain ρ annulus, ∀ x ∈ Icc (-1:ℝ) 1, ‖angles p x‖ ≤ ρ/24
  regular : ∀ p ∈ Domain ρ annulus, ContinuousOn (angles p) (Icc (-1:ℝ) 1)
  varies : ∀ x ∈ Icc (-1:ℝ) 1, ContinuousOn (fun p => angles p x) (Domain ρ annulus)

namespace AngularData
variable {ρ : ℝ} (F : AngularData ρ) (L : ℝ)

lemma continuous_moment (i : ℕ) :
    ContinuousOn (fun p => moment (F.angles p) i) (Domain ρ annulus) := by
  unfold moment
  refine continuousOn_const.smul (f := fun _ : Parameter => ((2*(i:ℝ)+1)/2))
    (g := fun p => ∫ x in Icc (-1:ℝ) 1, F.angles p x * leg i x) ?_
  apply continuousOn_of_dominated (F := fun p x => F.angles p x * leg i x) (bound := fun _ => ρ/24)
  · intro p hp
    exact ((F.regular p hp).mul ((Complex.continuous_ofReal.comp
      (leg_cont i)).continuousOn)).integrableOn_Icc.aestronglyMeasurable
  · intro p hp
    filter_upwards [ae_restrict_mem measurableSet_Icc] with x hx
    rw [norm_mul,Complex.norm_real,Real.norm_eq_abs]
    exact (mul_le_of_le_one_right (norm_nonneg _) (leg_bound (abs_le.mpr hx) i)).trans
      (F.bounded p hp x hx)
  · exact integrableOn_const isCompact_Icc.measure_lt_top.ne
  · filter_upwards [ae_restrict_mem measurableSet_Icc] with x hx
    exact (F.varies x hx).mul continuousOn_const

open scoped Classical in
def coeff (p : Parameter) : Modes :=
  if hp : p ∈ Domain ρ annulus then (recover L (F.bounded p hp)).exists.choose else 0

theorem eqn {p} (hp : p ∈ Domain ρ annulus) :
    ProjectedTrace L (F.coeff L p) (F.angles p) := by
  rw [coeff,dif_pos hp]
  exact (recover L (F.bounded p hp)).exists.choose_spec

def family : TraceFamily L ρ where
  value := F.coeff L
  angles := F.angles
  projected := fun _ h => F.eqn L h
  size := F.bounded
  scalar := by
    intro i
    apply ((F.continuous_moment i).div_const (divisorAt L i)).congr
    intro p hp
    exact (eq_div_iff (divisor_live L i)).mpr (by rw [F.eqn L hp i,mul_assoc];rfl)

theorem continuous : ContinuousOn (F.coeff L) (Domain ρ annulus) :=
  Envelope.continuous (fun p hp => (F.eqn L hp).decay (F.bounded p hp)) (F.family L).scalar

end AngularData
end SingleWave

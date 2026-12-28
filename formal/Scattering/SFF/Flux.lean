import SFF.Materials
import Mathlib.Topology.UniformSpace.UniformApproximation
import Mathlib.MeasureTheory.Function.LocallyIntegrable
import Mathlib.MeasureTheory.Integral.Bochner.Basic

/-! The part of the exterior uniqueness argument after the imaginary
    Green identity. Only equality of the measured far fields is needed. -/
noncomputable section
open Set MeasureTheory Filter Topology Complex
open scoped Real ComplexConjugate
namespace SingleWave

local instance : MeasurableSpace Direction := borel Direction
local instance : BorelSpace Direction := ⟨rfl⟩
local instance : CompactSpace Direction := by
  have eq : {v : Space | ‖v‖ = 1} = Metric.sphere 0 1 := by ext; simp
  apply isCompact_iff_compactSpace.mp
  change IsCompact {v : Space | ‖v‖ = 1}
  rw [eq]
  exact isCompact_sphere _ _

variable {k : ℝ} {A : Body} {u v : Wave} {f g : Pattern}

lemma Far.uniform (h : Far k u f) : TendstoUniformly (amplitude k u) f atTop := by
  obtain ⟨C,hC⟩ := h
  rw [Metric.tendstoUniformly_iff]
  intro ε hε
  filter_upwards [hC,eventually_gt_atTop (C/ε),eventually_gt_atTop (0:ℝ)] with r hr hc hp
  intro θ
  rw [dist_eq_norm,norm_sub_rev]
  exact (mul_lt_mul_iff_right₀ hp).mp ((hr θ).trans_lt ((div_lt_iff₀ hε).mp hc))

theorem ExteriorWave.pattern_continuous (h : ExteriorWave k A u f)
    (ha : Bornology.IsBounded A) : Continuous f := by
  apply h.far.uniform.continuous
  apply Eventually.frequently
  filter_upwards [at_infinity ha] with r hr
  have c : Continuous (fun θ : Direction => u (r • θ.val)) :=
    h.trace.comp_continuous (f := fun θ : Direction => r • θ.val)
      (by fun_prop) (fun θ hθ => hr θ (subset_closure hθ))
  exact ((continuous_const (y := Complex.exp (-I * ((k*r : ℝ) : ℂ)))).mul c).const_smul (4*π*r : ℝ)

def radialDeriv (u : Wave) (r : ℝ) (θ : Direction) :=
  fderiv ℝ u (r • θ.val) θ.val

def weightedDeriv (k : ℝ) (u : Wave) (r : ℝ) (θ : Direction) :=
  (4 * π * r : ℝ) • (Complex.exp (-I * ((k*r : ℝ) : ℂ)) * radialDeriv u r θ)

lemma outgoing_norm (k : ℝ) (u : Wave) (r : ℝ) (θ : Direction) :
    ‖weightedDeriv k u r θ - I*k*amplitude k u r θ‖ = 4*π * ‖radiationError k u r θ‖ := by
  let z := Complex.exp (-I * ((k*r : ℝ) : ℂ))
  have eq : weightedDeriv k u r θ - I*k*amplitude k u r θ =
      (4*π:ℝ) • (z * radiationError k u r θ) := by
    simp only [weightedDeriv,amplitude,radialDeriv,z,radiationError,real_smul,ofReal_mul]
    ring
  have hz : ‖z‖ = 1 := by simp [z,Complex.norm_exp]
  rw [eq,norm_smul,norm_mul z,hz,one_mul,Real.norm_eq_abs,abs_of_pos (by positivity)]

def flux (k : ℝ) (u v : Wave) (r : ℝ) (θ : Direction) :=
  (conj (amplitude k u r θ - amplitude k v r θ) *
    (weightedDeriv k u r θ - weightedDeriv k v r θ)).im

theorem flux_eq (k : ℝ) (u v : Wave) (r : ℝ) (θ : Direction) :
    flux k u v r θ = (4*π*r)^2 *
      (conj (u (r • θ.val) - v (r • θ.val)) * (radialDeriv u r θ - radialDeriv v r θ)).im := by
  let z := Complex.exp (-I * ((k*r : ℝ) : ℂ))
  have hz : z * conj z = 1 := by
    rw [Complex.mul_conj,← Complex.sq_norm]
    simp [z,Complex.norm_exp]
  let a : ℂ := (4*π*r:ℝ)
  have ha : conj a = a := conj_ofReal _
  have e (p q s t : ℂ) :
      conj (a*(z*p)-a*(z*q)) * (a*(z*s)-a*(z*t)) =
      ↑((4*π*r:ℝ)^2) * (conj (p-q)*(s-t)) := by
    rw [ofReal_pow]
    change _ = a^2 * _
    simp only [map_sub,map_mul,ha]
    linear_combination (a^2*(conj p-conj q)*(s-t)) * hz
  unfold flux
  simp only [amplitude,weightedDeriv,real_smul]
  rw [e,mul_im,ofReal_re,ofReal_im,zero_mul,add_zero]

lemma flux_control {w p a : ℂ} {ε : ℝ} (hk : 0 < k)
    (he : ‖p - I*k*w‖ < ε) (ha : ‖a-w‖ < ε) :
    k^2 * ‖a‖^2 ≤ 4*k*(conj w * p).im + (2+2*k^2)*ε^2 := by
  have err : -(conj w * (p-I*k*w)).im ≤ ‖w‖*ε := by
    apply (neg_le_abs _).trans
    refine (Complex.abs_im_le_norm _).trans ?_
    rw [norm_mul,norm_conj]
    exact mul_le_mul_of_nonneg_left he.le (norm_nonneg _)
  have e : (conj w * (p-I*k*w)).im = (conj w * p).im - k * ‖w‖^2 := by
    rw [mul_sub,sub_im,show conj w*(I*k*w) = I*k*(w*conj w) by ring,
      Complex.mul_conj,Complex.sq_norm]
    simp
  rw [e] at err
  have core : k^2 * ‖w‖^2 ≤ 2*k*(conj w*p).im + ε^2 := by
    nlinarith only [mul_le_mul_of_nonneg_left err hk.le,sq_nonneg (k*‖w‖-ε)]
  have hh : ‖a‖ ≤ ε + ‖w‖ := (norm_le_norm_sub_add a w).trans
    (add_le_add_left ha.le _)
  have hh' : ‖a‖^2 ≤ 2*ε^2 + 2*‖w‖^2 := by
    nlinarith only [sq_nonneg (ε-‖w‖), pow_le_pow_left₀ (norm_nonneg _) hh 2]
  linarith only [core,mul_le_mul_of_nonneg_left hh' (sq_nonneg k)]

lemma small_outgoing (h : Sommerfeld k u) {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ r in atTop, ∀ θ, ‖weightedDeriv k u r θ - I*k*amplitude k u r θ‖ < ε := by
  have hc : 0 < 4*π := by positivity
  filter_upwards [h _ (div_pos he hc)] with r hr
  intro θ
  rw [outgoing_norm]
  exact (lt_div_iff₀' hc).mp (hr θ)

lemma flux_estimate (hk : 0 < k) (hu : ExteriorWave k A u f) (hv : ExteriorWave k A v g)
    {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ r in atTop, ∀ θ, k^2 * ‖f θ - g θ‖^2 ≤
      4*k*flux k u v r θ + (2+2*k^2)*ε^2 := by
  have e := half_pos he
  filter_upwards [small_outgoing hu.outgoing e,small_outgoing hv.outgoing e,
    Metric.tendstoUniformly_iff.mp hu.far.uniform _ e,
    Metric.tendstoUniformly_iff.mp hv.far.uniform _ e] with r eu ev au av
  intro θ
  apply flux_control (w := amplitude k u r θ - amplitude k v r θ)
    (p := weightedDeriv k u r θ - weightedDeriv k v r θ) hk
  · rw [mul_sub,sub_sub_sub_comm]
    exact (norm_sub_le _ _).trans_lt ((add_lt_add (eu θ) (ev θ)).trans_eq (add_halves ε))
  · rw [sub_sub_sub_comm]
    simp only [dist_eq_norm] at au av
    exact (norm_sub_le _ _).trans_lt ((add_lt_add (au θ) (av θ)).trans_eq (add_halves ε))

/-- GreenProof proves this identity. A single full-support probability
    measure works for all radii and all pairs of solutions. -/
def Green (k : ℝ) (d : Direction) : Prop :=
  ∃ μ : Measure Direction, IsProbabilityMeasure μ ∧ μ.IsOpenPosMeasure ∧
    ∀ A, Admissible A → ∀ u v f g, Solves k d A u f → Solves k d A v g →
      ∀ᶠ r in atTop, Integrable (flux k u v r) μ ∧ (∫ θ, flux k u v r θ ∂μ) = 0

theorem Green.same_pattern {d : Direction} (green : Green k d) (hk : 0 < k)
    (ha : Admissible A) (hu : Solves k d A u f) (hv : Solves k d A v g) : f = g := by
  obtain ⟨μ,prob,pos,h⟩ := green
  let _ : IsProbabilityMeasure μ := prob
  let _ : μ.IsOpenPosMeasure := pos
  let E : Direction → ℝ := fun θ => k^2 * ‖f θ - g θ‖^2
  have ec : Continuous E := by
    have h₁ := hu.1.pattern_continuous ha.bounded
    have h₂ := hv.1.pattern_continuous ha.bounded
    exact continuous_const.mul ((h₁.sub h₂).norm.pow 2)
  have iE : Integrable E μ := ec.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have upper (ε : ℝ) (he : 0 < ε) : (∫ θ, E θ ∂μ) ≤ (2+2*k^2)*ε^2 := by
    obtain ⟨r,⟨ir,zr⟩,ineq⟩ := ((h _ ha _ _ _ _ hu hv).and (flux_estimate hk hu.1 hv.1 he)).exists
    have a := ir.const_mul (4*k)
    have b : Integrable (fun _ : Direction => (2+2*k^2)*ε^2) μ := integrable_const _
    have e := integral_mono iE (a.add b) ineq
    simpa only [Pi.add_apply,integral_add a b,integral_const_mul,zr,mul_zero,
      zero_add,integral_const,probReal_univ,one_smul] using e
  have bound : (∫ θ, E θ ∂μ) ≤ 0 := by
    have lim : Tendsto (fun ε : ℝ => (2+2*k^2)*ε^2) (𝓝[>] 0) (𝓝 0) := by
      have t : Tendsto (fun x : ℝ => x) (𝓝[>] 0) (𝓝 0) :=
        tendsto_id.mono_left nhdsWithin_le_nhds
      simpa using (t.pow 2).const_mul (2+2*k^2)
    exact ge_of_tendsto lim (eventually_mem_nhdsWithin.mono upper)
  funext θ
  by_contra bad
  have nn : 0 ≤ E := fun i => mul_nonneg (sq_nonneg _) (sq_nonneg _)
  have np : E θ ≠ 0 := ne_of_gt (mul_pos (sq_pos_of_pos hk) (sq_pos_of_pos
    (norm_pos_iff.mpr (sub_ne_zero.mpr bad))))
  exact bound.not_gt (integral_pos_of_integrable_nonneg_nonzero ec iE nn np)

theorem Witness.of_green {d : Direction} (w : Witness k d) (hk : 0 < k)
    (green : Green k d) : Counterpair k d := by
  obtain ⟨A,B,C,s,ne,u,f,hu,hv⟩ := w
  exact ⟨A,B,C,s,ne,f, ⟨⟨u,hu⟩,fun _ _ h => green.same_pattern hk s.first h hu⟩,
    ⟨⟨u,hv⟩,fun _ _ h => green.same_pattern hk s.second h hv⟩⟩

end SingleWave

import SFF.SolidZonal
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

abbrev ChartSpace := ℝ × Space
def ray (A : ChartSpace → ℂ) (θ : Direction) (t : ℝ) := A (t,θ.val)
def slopeT (A : ChartSpace → ℂ) (p : ChartSpace) := fderiv ℝ A p (1,0)
def strip (δ : ℝ) := Icc (0:ℝ) δ ×ˢ Metric.sphere (0:Space) 1

structure Chart (u : Wave) (A : ChartSpace → ℂ) (δ : ℝ) : Prop where
  pos : 0 < δ
  smooth : ∀ p ∈ strip δ, ContDiffAt ℝ 1 A p
  deriv : ∀ r : ℝ, δ⁻¹ < r → ∀ θ : Direction, DifferentiableAt ℝ u (r • θ.val)
  eqn : ∀ r : ℝ, δ⁻¹ < r → ∀ θ : Direction,
    u (r • θ.val) = exp (I*r) * (r:ℂ)⁻¹ * ray A θ r⁻¹

variable {u : Wave} {A : ChartSpace → ℂ} {δ : ℝ}

lemma region {t : ℝ} (ht : t ∈ Icc (0:ℝ) δ) (θ : Direction) : (t, θ.val) ∈ strip δ :=
  ⟨ht,by simpa using θ.property⟩

lemma Chart.slope (a : Chart u A δ) {t : ℝ} (ht : t ∈ Icc (0:ℝ) δ) (θ : Direction) :
    HasDerivAt (ray A θ) (slopeT A (t,θ.val)) t := by
  have h := ((a.smooth _ (region ht θ)).differentiableAt (by norm_num)).hasFDerivAt
  exact h.comp_hasDerivAt t ((hasDerivAt_id' t).prodMk (hasDerivAt_const t θ.val))

lemma Chart.bound (a : Chart u A δ) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ θ : Direction, ∀ t ∈ Icc (0:ℝ) δ,
      ‖ray A θ t‖ ≤ M ∧ ‖slopeT A (t,θ.val)‖ ≤ M := by
  have h : IsCompact (strip δ) := isCompact_Icc.prod (isCompact_sphere _ _)
  obtain ⟨C,hC⟩ := h.exists_bound_of_continuousOn
    (f:=A) (fun p hp => (a.smooth p hp).continuousAt.continuousWithinAt)
  obtain ⟨B,hB⟩ := h.exists_bound_of_continuousOn
    (f:=slopeT A) (fun p hp => (((a.smooth p hp).fderiv_right
      (m:=0) (by norm_num)).continuousAt.clm_apply continuousAt_const).continuousWithinAt)
  exact ⟨max 0 (max C B),le_max_left _ _,fun θ t ht =>
    ⟨(hC _ (region ht θ)).trans (le_max_of_le_right (le_max_left _ _)),
     (hB _ (region ht θ)).trans (le_max_of_le_right (le_max_right _ _))⟩⟩

lemma inv_range (d : 0 < δ) {r : ℝ} (h : δ⁻¹ < r) :
    0 < r ∧ r⁻¹ ∈ Icc (0:ℝ) δ := by
  have hr := lt_trans (inv_pos.mpr d) h
  exact ⟨hr,(inv_pos.mpr hr).le,(inv_lt_comm₀ hr d).mpr h |>.le⟩

lemma Chart.error (a : Chart u A δ) {r : ℝ} (h : δ⁻¹ < r) (θ : Direction) :
    radiationError 1 u r θ =
     -exp (I*r) * ((r:ℂ)⁻¹ * ray A θ r⁻¹ + ((r:ℂ)⁻¹)^2 * slopeT A (r⁻¹,θ.val)) := by
  obtain ⟨hr,ht⟩ := inv_range a.pos h
  have hh := ((a.deriv r h θ).hasFDerivAt.comp_hasDerivAt r
    ((hasDerivAt_id' r).smul_const θ.val))
  rw [one_smul] at hh
  have dd := (((hasDerivAt_id' r).ofReal_comp.const_mul I).cexp.mul
    ((hasDerivAt_id' r).ofReal_comp.inv (ofReal_ne_zero.mpr hr.ne'))).mul
      ((a.slope ht θ).scomp r ((hasDerivAt_id' r).inv hr.ne'))
  have eq := dd.congr_of_eventuallyEq (f₁:=fun s : ℝ => u (s • θ.val))
    (by filter_upwards [lt_mem_nhds h] with s hs; exact a.eqn s hs θ)
  unfold radiationError
  rw [hh.unique eq,a.eqn r h θ]
  simp only [Function.comp_apply,Pi.inv_apply,Pi.mul_apply,ofReal_one,real_smul,ofReal_div,ofReal_neg,ofReal_pow]
  have := ofReal_ne_zero.mpr hr.ne'
  field_simp
  ring


theorem Chart.outgoing (a : Chart u A δ) : Sommerfeld 1 u := by
  obtain ⟨M,hM,b⟩ := a.bound
  intro ε he
  filter_upwards [eventually_gt_atTop δ⁻¹, eventually_gt_atTop (2*M/ε),
    eventually_gt_atTop (1:ℝ)] with r hr hc h1
  intro θ
  obtain ⟨p,h⟩ := inv_range a.pos hr
  obtain ⟨hA,hB⟩ := b θ _ h
  rw [a.error hr,norm_mul,norm_neg,mul_comm I, norm_exp_ofReal_mul_I,one_mul]
  refine (norm_add_le _ _).trans_lt ?_
  rw [norm_mul,norm_mul,norm_pow,norm_inv,norm_real,Real.norm_eq_abs,abs_of_pos p]
  have hp := inv_pos.mpr p
  have lt := (div_lt_iff₀ he).mp hc
  calc
    _ ≤ r⁻¹ * M + r⁻¹ * M := add_le_add (mul_le_mul_of_nonneg_left hA hp.le)
      (mul_le_mul (pow_le_of_le_one hp.le (inv_le_one_of_one_le₀ h1.le) (by decide : 2 ≠ 0))
        hB (norm_nonneg _) hp.le)
    _ = 2 * M / r := by ring
    _ < ε := (div_lt_iff₀ p).mpr (by linarith)

def patternAt (A : ChartSpace → ℂ) : Pattern := fun θ => (4*Real.pi:ℝ) • ray A θ 0

theorem Chart.far (a : Chart u A δ) : Far 1 u (patternAt A) := by
  obtain ⟨M,_,b⟩ := a.bound
  refine ⟨4*Real.pi*M,?_⟩
  filter_upwards [eventually_gt_atTop δ⁻¹] with r hr
  intro θ
  obtain ⟨p,h⟩ := inv_range a.pos hr
  have he : amplitude 1 u r θ - patternAt A θ =
      (4*Real.pi:ℝ) • (ray A θ r⁻¹ - ray A θ 0) := by
    simp only [amplitude,patternAt,a.eqn r hr θ,one_mul,neg_mul,exp_neg,real_smul,ofReal_mul]
    have := exp_ne_zero (I*r)
    have := ofReal_ne_zero.mpr p.ne'
    field_simp
  have hh := (convex_Icc (0:ℝ) δ).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f:=ray A θ) (f':=fun t => slopeT A (t,θ.val))
    (fun t ht => (a.slope ht θ).hasDerivWithinAt) (fun t ht => (b θ t ht).2)
    (left_mem_Icc.mpr a.pos.le) h
  rw [sub_zero,Real.norm_eq_abs,abs_of_nonneg h.1] at hh
  rw [he,norm_smul,Real.norm_eq_abs,abs_of_pos (by positivity : 0 < 4*Real.pi)]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hh
    (by positivity : 0 ≤ 4*Real.pi)) p.le).trans_eq (by field_simp)

end SingleWave.Physics

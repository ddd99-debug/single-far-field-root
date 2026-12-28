import SFF.Current
noncomputable section
open Set Filter Topology MeasureTheory Complex InnerProductSpace Laplacian
open scoped Real ComplexConjugate
namespace SingleWave.Energy

def frame : OrthonormalBasis (Fin 3) ℝ Space := EuclideanSpace.basisFun _ _

def kinetic (w : Wave) (x : Space) := ∑ i, ‖slope w (frame i) x‖^2
def cross (w : Wave) (x : Space) :=
  ∑ i, (current w (frame i) x).re • current w (frame i) x
def shell (φ : Cut) (w : Wave) (x : Space) :=
  ∑ i, fderiv ℝ φ x (frame i) • current w (frame i) x
def div (φ : Cut) (χ : ℝ → ℝ) (w : Wave) (x : Space) :=
  ∑ i, slope (stream φ χ w (frame i)) (frame i) x

lemma cross_pos (w : Wave) (x : Space) : 0 ≤ (cross w x).re := by
  change 0 ≤ reCLM (cross w x)
  rw [cross,map_sum]
  refine Finset.sum_nonneg fun i _ => ?_
  change 0 ≤ (_ • (_:ℂ)).re
  rw [smul_re,smul_eq_mul]
  exact mul_self_nonneg _

lemma cross_bound (w : Wave) (x : Space) : ‖cross w x‖ ≤ val2 w x * kinetic w x := by
  rw [kinetic,Finset.mul_sum,cross]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  rw [norm_smul,Real.norm_eq_abs]
  apply (mul_le_mul_of_nonneg_right (abs_re_le_norm _) (norm_nonneg _)).trans
  rw [← sq,current,norm_mul,norm_conj,mul_pow,val2]

structure Field (k : ℝ) (w : Wave) : Prop where
  cont : Continuous w
  pde : ∀ x, w x ≠ 0 → Helmholtz k w x

/-- A compact test function whose variation stays in the smooth region. -/
structure Test (φ : Cut) (w : Wave) : Prop where
  smooth : ContDiff ℝ 1 φ
  support : HasCompactSupport φ
  positive : ∀ x, 0 ≤ φ x
  regular : ∀ x ∈ tsupport (fderiv ℝ φ), ContDiffAt ℝ 2 w x

structure Mask (χ : ℝ → ℝ) : Prop where
  smooth : ContDiff ℝ 1 χ
  vanish : χ =ᶠ[𝓝 0] fun _ => 0

variable {φ : Cut} {χ : ℝ → ℝ} {w : Wave} {x : Space} {k t : ℝ}

lemma mask_step (ht : 0 < t) : Mask (step t) := by
  refine ⟨step_smooth ht,?_⟩
  filter_upwards [gt_mem_nhds (Real.exp_pos (-2/t))] with u hu
  exact step_small ht (le_of_lt hu)

lemma Mask.square (m : Mask χ) : Mask (fun y => χ y ^ 2) :=
  ⟨m.smooth.pow 2, m.vanish.mono fun y hy => by simp [show χ y = 0 from hy]⟩

lemma stream_near_zero (a : Field k w) (m : Mask χ) (hx : w x = 0) (e : Space) :
    stream φ χ w e =ᶠ[𝓝 x] fun _ => 0 := by
  have h : Tendsto (val2 w) (𝓝 x) (𝓝 0) := by
    have c : Continuous (val2 w) := a.cont.norm.pow 2
    have e : val2 w x = 0 := by simp [val2,hx]
    exact e ▸ c.tendsto x
  filter_upwards [h.eventually m.vanish] with y hy
  simp [stream,show χ (val2 w y) = 0 from hy]

lemma stream_contDiff (a : Field k w) (b : Test φ w) (m : Mask χ) (e : Space) :
    ContDiff ℝ 1 (stream φ χ w e) := by
  rw [contDiff_iff_contDiffAt]
  intro x
  by_cases hx : w x = 0
  · exact (contDiffAt_const (c := (0:ℂ))).congr_of_eventuallyEq (stream_near_zero a m hx e)
  have c := (a.pde x hx).1
  have h : ContDiffAt ℝ 1 (val2 w) x :=
    (c.of_le (show (1:WithTop ℕ∞) ≤ 2 by norm_num)).norm_sq ℝ
  exact (b.smooth.contDiffAt.mul (m.smooth.contDiffAt.comp x h)).smul (current_smooth c _)

lemma div_integral (a : Field k w) (b : Test φ w) (m : Mask χ) :
    Integrable (div φ χ w) ∧ (∫ x, div φ χ w x) = 0 := by
  have hit (i : Fin 3) := integrate_d _ (frame i) (stream_contDiff a b m (frame i))
    (show HasCompactSupport (stream φ χ w (frame i)) from b.support.mul_right.smul_right)
  unfold div
  have he (i) (_ : i ∈ Finset.univ) := (hit i).1
  refine ⟨integrable_finsetSum _ he,?_⟩
  rw [integral_finsetSum _ he]
  exact Finset.sum_eq_zero fun i _ => (hit i).2

lemma sum_diff (h : Helmholtz k w x) :
    (∑ i, ((↑(‖slope w (frame i) x‖^2):ℂ) + conj (w x) * d2 w (frame i) x)) =
      ↑(kinetic w x - k^2 * val2 w x) := by
  have p := h.2
  rw [laplacian_eq_iteratedFDeriv_orthonormalBasis _ frame] at p
  have dd : (∑ i, d2 w (frame i) x) = -(k^2 : ℝ) • w x := by
    simp only [iteratedFDeriv_two_apply, Matrix.cons_val_zero, Matrix.cons_val_one] at p
    rw [neg_smul]
    exact eq_neg_of_add_eq_zero_left p
  rw [Finset.sum_add_distrib,← Finset.mul_sum,dd]
  unfold kinetic val2
  rw [ofReal_sub,ofReal_sum,ofReal_mul,Complex.sq_norm,← Complex.mul_conj,real_smul,ofReal_neg]
  ring

theorem divergence (a : Field k w) (b : Test φ w) (m : Mask χ) (x : Space) :
    div φ χ w x =
      χ (val2 w x) • shell φ w x +
      (φ x * χ (val2 w x)) • ((kinetic w x - k^2 * val2 w x : ℝ) : ℂ) +
      (2 * φ x * deriv χ (val2 w x)) • cross w x := by
  by_cases hx : w x = 0
  · have hz : div φ χ w x = 0 := by
      apply Finset.sum_eq_zero
      intro i _
      unfold slope
      rw [(stream_near_zero (φ := φ) a m hx (frame i)).fderiv_eq]
      simp
    rw [hz, show val2 w x = 0 by simp [val2,hx],m.vanish.eq_of_nhds,
      m.vanish.deriv_eq,deriv_const]
    simp
  have hh := a.pde x hx
  unfold div shell cross
  simp only [diff_stream b.smooth m.smooth hh.1,Finset.sum_add_distrib,
    ← Finset.smul_sum,sum_diff hh]

end SingleWave.Energy

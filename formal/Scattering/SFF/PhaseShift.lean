import SFF.Infinity
import SFF.Multipole
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

def blade : ℕ → ℂ → ℂ
  | 0, _ => -I
  | 1, t => -1-I*t
  | n+2, t => (2*(n:ℂ)+3) * t * blade (n+1) t - blade n t

lemma blade_smooth (n : ℕ) : ContDiff ℝ 1 (blade n) := by
  induction n using Nat.twoStepInduction with
  | zero => exact contDiff_const
  | one => exact contDiff_const.sub (contDiff_const.mul contDiff_id)
  | more n h g => exact ((contDiff_const.mul contDiff_id).mul g).sub h

lemma ric_wave (n : ℕ) (r : ℝ) : ric n r = exp (I*r)*blade n (r:ℂ)⁻¹ := by
  induction n using Nat.twoStepInduction with
  | zero =>
    rw [mul_comm I,exp_mul_I,← ofReal_sin,← ofReal_cos]
    simp only [ric,Seed.F,blade]
    push_cast
    linear_combination (sin (r:ℂ)) * I_sq
  | one =>
    rw [mul_comm I,exp_mul_I,← ofReal_sin,← ofReal_cos]
    simp only [ric,Seed.F,blade]
    push_cast
    linear_combination ((sin (r:ℂ))/r) * I_sq
  | more n h g =>
    rw [blade,mul_sub,← h,mul_left_comm,← g]
    simp only [ric,Seed.F]
    push_cast
    ring

def offset (y : Space) (p : ChartSpace) : Space := p.2 - p.1 • y
def delay (y : Space) (p : ChartSpace) : ℝ :=
  (-2*inner ℝ p.2 y + p.1*‖y‖^2)/(‖offset y p‖+1)
def profile (y : Space) (n : ℕ) (v : Wave) (p : ChartSpace) :=
  exp (I*delay y p) * v (offset y p) *
    blade n (↑(p.1)*(↑‖offset y p‖:ℂ)⁻¹) * ((↑‖offset y p‖:ℂ)⁻¹)^(n+1)

lemma offset_smooth (y : Space) : ContDiff ℝ 1 (offset y) := by unfold offset;fun_prop

lemma profile_smooth (y : Space) (n : ℕ) (v : Wave) (p : ChartSpace)
    (h : offset y p ≠ 0) (c : ContDiffAt ℝ 1 v (offset y p)) :
    ContDiffAt ℝ 1 (profile y n v) p := by
  have g := (offset_smooth y).contDiffAt (x:=p)
  have m := g.norm ℝ h
  have d : ContDiffAt ℝ 1 (delay y) p :=
    ((contDiffAt_const.mul (contDiffAt_snd.inner ℝ contDiffAt_const)).add
      (contDiffAt_fst.mul contDiffAt_const)).div (m.add contDiffAt_const)
       (show ‖offset y p‖ + 1 ≠ 0 by positivity)
  have q := (ofRealCLM.contDiff.contDiffAt.comp p m).inv
    (ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr h))
  exact (((contDiffAt_const.mul (ofRealCLM.contDiff.contDiffAt.comp p d)).cexp.mul
    (c.comp p g)).mul ((blade_smooth n).contDiffAt.comp p
     ((ofRealCLM.contDiff.contDiffAt.comp p contDiffAt_fst).mul q))).mul (q.pow (n+1))

lemma offset_sub (y : Space) {r : ℝ} (p : 0 < r) (v : Space) :
    r • v - y = r • offset y (r⁻¹,v) := by
  simp [offset,smul_sub,smul_inv_smul₀ p.ne']

lemma distance_ray (y : Space) {r : ℝ} (p : 0 < r) (v : Space) :
    R y (r • v) = r * ‖offset y (r⁻¹,v)‖ := by
  rw [R,offset_sub y p,norm_smul,Real.norm_eq_abs,abs_of_pos p]

lemma delay_ray (y : Space) {r : ℝ} (p : 0 < r) (θ : Direction) :
    R y (r • θ.val) = r + delay y (r⁻¹,θ.val) := by
  rw [distance_ray y p,delay]
  have hn := norm_sub_sq_real θ.val (r⁻¹ • y)
  rw [θ.property,norm_smul,Real.norm_eq_abs,abs_of_pos (inv_pos.mpr p),
    real_inner_smul_right] at hn
  change ‖offset y (r⁻¹,θ.val)‖^2 = _ at hn
  rw [← sub_eq_iff_eq_add',eq_div_iff (by positivity : ‖offset y (r⁻¹,θ.val)‖+1 ≠ 0)]
  simp only
  field_simp at hn ⊢
  nlinarith


lemma offset_ne {y : Space} {p : ChartSpace} {δ : ℝ} (hy : δ*‖y‖ < 1)
    (hp : p ∈ strip δ) : offset y p ≠ 0 := by
  have h₂ : ‖p.2‖ = 1 := by simpa using hp.2
  intro h
  have e : p.2 = p.1 • y := sub_eq_zero.mp h
  rw [e,norm_smul,Real.norm_eq_abs,abs_of_nonneg hp.1.1] at h₂
  exact hy.not_ge (h₂ ▸ mul_le_mul_of_nonneg_right hp.1.2 (norm_nonneg y) :
    1 ≤ δ*‖y‖)

lemma ray_off {y : Space} {r : ℝ} (h : ‖y‖ < r) (θ : Direction) : r • θ.val ≠ y := by
  intro he
  have hr := lt_of_le_of_lt (norm_nonneg _) h
  have t := congrArg norm he
  rw [norm_smul,Real.norm_eq_abs,abs_of_pos hr,θ.property,mul_one] at t
  exact h.ne t.symm

end SingleWave.Physics

import SFF.PhaseShift
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

def scale (B : ℝ) := (B+1)⁻¹

lemma scale_pos {B : ℝ} (b : 0 ≤ B) : 0 < scale B := by unfold scale; positivity

lemma scale_bound {B : ℝ} {y : Space} (b : ‖y‖ ≤ B) : scale B * ‖y‖ < 1 := by
  have := (norm_nonneg _).trans b
  rw [scale,inv_mul_lt_iff₀ (by positivity : 0 < B+1)]
  linarith

lemma scale_lt {B r : ℝ} {y : Space} (b : ‖y‖ ≤ B) (h : (scale B)⁻¹ < r) : ‖y‖ < r := by
  rw [scale,inv_inv] at h
  linarith

structure Zonal (y : Space) (n : ℕ) (u v : Wave) : Prop where
  near : Solid y n u
  base : Solid 0 n v
  dilation : ∀ (r : ℝ), 0 < r → ∀ x : Space, u (r • x) =
    (r:ℂ)^n * v (offset y (r⁻¹,x))

lemma zonal₀ (y : Space) : Zonal y 0 unitMode unitMode :=
  ⟨solid_zero _,solid_zero _,fun r _ x => by simp [unitMode]⟩

lemma zonal₁ (y d : Space) : Zonal y 1 (axial y d) (axial 0 d) := by
  refine ⟨solid_linear _ _,solid_linear _ _,fun r p x => ?_⟩
  simp [axial,offset_sub y p,real_inner_smul_right]

lemma zonal₃ (y : Space) (d : Direction) : Zonal y 3 (third y d) (third 0 d) := by
  refine ⟨solid_three _ _,solid_three _ _,fun r p x => ?_⟩
  simp only [third,Pi.smul_apply,Pi.mul_apply,Pi.sub_apply,smul_eq_mul,axial,square,
    sub_zero,offset_sub y p,real_inner_smul_left,real_inner_smul_right]
  push_cast
  ring

variable {n : ℕ} {y : Space} {u v : Wave}

lemma Zonal.ray_value (z : Zonal y n u v) {r : ℝ} (h : ‖y‖ < r) (θ : Direction) :
    multipole y n u (r • θ.val) = exp (I*r) * (r:ℂ)⁻¹ * ray (profile y n v) θ r⁻¹ := by
  have p := lt_of_le_of_lt (norm_nonneg y) h
  change u _ * (ric n (R y _) / (R y _:ℂ)^(n+1)) = _
  rw [z.dilation r p,ric_wave]
  conv_lhs => enter [2,1,1]; rw [delay_ray y p,ofReal_add,mul_add,exp_add]
  rw [distance_ray y p]
  simp only [ray,profile,ofReal_mul,ofReal_inv,mul_inv,mul_pow,pow_succ]
  have := ofReal_ne_zero.mpr p.ne'
  field_simp
  ring

lemma Zonal.chart (z : Zonal y n u v) {B : ℝ} (b : ‖y‖ ≤ B) :
    Chart (multipole y n u) (profile y n v) (scale B) := by
  refine ⟨scale_pos ((norm_nonneg _).trans b),fun p hp =>
    profile_smooth _ _ _ _ (offset_ne (scale_bound b) hp) ((z.base.smooth _).of_le (by norm_num)),
    fun r hr θ => ?_,fun r hr θ => z.ray_value (scale_lt b hr) θ⟩
  exact (multipole_pde z.near (ray_off (scale_lt b hr) θ)).1.differentiableAt (by norm_num)

lemma Zonal.exterior (z : Zonal y n u v) :
    ExteriorWave 1 {y} (multipole y n u) (patternAt (profile y n v)) := by
  have a := z.chart (le_refl _)
  refine ⟨fun x hx => (multipole_pde z.near (show x ≠ y from hx)).1.continuousAt.continuousWithinAt,
    fun x hx => multipole_pde z.near ?_,a.outgoing,a.far⟩
  exact fun e => hx (subset_closure (mem_singleton_iff.mpr e))

lemma Zonal.far_value (z : Zonal y n u v) (θ : Direction) :
    patternAt (profile y n v) θ = (4*Real.pi:ℝ) •
      (exp (-I*(inner ℝ θ.val y:ℂ)) * v θ.val * blade n 0) := by
  have _ := z.near
  simp [patternAt,ray,profile,offset,delay,θ.property]
  ring_nf
  simp

end SingleWave.Physics

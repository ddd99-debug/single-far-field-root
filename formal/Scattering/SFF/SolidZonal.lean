import SFF.RadialLift
import SFF.Seed
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

structure Solid (y : Space) (n : ℕ) (u : Wave) : Prop where
  smooth : ∀ x, ContDiffAt ℝ 2 u x
  harmonic : ∀ x, Δ u x = 0
  euler : ∀ x, x ≠ y → dot u (radial y) x = n * u x / radial y x

def unitMode : Wave := fun _ => 1
lemma solid_zero (y : Space) : Solid y 0 unitMode := by
  refine ⟨fun _ => contDiffAt_const,fun x => ?_,fun x _ => ?_⟩
  · unfold unitMode; simp
  · unfold unitMode; simp [dot,Energy.slope]

lemma solid_linear (y d : Space) : Solid y 1 (axial y d) :=
  ⟨axial_c y d,axial_lap y d,fun x hx => by rw [mixed hx];simp⟩

def square (y : Space) : Wave := fun x => (inner ℝ (x-y) (x-y):ℂ)
lemma square_eq (y : Space) : square y = radial y*radial y := by
  funext x
  rw [Pi.mul_apply,←sq,radial_square]
  rfl

lemma square_c (y x : Space) : ContDiffAt ℝ 2 (square y) x :=
  ofRealCLM.contDiff.contDiffAt.comp x
    ((contDiffAt_id.sub contDiffAt_const).inner ℝ (contDiffAt_id.sub contDiffAt_const))

lemma square_d (y x e : Space) : slope (square y) e x = 2*(inner ℝ (x-y) e:ℂ) := by
  have h := ((hasFDerivAt_id x).sub_const y).norm_sq
  have eq : square y = ofRealCLM ∘ (fun z => ‖id z-y‖^2) := by
    funext z
    rw [square,real_inner_self_eq_norm_sq]
    rfl
  rw [eq,Energy.slope, ((ofRealCLM.hasFDerivAt (x := ‖id x-y‖^2)).comp x h).fderiv]
  simp [two_smul,two_mul,inner_sub_left]

lemma square_lap (y x : Space) : Δ (square y) x = 6 := by
  have h (v : Space) : d2 (square y) v x = 2*(inner ℝ v v:ℂ) := by
    have f : slope (square y) v = (2:ℂ) • axial y v := by
      funext z
      rw [square_d,Pi.smul_apply,smul_eq_mul,axial,real_inner_comm v]
    rw [←slope_slope (square_c y x),f,Energy.slope,
      fderiv_const_smul ((axial_c y v x).differentiableAt (by norm_num)),smul_apply,smul_eq_mul]
    exact congrArg _ (axial_d y v x v)
  rw [lap]
  simp only [h,real_inner_self_eq_norm_sq,frame.orthonormal.1,one_pow,ofReal_one,
    mul_one,Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  norm_num

lemma square_mixed (y d x : Space) : dot (square y) (axial y d) x = 2*axial y d x := by
  simp only [dot,square_d,axial_d,mul_assoc,←Finset.mul_sum,contracted,axial]
  rw [real_inner_comm d]

lemma linear_pair (y x : Space) (d : Direction) :
    dot (axial y d.val) (axial y d.val) x = 1 := by
  rw [axial_pair,real_inner_self_eq_norm_sq,d.property]
  simp

def third (y : Space) (d : Direction) : Wave :=
  (5/2:ℂ) • (axial y d.val * axial y d.val * axial y d.val)
    - (3/2:ℂ) • (square y * axial y d.val)

lemma third_smooth (y : Space) (d : Direction) (x : Space) : ContDiffAt ℝ 2 (third y d) x := by
  have b := axial_c y d.val x
  exact (((b.mul b).mul b).const_smul (5/2:ℂ)).sub (((square_c y x).mul b).const_smul (3/2:ℂ))

lemma third_lap (y : Space) (d : Direction) (x : Space) : Δ (third y d) x = 0 := by
  let t := axial y d.val
  have b : ContDiffAt ℝ 2 t x := axial_c y d.val x
  have bb : ContDiffAt ℝ 2 (t*t) x := b.mul b
  have f : ContDiffAt ℝ 2 (t*t*t) x := bb.mul b
  have g : ContDiffAt ℝ 2 (square y*t) x := (square_c y x).mul b
  have s := b.differentiableAt (by norm_num)
  have e : Δ t x = 0 := axial_lap y d.val x
  have u : dot t t x = 1 := linear_pair y x d
  change Δ ((5/2:ℂ) • (t*t*t) - (3/2:ℂ) • (square y*t)) x = _
  have l : ContDiffAt ℝ 2 ((5/2:ℂ) • (t*t*t)) x := f.const_smul (5/2:ℂ)
  have r : ContDiffAt ℝ 2 ((3/2:ℂ) • (square y*t)) x := g.const_smul (3/2:ℂ)
  rw [l.laplacian_sub r,laplacian_smul _ f,laplacian_smul _ g,
    smul_eq_mul,smul_eq_mul,
    lap_mul bb b,lap_mul b b,lap_mul (square_c y x) b,dot_mul s s,e,u,square_lap]
  unfold t
  rw [square_mixed]
  ring


lemma third_euler (y : Space) (d : Direction) (x : Space) (hx : x ≠ y) :
    dot (third y d) (radial y) x = (3:ℂ)*third y d x / radial y x := by
  let t := axial y d.val
  have h := (axial_c y d.val x).differentiableAt (by norm_num)
  have a : DifferentiableAt ℝ (t*t*t) x := (h.mul h).mul h
  have q := (square_c y x).differentiableAt (by norm_num)
  have b : DifferentiableAt ℝ (square y*t) x := q.mul h
  have u : DifferentiableAt ℝ ((5/2:ℂ) • (t*t*t)) x := a.const_smul (5/2:ℂ)
  have v : DifferentiableAt ℝ ((3/2:ℂ) • (square y*t)) x := b.const_smul (3/2:ℂ)
  have e : dot (third y d) (radial y) x =
      5/2*dot (t*t*t) (radial y) x - 3/2*dot (square y*t) (radial y) x := by
    simp only [dot,Finset.mul_sum,←Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [third,Energy.slope,fderiv_sub u v,fderiv_const_smul a,fderiv_const_smul b]
    simp only [sub_apply,smul_apply,smul_eq_mul,t,Energy.slope]
    ring
  have hh : DifferentiableAt ℝ (t*t) x := h.mul h
  rw [e,dot_mul hh h,dot_mul h h,dot_mul q h,mixed hx]
  have w := (radial_c hx).differentiableAt (by norm_num)
  rw [third,square_eq,dot_mul w w,unit_radial hx]
  simp only [t,Pi.mul_apply,Pi.sub_apply,Pi.smul_apply,smul_eq_mul]
  have pos := rn' hx
  field_simp
  ring

lemma solid_three (y : Space) (d : Direction) : Solid y 3 (third y d) :=
  ⟨third_smooth y d,third_lap y d,fun x hx => by simpa using third_euler y d x hx⟩

end SingleWave.Physics

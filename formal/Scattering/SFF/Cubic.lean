import SFF.CircleLogs
noncomputable section
open Set Filter Topology Complex
open scoped Real ComplexConjugate
namespace SingleWave.CircleModel

/-- On the imaginary axis the last coordinate is
    y (y²-a²)/(2 a²), with a = 17/200. Its derivative is one at ±a. -/
def shift (y : ℝ) := (40000*y^3-867*y)/578
def cubic (z : ℂ) := z + shift z.im • I

lemma re (z : ℂ) : (cubic z).re = z.re := by simp [cubic]
lemma im (z : ℂ) : (cubic z).im = z.im * ((40000*z.im^2-289)/578) := by
  rw [cubic,add_im,smul_im,I_im,smul_eq_mul]
  unfold shift
  ring

lemma radial (z : ℂ) (h : z.re = 0) : z.im^2 = ‖z‖^2 := by
  rw [Complex.sq_norm,normSq_apply,h]
  ring

lemma jac_one {z : ℂ} (hz : z ∈ annulus) (h : cubic z = 0) :
    HasDerivAt shift 0 z.im := by
  have hr : z.re = 0 := (re z).symm.trans (congrArg Complex.re h)
  have hi : z.im ≠ 0 := by
    intro e
    exact nonzero hz (Complex.ext hr e)
  have eq : z.im * ((40000*z.im^2-289)/578) = 0 :=
    (im z).symm.trans (congrArg Complex.im h)
  have he := (mul_eq_zero.mp eq).resolve_left hi
  have d := hasDerivAt_id' z.im
  have h' := (((d.pow 3).const_mul 40000).sub (d.const_mul 867)).div_const 578
  have er : (0:ℝ) = (40000 * ((↑(3:ℕ):ℝ) * z.im ^ (3-1) * 1) - 867 * 1) / 578 := by
    norm_num only [Nat.reduceSub, Nat.cast_ofNat]
    linear_combination -3 * he
  rw [er]
  exact h'

variable {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]

def model (p : V × ℂ) := p + shift p.2.im • ((0,I) : V × ℂ)

lemma model_pair (p : V × ℂ) : model p = (p.1,cubic p.2) := by
  apply Prod.ext
  · simp [model]
  · rfl

lemma model_c2 : ContDiff ℝ 2 (model (V := V)) := by
  have c : ContDiff ℝ 2 shift := by unfold shift; fun_prop
  exact contDiff_id.add ((c.comp (Complex.imCLM.contDiff.comp contDiff_snd)).smul contDiff_const)

lemma model_id {ρ : ℝ} (p : V × ℂ) (hp : p ∈ zone V ρ) (e : model p = 0) :
    HasFDerivAt model (ContinuousLinearMap.id ℝ (V × ℂ)) p := by
  rw [model_pair] at e
  have d := jac_one hp.2 (congrArg Prod.snd e)
  have j : DifferentiableAt ℝ (fun q : V × ℂ => q.2.im) p := by fun_prop
  have dj := d.comp_hasFDerivAt (𝕜 := ℝ) (f := fun q : V × ℂ => q.2.im) p j.hasFDerivAt
  have h := (hasFDerivAt_id (𝕜 := ℝ) p).add (dj.smul_const ((0,I) : V × ℂ))
  change HasFDerivAt (id + fun y : V × ℂ => (shift ∘ fun q : V × ℂ => q.2.im) y • ((0,I) : V × ℂ)) _ p
  simpa only [zero_smul,ContinuousLinearMap.zero_smulRight,add_zero] using h

lemma model_root {ρ : ℝ} (h : 0 < ρ) : ∃ p ∈ zone V ρ, model p = 0 := by
  let z : ℂ := ⟨0,17/200⟩
  have hn : ‖z‖ = 17/200 := by
    have he := radial z rfl
    dsimp only [z] at he ⊢
    nlinarith [norm_nonneg z]
  refine ⟨(0,z),⟨by simpa using h.le,?_⟩,?_⟩
  · change ‖z‖ ∈ parameter
    rw [hn]
    norm_num [parameter]
  rw [model_pair]
  have e : cubic z = 0 := by
    apply Complex.ext
    · rw [re];rfl
    · rw [im];norm_num [z]
  exact Prod.ext rfl e

/-- The straight segment from the corresponding unit-degree boundary
    map to the conjugate model never meets zero. -/
lemma segment {z : ℂ} {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1) {a : ℂ}
    (side : (‖z‖ = 2/25 ∧ a = z) ∨ (‖z‖ = 9/100 ∧ a = conj z)) :
    (1-(s:ℂ))*a + s * conj (cubic z) ≠ 0 := by
  intro h
  have ha : a.re = z.re := by rcases side with ⟨_,rfl⟩|⟨_,rfl⟩ <;> simp
  have hr := congrArg Complex.re h
  simp [ha,re] at hr
  have hz : z.re = 0 := by linarith
  have hi := congrArg Complex.im h
  simp [im,radial z hz] at hi
  have sq := radial z hz
  rcases side with ⟨hn,eq⟩|⟨hn,eq⟩ <;> rw [eq] at hi
  · rw [hn] at sq hi
    have nz : z.im ≠ 0 := by intro hh;rw [hh] at sq;norm_num at sq
    apply mul_ne_zero nz (show (1-s+s*33/578) ≠ 0 by linarith [hs.1,hs.2])
    linarith
  · rw [hn] at sq hi
    simp only [conj_im] at hi
    have nz : z.im ≠ 0 := by intro hh;rw [hh] at sq;norm_num at sq
    apply mul_ne_zero nz (show (1-s+s*35/578) ≠ 0 by linarith [hs.1,hs.2])
    linarith

end SingleWave.CircleModel

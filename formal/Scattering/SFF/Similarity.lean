import SFF.Geometry
import Mathlib.Analysis.InnerProductSpace.Projection.Reflection
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

/-! Pullback by x ↦ k Q x. The isometry Q sends the prescribed direction
    to the normalized one. No differentiability of the far-field error is used. -/
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian
open scoped RealInnerProductSpace
namespace SingleWave

abbrev Orthogonal := Space ≃ₗᵢ[ℝ] Space

theorem align (d e : Direction) : ∃ Q : Orthogonal, Q d.val = e.val :=
  ⟨(ℝ ∙ (d.val - e.val))ᗮ.reflection,
    Submodule.reflection_sub (d.property.trans e.property.symm)⟩

variable (Q : Orthogonal) {k : ℝ} (hk : 0 < k)

def change : Space ≃L[ℝ] Space :=
  Q.toContinuousLinearEquiv.trans (ContinuousLinearEquiv.smulLeft (R₁ := ℝ) (Units.mk0 k hk.ne'))

def turn (θ : Direction) : Direction := ⟨Q θ.val, (Q.norm_map _).trans θ.property⟩

def farPull (f : Pattern) : Pattern := fun θ => k⁻¹ • f (turn Q θ)

lemma change_apply (x : Space) : change Q hk x = k • Q x := rfl

lemma change_norm (x : Space) : ‖change Q hk x‖ = k * ‖x‖ := by
  rw [change_apply, norm_smul, Q.norm_map, Real.norm_eq_abs, abs_of_pos hk]

lemma change_ray (r : ℝ) (θ : Direction) :
    change Q hk (r • θ.val) = (k*r) • (turn Q θ).val := by
  rw [change_apply, map_smul, smul_smul]
  rfl

lemma change_incident {d e : Direction} (h : Q d.val = e.val) (x : Space) :
    plane 1 e (change Q hk x) = plane k d x := by
  simp only [plane, change_apply, ← h, real_inner_smul_right, Q.inner_map_map, one_mul]

lemma change_laplacian (u : Wave) (x : Space) :
    Δ (u ∘ change Q hk) x = (k^2 : ℝ) • Δ u (change Q hk x) := by
  let E := change Q hk
  let b := stdOrthonormalBasis ℝ Space
  have chain := E.iteratedFDerivWithin_comp_right u uniqueDiffOn_univ (mem_univ (E x)) 2
  simp only [preimage_univ, iteratedFDerivWithin_univ] at chain
  change Δ (u ∘ E) x = (k^2 : ℝ) • Δ u (E x)
  rw [laplacian_eq_iteratedFDeriv_orthonormalBasis _ b,
    laplacian_eq_iteratedFDeriv_orthonormalBasis _ (b.map Q)]
  simp only [Finset.smul_sum, chain, ContinuousMultilinearMap.compContinuousLinearMap_apply,
    OrthonormalBasis.map_apply]
  refine Finset.sum_congr rfl fun i _ => ?_
  let F := iteratedFDeriv ℝ 2 u (E x)
  have m := F.map_smul_univ (fun _ : Fin 2 => k) ![Q (b i), Q (b i)]
  rw [Fin.prod_univ_two, ← sq] at m
  rw [← m]
  congr 1
  funext j
  fin_cases j <;> rfl

theorem Helmholtz.pull {u : Wave} {x : Space} (h : Helmholtz 1 u (change Q hk x)) :
    Helmholtz k (u ∘ change Q hk) x := by
  obtain ⟨du,eq⟩ := h
  refine ⟨du.comp x (change Q hk).contDiff.contDiffAt, ?_⟩
  rw [change_laplacian, Function.comp_apply, ← smul_add]
  simp only [one_pow, one_smul] at eq
  rw [eq, smul_zero]

lemma change_radiation (u : Wave) (r : ℝ) (θ : Direction) :
    radiationError k (u ∘ change Q hk) r θ = radiationError 1 u (k*r) (turn Q θ) := by
  simp only [radiationError, (change Q hk).comp_right_fderiv, Function.comp_apply,
    ContinuousLinearMap.comp_apply, ContinuousLinearEquiv.coe_coe, map_smul,
    change_apply Q hk θ.val, smul_comm r k, smul_smul, turn, Complex.real_smul, Complex.ofReal_mul,
    Complex.ofReal_one]
  ring

lemma change_amplitude (u : Wave) (r : ℝ) (θ : Direction) :
    amplitude k (u ∘ change Q hk) r θ = k⁻¹ • amplitude 1 u (k*r) (turn Q θ) := by
  simp only [amplitude, one_mul, Function.comp_apply, change_ray, smul_smul]
  congr 1
  field_simp

theorem Far.pull {u : Wave} {f : Pattern} (h : Far 1 u f) :
    Far k (u ∘ change Q hk) (farPull (k := k) Q f) := by
  obtain ⟨C,hC⟩ := h
  refine ⟨C / k^2, ?_⟩
  have t : Tendsto (fun r : ℝ => k*r) atTop atTop := tendsto_id.const_mul_atTop hk
  filter_upwards [t.eventually hC] with r hr
  intro θ
  rw [change_amplitude, farPull, ← smul_sub, norm_smul,
    Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hk)]
  refine (le_div_iff₀ (sq_pos_of_pos hk)).mpr ?_
  specialize hr (turn Q θ)
  rw [show ∀ a : ℝ, r * (k⁻¹ * a) * k ^ 2 = k * r * a by intro a; field_simp]
  exact hr

lemma change_frontier (A : Body) :
    (change Q hk) ⁻¹' frontier A = frontier ((change Q hk) ⁻¹' A) :=
  (change Q hk).toHomeomorph.preimage_frontier A

lemma change_closure (A : Body) :
    (change Q hk) ⁻¹' closure A = closure ((change Q hk) ⁻¹' A) :=
  (change Q hk).toHomeomorph.preimage_closure A

lemma change_ext (A : Body) :
    (change Q hk) ⁻¹' Exterior A = Exterior ((change Q hk) ⁻¹' A) := by
  rw [Exterior, Exterior, preimage_compl, change_closure]

theorem ExteriorWave.pull {u : Wave} {f : Pattern} {A : Body} (h : ExteriorWave 1 A u f) :
    ExteriorWave k (change Q hk ⁻¹' A) (u ∘ change Q hk) (farPull (k := k) Q f) := by
  refine ⟨h.trace.comp (change Q hk).continuous.continuousOn (fun _ hx => hx), ?_, ?_,
    h.far.pull Q hk⟩
  · intro x hx
    rw [← change_ext] at hx
    exact Helmholtz.pull Q hk (h.pde _ hx)
  · intro ε hε
    have t : Tendsto (fun r : ℝ => k*r) atTop atTop := tendsto_id.const_mul_atTop hk
    filter_upwards [t.eventually (h.outgoing ε hε)] with r hr
    intro θ
    rw [change_radiation]
    exact hr (turn Q θ)

theorem Solves.pull {d e : Direction} (he : Q d.val = e.val)
    {u : Wave} {f : Pattern} {A : Body} (h : Solves 1 e A u f) :
    Solves k d (change Q hk ⁻¹' A) (u ∘ change Q hk) (farPull (k := k) Q f) := by
  refine ⟨h.1.pull Q hk, ?_⟩
  intro x hx
  rw [← change_frontier] at hx
  rw [← change_incident Q hk he]
  exact h.2 _ hx

end SingleWave

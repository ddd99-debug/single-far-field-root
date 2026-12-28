import SFF.OuterLevel
import Mathlib.LinearAlgebra.Complex.FiniteDimensional
noncomputable section
open Set Metric InnerProductSpace Module Filter Topology
open scoped InnerProductSpace
namespace SingleWave.RingArray

abbrev transversePlane (d : Direction) := ↥(ℝ ∙ d.val)ᗮ

lemma rank_plane (d : Direction) : 1 < Module.rank ℝ (transversePlane d) := by
  let _ : Fact (finrank ℝ Space = 2+1) := ⟨by simp [Space]⟩
  have j : d.val ≠ 0 := norm_ne_zero_iff.mp (by rw [d.property];norm_num)
  rw [←finrank_eq_rank,Submodule.finrank_orthogonal_span_singleton (n := 2) j]
  norm_num

def spin (d : Direction) (p : transversePlane d × ℂ) : Space :=
  p.2.re • p.1.val + p.2.im • d.val

lemma spin_ct (d : Direction) : Continuous (spin d) := by unfold spin;fun_prop
lemma meridian_ct (d : Direction) : Continuous (meridian d) := by
  rw [show meridian d = (fun x => ((rad d x:ℝ):ℂ) + (inner ℝ d.val x:ℂ) * Complex.I) from
    funext (fun x => Complex.mk_eq_add_mul_I ..)]
  unfold rad
  fun_prop

lemma spin_eq (d : Direction) (v : transversePlane d) (t : ℂ)
    (p : ‖v‖ = 1) (q : 0 ≤ t.re) : meridian d (spin d (v,t)) = t := by
  have h := (Submodule.mem_orthogonal_singleton_iff_inner_right.mp v.property)
  have e : inner ℝ d.val (spin d (v,t)) = t.im := by
    simp [spin,inner_add_right,real_inner_smul_right,h,d.property]
  rw [meridian,e]
  have a : ‖spin d (v,t) - t.im • d.val‖ = t.re := by
    have b : ‖v.val‖ = 1 := p
    simp [spin,norm_smul,b,Real.norm_eq_abs,abs_of_nonneg q]
  rw [a]
 
lemma spin_surj (d : Direction) (x : Space) (h : 0 < (meridian d x).re) :
    ∃ v : transversePlane d, ‖v‖ = 1 ∧ spin d (v,meridian d x) = x := by
  let y := x - (inner ℝ d.val x) • d.val
  have a : 0 < ‖y‖ := h
  have t : inner ℝ d.val y = 0 := by
    simp [y,inner_sub_right,real_inner_smul_right,d.property]
  let v : transversePlane d := ⟨‖y‖⁻¹ • y,Submodule.mem_orthogonal_singleton_iff_inner_right.mpr
    (by rw [real_inner_smul_right,t,mul_zero])⟩
  refine ⟨v,?_,?_⟩
  · change ‖‖y‖⁻¹ • y‖ = 1
    rw [norm_smul,Real.norm_eq_abs,abs_of_pos (by positivity),inv_mul_cancel₀ a.ne']
  · change ‖y‖ • (‖y‖⁻¹ • y) + (inner ℝ d.val x) • d.val = x
    rw [smul_inv_smul₀ a.ne']
    exact sub_add_cancel ..

def depth (d : Direction) (R z : ℝ) (x : Space) := ‖meridian d x - (⟨R,z⟩ : ℂ)‖
lemma depth_ct (d : Direction) (R z : ℝ) : Continuous (depth d R z) :=
  ((meridian_ct d).sub continuous_const).norm

lemma side_pos {u : ℂ} {R z : ℝ} (h : ‖u - (⟨R,z⟩ : ℂ)‖ < R) : 0 < u.re := by
  have k := Complex.abs_re_le_norm (u - (⟨R,z⟩ : ℂ))
  simp only [Complex.sub_re] at k
  linarith [(abs_le.mp k).1]

theorem depth_level (d : Direction) {R r : ℝ} (z : ℝ) (t : r < R) :
    IsPreconnected {x | depth d R z x = r} := by
  have a := isPreconnected_sphere (rank_plane d) 0 1
  have b := isPreconnected_sphere (show 1 < Module.rank ℝ ℂ by
    rw [Complex.rank_real_complex];norm_num) (⟨R,z⟩ : ℂ) r
  convert (a.prod b).image (spin d) (spin_ct d).continuousOn using 1
  ext x
  simp only [mem_ofPred_eq,mem_image,Prod.exists,mem_prod,mem_sphere,dist_eq_norm,sub_zero]
  constructor
  · intro e
    obtain ⟨v,p,s⟩ := spin_surj d x (side_pos (show ‖meridian d x - (⟨R,z⟩ : ℂ)‖ < R from e.trans_lt t))
    exact ⟨v,meridian d x,⟨p,e⟩,s⟩
  · rintro ⟨v,y,⟨a,b⟩,rfl⟩
    rw [depth,spin_eq _ _ _ a (side_pos (b.trans_lt t)).le,b]

end SingleWave.RingArray

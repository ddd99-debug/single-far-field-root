import SFF.DifferentiateLoad
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

def axialZ : Family N := ContinuousMap.curry (⟨fun p => ↑(inner ℝ axis.val (D.surface p.2) - p.1),
  by have := surface_c D;fun_prop⟩ : C(ℝ × Param N,ℂ))
def distFlow (t : ℝ) (p : Param N) := R (D.surface p) (t • axis.val)

lemma posFlow (t : ℝ) (p : Param N) : 0 < distFlow D t p := rn (away_axis D t p)
def mode (n : ℕ) : Family N := ContinuousMap.curry (⟨fun p => radialMode n (distFlow D p.1 p.2),by
  have a := surface_c D
  have g : Continuous (fun p : ℝ × Param N => distFlow D p.1 p.2) := by unfold distFlow R; fun_prop
  exact continuous_iff_continuousAt.mpr fun p =>
    ((polar n).smooth _ (posFlow D p.1 p.2)).continuousAt.comp
      (f:=fun p : ℝ × Param N => distFlow D p.1 p.2) g.continuousAt⟩ : C(ℝ × Param N,ℂ))

lemma axialZ_d (p : Param N) (t : ℝ) :
    HasDerivAt (fun x => axialZ D x p) (-1) t := by
  have q := ((hasDerivAt_id' t).const_sub (inner ℝ axis.val (D.surface p))).ofReal_comp
  rw [ofReal_neg,ofReal_one] at q
  exact q

lemma flow_d (p : Param N) (t : ℝ) :
    HasDerivAt (fun x => distFlow D x p)
      ((t-inner ℝ axis.val (D.surface p))/distFlow D t p) t := by
  have d := ((distance_c (away_axis D t p)).differentiableAt
    (by norm_num)).hasFDerivAt.comp_hasDerivAt t ((hasDerivAt_id' t).smul_const axis.val)
  rw [one_smul,distance_d (away_axis D t p),inner_sub_left,real_inner_smul_left,
    real_inner_self_eq_norm_sq,axis.property,one_pow,mul_one,real_inner_comm axis.val (D.surface p)] at d
  exact d

lemma mode_d (p : Param N) (t : ℝ) (n : ℕ) :
    HasDerivAt (fun x => mode D n x p) (axialZ D t p * mode D (n+1) t p) t := by
  have d := ((polar n).first _ (posFlow D t p)).scomp t (flow_d D p t)
  have e : ((t-inner ℝ axis.val (D.surface p))/distFlow D t p) • modeD n (distFlow D t p) =
      axialZ D t p * mode D (n+1) t p := by
    change _ = ↑(inner ℝ axis.val (D.surface p) - t) * radialMode (n+1) (distFlow D t p)
    rw [real_smul,modeD,radialMode,pow_succ _ (n+1)]
    push_cast
    have h := ofReal_ne_zero.mpr (posFlow D t p).ne'
    field_simp
    ring
  rw [e] at d
  exact d

end Duality
end Toroidal
end SingleWave.Physics

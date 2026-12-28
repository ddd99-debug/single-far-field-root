import SFF.DualAverage
import SFF.AnalyticIntegral
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

open Superposition
variable (l : Density N →L[ℂ] ℂ) (v : ∀ τ ∈ attainable D, l τ = 0)
include v
lemma paired_path {Y : Param N → Coordinates} (c : Continuous Y)
    (K : Kernel) (F : ℝ → TestSpace N) (h : ∀ r : ℝ, regular K Y r)
    (e : ∀ r p, F r p = K (r,Y p)) :
    AnalyticOnNhd ℝ (fun r => pairing l (F r)) univ := by
  obtain ⟨_,_,b⟩ := pairing_bound D l v
  obtain ⟨α,β,fa,fb,k⟩ := represent (turns N) (pairing l) b
  intro r _
  have a (ν : Measure (Param N)) [IsFiniteMeasure ν] :
      AnalyticAt ℝ (fun t => ∫ p, F t p ∂ν) r := by
    simp_rw [e]
    exact ((analytic_integral c ν (h r)).restrictScalars (𝕜:=ℝ)).comp
      (f:=ofReal) (ofRealCLM.analyticAt _)
  simp_rw [k]
  exact ((a α).add (analyticAt_const.mul (a β))).add (analyticAt_const.mul (a (turns N)))

omit v in
lemma away_axis (x : ℝ) (p : Param N) : x • axis.val ≠ D.surface p := by
  rcases p with ⟨i,a,b⟩
  intro e
  have h := congrArg (fun y => inner ℝ axis.val y) e
  change inner ℝ axis.val (x • axis.val) = inner ℝ axis.val
    (rho (D.M i) (D.h i) a • edir b + (D.z i + D.h i*sn a) • axis.val) at h
  rw [components,real_inner_smul_right,real_inner_self_eq_norm_sq,axis.property,one_pow,mul_one] at h
  simp only [surface,point,← h] at e
  have w : rho (D.M i) (D.h i) a • edir b = 0 := add_right_cancel (e.symm.trans (zero_add _).symm)
  have u := congrArg Norm.norm w
  have t := rho_pos (D.size i).1 (D.size i).2 a
  simp [norm_smul,edir_unit,abs_of_pos t,t.ne'] at u

omit v in
def coord (p : Param N) : Coordinates :=
  (↑(inner ℝ axis.val (D.surface p)),↑(‖D.surface p‖^2 : ℝ))

omit v in
lemma coord_c : Continuous (coord D) := by
  have t := surface_c D
  unfold coord
  fun_prop

end Duality
end Toroidal
end SingleWave.Physics

import SFF.WallFamily
import Mathlib.Analysis.SpecialFunctions.Complex.Analytic
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def dir (x : Space) : Direction :=
  if hx : x = 0 then axis
  else ⟨‖x‖⁻¹ • x,by simp [norm_smul,norm_ne_zero_iff.mpr hx]⟩

lemma dir_val {x : Space} (hx : x ≠ 0) : (dir x).val = ‖x‖⁻¹ • x := by
  simp [dir,hx]

lemma polar (x : Space) : ‖x‖ • (dir x).val = x := by
  by_cases hx : x = 0
  · simp [hx]
  rw [dir_val hx,smul_inv_smul₀ (norm_ne_zero_iff.mpr hx)]

lemma dir_ray {r : ℝ} (p : 0 < r) (θ : Direction) : dir (r • θ.val) = θ := by
  have n : ‖r • θ.val‖ = r := by simp [norm_smul,θ.property,abs_of_pos p]
  apply Subtype.ext
  rw [dir_val (norm_ne_zero_iff.mp (n.symm ▸ p.ne' : ‖r • θ.val‖ ≠ 0)),n,inv_smul_smul₀ p.ne']

lemma dir_smul {r : ℝ} (p : 0 < r) (x : Space) : dir (r • x) = dir x := by
  by_cases e : x = 0
  · simp [e]
  calc
    _ = dir ((r*‖x‖) • (dir x).val) := by rw [mul_smul,polar]
    _ = _ := dir_ray (mul_pos p (norm_pos_iff.mpr e)) _

lemma dir_con {x : Space} (hx : x ≠ 0) : ContinuousAt dir x := by
  rw [ContinuousAt,tendsto_subtype_rng,dir_val hx]
  apply ((continuousAt_id.norm.inv₀ (norm_ne_zero_iff.mpr hx)).smul
    (continuousAt_id (x:=x))).tendsto.congr'
  filter_upwards [eventually_ne_nhds hx] with z hz using (dir_val hz).symm

lemma norm_analytic {x : Space} (hx : x ≠ 0) : AnalyticAt ℝ (fun y : Space => ‖y‖) x := by
  have g := analyticAt_id (𝕜:=ℝ) (z:=x)
  have a : AnalyticAt ℝ (fun t : Space => inner ℝ t t) x :=
    (ContinuousLinearMap.analyticAt_bilinear (innerSL ℝ (E:=Space)) (x,x)).comp
      (f:=fun t : Space => (t,t)) (g.prod g)
  simp only [real_inner_self_eq_norm_sq] at a
  have h := (analyticAt_log (sq_pos_of_ne_zero (norm_ne_zero_iff.mpr hx))).comp (f:=fun t : Space => ‖t‖^2) a
  have e : AnalyticAt ℝ (fun y : Space => Real.exp (Real.log (‖y‖ ^ 2) * (1/2))) x :=
    analyticAt_rexp.comp (f:=fun y : Space => Real.log (‖y‖ ^ 2) * (1/2)) (h.mul analyticAt_const)
  apply e.congr
  filter_upwards [eventually_ne_nhds hx] with y hy
  simp [Real.log_pow,show (2:ℝ)*Real.log ‖y‖*2⁻¹ = Real.log ‖y‖ by ring,
    Real.exp_log (norm_pos_iff.mpr hy)]

lemma angular_analytic {x : Space} (hx : x ≠ 0) :
    AnalyticAt ℝ (fun y => μ (dir y)) x := by
  have b := (norm_analytic hx).inv (norm_ne_zero_iff.mpr hx)
  have d := (innerSL ℝ axis.val).analyticAt x
  apply (b.mul d).congr
  filter_upwards [eventually_ne_nhds hx] with y hy
  rw [μ,dir_val hy,real_inner_smul_right]
  rfl

end Deform
end Central
end SingleWave.Physics

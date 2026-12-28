import JetEquation
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
namespace Toroidal
namespace Duality
open Metric

def jetPhase : ℕ → ChartSpace → ℝ → ℂ
  | 0, p, t => exp (I*↑(delay (t • axis.val) p)) * (↑‖offset (t • axis.val) p‖:ℂ)⁻¹
  | n+1, p, t => deriv (jetPhase n p) t

variable {p : ChartSpace} {t r : ℝ}

lemma phase_smooth (n m : ℕ) (h : offset (t • axis.val) p ≠ 0) :
    ContDiffAt ℝ m (Function.uncurry (jetPhase n)) (p,t) := by
  induction n generalizing m with
  | zero =>
    let x := (p,t)
    let y (v : ChartSpace × ℝ) := v.2 • axis.val
    have hy : ContDiffAt ℝ m y x := by unfold y;fun_prop
    have a : ContDiffAt ℝ m (fun v => offset (y v) v.1) x := by
      unfold offset y;fun_prop
    have b := a.norm ℝ h
    have d : ContDiffAt ℝ m (fun v => delay (y v) v.1) x :=
      ((contDiffAt_const.mul ((contDiffAt_snd.comp x contDiffAt_fst).inner ℝ hy)).add
        ((contDiffAt_fst.comp x contDiffAt_fst).mul (hy.norm_sq ℝ))).div (b.add contDiffAt_const)
       (show ‖offset (y x) p‖ + 1 ≠ 0 by positivity)
    have q := (ofRealCLM.contDiff.contDiffAt.comp x b).inv
      (ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr h))
    exact (contDiffAt_const.mul (ofRealCLM.contDiff.contDiffAt.comp x d)).cexp.mul q
  | succ n ih =>
    let f (v : ChartSpace × ℝ) := jetPhase n v.1
    have k : ContDiffAt ℝ (m+1 : ℕ) (Function.uncurry f) ((p,t),t) :=
      (ih (m+1)).comp ((p,t),t) (f:=fun q : (ChartSpace × ℝ) × ℝ => (q.1.1,q.2)) (by fun_prop)
    have a := k.fderiv (g:=fun v : ChartSpace × ℝ => v.2) (x₀:=(p,t))
      (m:=m) contDiffAt_snd (by simp)
    exact a.clm_apply (contDiffAt_const (c:=(1:ℝ)))

lemma phase_value (n : ℕ) (θ : Direction) (h : ‖t • axis.val‖ < r) :
    jet n (r • θ.val) t = exp (I*r) * (r:ℂ)⁻¹ * jetPhase n (r⁻¹,θ.val) t := by
  have a := (norm_nonneg _).trans_lt h
  induction n generalizing t with
  | zero =>
    rw [jet,jetPhase,dist_comm,dist_eq_norm]
    change exp (I*↑(R (t • axis.val) (r • θ.val))) / ↑(R (t • axis.val) (r • θ.val)) = _
    conv_lhs => enter [1,1,2];rw [delay_ray _ a θ]
    rw [distance_ray _ a,ofReal_add,ofReal_mul,mul_add,exp_add]
    ring
  | succ n ih =>
    have v : jet n (r • θ.val) =ᶠ[𝓝 t] fun s =>
        exp (I*r) * (r:ℂ)⁻¹ * jetPhase n (r⁻¹,θ.val) s := by
      have g : Continuous (fun s : ℝ => ‖s • axis.val‖) := by fun_prop
      filter_upwards [g.continuousAt.eventually (gt_mem_nhds h)] with s hs
      exact ih hs
    have ne : offset (t • axis.val) (r⁻¹,θ.val) ≠ 0 :=
      offset_ne (δ:=r⁻¹) ((inv_mul_lt_iff₀ a).mpr (by simpa using h))
        (region ⟨(inv_pos.mpr a).le,le_rfl⟩ θ)
    have p : ContDiffAt ℝ 1 (jetPhase n (r⁻¹,θ.val)) t :=
      (phase_smooth n 1 ne).comp t (contDiffAt_const.prodMk contDiffAt_id)
    rw [jet,jetPhase,v.deriv_eq,deriv_const_mul _ (p.differentiableAt (by norm_num))]

end Duality
end Toroidal
end SingleWave.Physics

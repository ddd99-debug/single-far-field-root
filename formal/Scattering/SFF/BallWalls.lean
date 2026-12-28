import SFF.DoubleSphere
import SFF.BeamGeometry
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central

variable {s : ℝ}

lemma ball_like (y : Space) (hs : 0 < s) : BallLike (ball y s) := by
  let e : Space ≃ₜ Space :=
    { toFun := fun x => s⁻¹ • (x-y)
      invFun := fun x => s • x + y
      left_inv := fun x => by simp [smul_inv_smul₀ hs.ne']
      right_inv := fun x => by simp [inv_smul_smul₀ hs.ne']
      continuous_toFun := by fun_prop
      continuous_invFun := by fun_prop }
  refine ⟨e,Set.ext fun x => ?_⟩
  change dist x y < s ↔ dist (s⁻¹ • (x-y)) 0 < 1
  rw [dist_zero_right,dist_eq_norm,norm_smul,Real.norm_eq_abs,abs_of_pos (inv_pos.mpr hs),
      inv_mul_lt_iff₀ hs,mul_one]

lemma ball_wall (y : Space) (hs : 0 < s) : Wall (ball y s) := by
  intro x hx
  rw [frontier_ball y hs.ne',mem_sphere,dist_eq_norm] at hx
  let F := fun t : Space => ‖t-y‖^2-s^2
  have g := (analyticAt_id (𝕜:=ℝ) (z:=x)).sub (analyticAt_const (v:=y))
  have a : AnalyticAt ℝ (fun t : Space => inner ℝ (t-y) (t-y)) x :=
    (ContinuousLinearMap.analyticAt_bilinear (innerSL ℝ (E:=Space)) (x-y,x-y)).comp
      (f:=fun t : Space => (t-y,t-y)) (g.prod g)
  simp only [real_inner_self_eq_norm_sq] at a
  refine ⟨F,a.sub analyticAt_const,by simp [F,hx],?_,.of_forall fun t => ?_⟩
  · have d := (((hasFDerivAt_id x).sub_const y).norm_sq).sub_const (s^2)
    intro z
    have b := DFunLike.congr_fun (d.fderiv.symm.trans (show fderiv ℝ F x = 0 from z)) (x-y)
    simp [two_smul] at b
    rw [← inner_sub_left,real_inner_self_eq_norm_sq,hx] at b
    exact (sq_pos_of_pos hs).ne' b
  · rw [mem_ball,dist_eq_norm]
    change _ ↔ ‖t-y‖^2 - s^2 < 0
    rw [sub_neg,sq_lt_sq₀ (norm_nonneg _) hs.le]

lemma nested (y : Space) : closure (ball y a) ⊆ ball y b := by
  rw [closure_ball y a_pos.ne']
  exact closedBall_subset_ball (by linarith [boundsA.2,boundsB.1])

lemma clearance (y : Space) : Gap (frontier (ball y a)) (frontier (ball y b)) := by
  rw [frontier_ball y a_pos.ne',frontier_ball y b_pos.ne']
  refine ⟨b-a,by linarith [boundsA.2,boundsB.1],fun x hx z hz => ?_⟩
  rw [mem_sphere] at hx hz
  rw [← dist_eq_norm,dist_comm]
  linarith [dist_triangle z x y]

open RingArray
theorem device_shapes {J : Type} [Fintype J] [Nonempty J] {β : J → ℝ} {B : ℝ}
    (P : Plan β B) (y : Space) (d : Direction) :
    ∀ᶠ r : ℝ in atTop, ∀ z, Shape d (ball y a) (ball y b) (P.union d r z) :=
  P.families (ball_like y a_pos) (ball_like y b_pos)
    (ball_wall y a_pos) (ball_wall y b_pos) (nested y) (clearance y) d

end Central
end SingleWave.Physics

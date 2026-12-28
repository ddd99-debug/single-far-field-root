import SFF.GraphTaylor
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

def thirdRadial := Seed.radial j₃ y₃
lemma radial_c2 {r : ℝ} (pr : 0 < r) : ContDiffAt ℝ 2 thirdRadial r := by
  have h := pow_ne_zero 4 pr.ne'
  unfold thirdRadial Seed.radial j₃ y₃ A B
  fun_prop (disch:=exact h)

lemma compact_bound : ∃ M : ℝ, 0 ≤ M ∧
    ∀ x ∈ Icc (2/5:ℝ) 8, ‖deriv (deriv thirdRadial) x‖ ≤ M := by
  have h : ContinuousOn (deriv (deriv thirdRadial)) (Icc (2/5:ℝ) 8) := by
    intro x hx
    exact (((radial_c2 (show 0 < x by linarith [hx.1])).derivWithin
      (m:=1) (by norm_num)).derivWithin (m:=0) (by norm_num)).continuousAt.continuousWithinAt
  obtain ⟨M,t⟩ := isCompact_Icc.exists_bound_of_continuousOn h
  exact ⟨max 0 M,le_max_left ..,fun x hx => le_max_of_le_right (t x hx)⟩

def speed (s : ℝ) := if s = a then gamma else beta

lemma base_speed {s : ℝ} (hs : s = a ∨ s = b) :
    thirdRadial s = 0 ∧ HasDerivAt thirdRadial (speed s) s := by
  rcases hs with rfl|rfl
  · rw [speed,if_pos rfl]
    exact ⟨radial₃.1,radial₃.2.2.1⟩
  rw [speed,if_neg (by linarith [boundsA.2,boundsB.1])]
  exact ⟨radial₃.2.1,radial₃.2.2.2⟩

theorem radial_quadratic :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ {s : ℝ}, s = a ∨ s = b → ∀ x ∈ zone,
      |thirdRadial (s+x)-speed s*x| ≤ M*|x|^2 := by
  obtain ⟨M,p,hM⟩ := compact_bound
  refine ⟨M,p,fun {s} hs x hx => ?_⟩
  let f := fun t => thirdRadial (s+t)-speed s*t
  have r (t : ℝ) (h : t ∈ zone) : s+t ∈ Icc (2/5:ℝ) 8 := by
    refine ⟨?_,(shifted hs h).2.le⟩
    rcases hs with rfl|rfl <;> linarith [h.1,boundsA.1,boundsB.1]
  have ct (y) (hy : y ∈ Icc (2/5:ℝ) 8) := radial_c2 (show 0 < y by linarith [hy.1])
  have d (t : ℝ) (h : t ∈ zone) : HasDerivAt f (deriv thirdRadial (s+t) - speed s) t := by
    have g := (ct _ (r t h)).differentiableAt (by norm_num)
    simpa using! (g.hasDerivAt.comp t ((hasDerivAt_id' t).const_add s)).sub
      ((hasDerivAt_id' t).const_mul (speed s))
  have a (t : ℝ) (h : t ∈ closedBall (0:ℝ) |x|) : t ∈ zone := by
    rw [zone_iff]
    exact le_trans (by simpa using h : |t| ≤ |x|) (zone_iff.mp hx)
  have b (t : ℝ) (h : t ∈ closedBall (0:ℝ) |x|) : ‖deriv f t‖ ≤ M*|x| := by
    have e := (convex_Icc (2/5:ℝ) 8).norm_image_sub_le_of_norm_deriv_le
      (fun y hy => ((ct y hy).derivWithin (m:=1) (by norm_num)).differentiableAt (by norm_num))
      hM (x:=s) (by simpa using r 0 (by norm_num [zone])) (r t (a t h))
    rw [(base_speed hs).2.deriv,add_sub_cancel_left,Real.norm_eq_abs t] at e
    rw [(d _ (a t h)).deriv]
    exact e.trans (mul_le_mul_of_nonneg_left (by simpa using h) p)
  have t := (convex_closedBall (0:ℝ) |x|).norm_image_sub_le_of_norm_deriv_le
    (fun t ht => (d t (a t ht)).differentiableAt) b (mem_closedBall_self (abs_nonneg _))
      (y:=x) (by simp)
  simpa [f,(base_speed hs).1,sq,mul_assoc] using t

end Deform
end Central
end SingleWave.Physics

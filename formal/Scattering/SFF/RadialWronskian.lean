import SFF.ZonalODE
noncomputable section
open Set Filter Topology Metric
namespace SingleWave.Zonal
open Seed

def wave (n : ℕ) (z : ℂ) := z^n * profile n (z^2)
def timesR (f : ℂ → ℂ) (z : ℂ) := z*f z

lemma wave_diff (n) : Differentiable ℂ (wave n) :=
  (differentiable_id.pow _).mul ((entire n).comp (differentiable_id.pow 2))

lemma along (n : ℕ) {r : ℝ} (p : 0 < r) :
    timesR (wave n) r = (oddFactor n:ℂ) * ↑(F 1 0 n r) := by
  rw [timesR,wave,profile_real n p,sphJ]
  change _ = (oddFactor n:ℂ) * ↑(J n r)
  push_cast
  have := Complex.ofReal_ne_zero.mpr p.ne'
  field_simp

lemma along_deriv (n : ℕ) {r : ℝ} (p : 0 < r) :
    deriv (timesR (wave n)) r = (oddFactor n:ℂ)*↑(D 1 0 n r) := by
  have h : Differentiable ℂ (timesR (wave n)) := differentiable_id.mul (wave_diff _)
  apply HasDerivAt.unique (h (r:ℂ)).hasDerivAt.comp_ofReal
  apply (((deriv_pair 1 0 n r p).1.ofReal_comp).const_mul
    (oddFactor n:ℂ)).congr_of_eventuallyEq
  filter_upwards [lt_mem_nhds p] with y hy
  exact along n hy

def ODE (n : ℕ) (f : ℂ → ℂ) (R : ℝ) : Prop :=
  ∀ r ∈ Ioo (0:ℝ) R, (r:ℂ)^2 * deriv (deriv (timesR f)) r =
    ((ev n:ℂ) - (r:ℂ)^2) * timesR f r

lemma wave_ode (n : ℕ) (R : ℝ) : ODE n (wave n) R := by
  intro r hr
  have p := hr.1
  have h : Differentiable ℂ (timesR (wave n)) := differentiable_id.mul (wave_diff _)
  have t : deriv (deriv (timesR (wave n))) r =
      (oddFactor n:ℂ)*(((n*((n:ℝ)+1)/r^2-1)*F 1 0 n r:ℝ):ℂ) := by
    apply HasDerivAt.unique (h.deriv (r:ℂ)).hasDerivAt.comp_ofReal
    apply ((deriv_D 1 0 n r p).ofReal_comp.const_mul (oddFactor n:ℂ)).congr_of_eventuallyEq
    filter_upwards [lt_mem_nhds p] with y hy
    exact along_deriv n hy
  rw [along n p,t,ev]
  push_cast
  have := Complex.ofReal_ne_zero.mpr p.ne'
  field_simp

def wr (u v : ℂ → ℂ) (z : ℂ) := deriv u z * v z - u z * deriv v z

lemma wr_deriv {R : ℝ} {u v : ℂ → ℂ}
    (a : AnalyticOnNhd ℂ u (ball 0 R)) (b : AnalyticOnNhd ℂ v (ball 0 R))
    {z : ℂ} (hz : z ∈ ball 0 R) :
    HasDerivAt (wr u v) (deriv (deriv u) z * v z - u z * deriv (deriv v) z) z := by
  convert! (((a.deriv z hz).differentiableAt.hasDerivAt.mul
    (b z hz).differentiableAt.hasDerivAt).sub
    ((a z hz).differentiableAt.hasDerivAt.mul (b.deriv z hz).differentiableAt.hasDerivAt))
    using 1
  ring

lemma wr_zero {R : ℝ} (p : 0 < R) {n : ℕ} {f : ℂ → ℂ}
    (h : AnalyticOnNhd ℂ f (ball 0 R)) (d : ODE n f R) :
    EqOn (wr (timesR f) (timesR (wave n))) 0 (ball 0 R) := by
  let u := timesR f
  let v := timesR (wave n)
  have a : AnalyticOnNhd ℂ u (ball 0 R) := analyticOnNhd_id.mul h
  have b : AnalyticOnNhd ℂ v (ball 0 R) :=
    analyticOnNhd_id.mul (fun z _ => (wave_diff n).analyticAt z)
  have w : AnalyticOnNhd ℂ (wr u v) (ball 0 R) :=
    (a.deriv.mul b).sub (a.mul b.deriv)
  have c := (convex_ball (0:ℂ) R).isPreconnected
  have h₀ : (0:ℂ) ∈ ball 0 R := mem_ball_self p
  have dz : EqOn (deriv (wr u v)) 0 (ball (0:ℂ) R) := by
    apply w.deriv.eqOn_of_preconnected_of_frequently_eq analyticOnNhd_const c h₀
    have t : Tendsto (fun r : ℝ => (r:ℂ)) (𝓝[>] 0) (𝓝[≠] 0) := by
      apply tendsto_nhdsWithin_iff.mpr
      refine ⟨?_,?_⟩
      · simpa using (Complex.continuous_ofReal.tendsto 0).mono_left
          (nhdsWithin_le_nhds (s := Ioi (0:ℝ)))
      · filter_upwards [self_mem_nhdsWithin] with y hy
        exact Complex.ofReal_ne_zero.mpr (ne_of_gt hy)
    apply t.frequently
    apply Eventually.frequently
    filter_upwards [self_mem_nhdsWithin,mem_nhdsWithin_of_mem_nhds (gt_mem_nhds p)] with r hr hl
    have i : r ∈ Ioo (0:ℝ) R := ⟨hr,hl⟩
    have m : (r:ℂ) ∈ ball (0:ℂ) R := by simpa [mem_ball,abs_of_pos i.1] using i.2
    change deriv (wr u v) r = 0
    rw [(wr_deriv a b m).deriv]
    apply mul_left_cancel₀ (pow_ne_zero 2 (Complex.ofReal_ne_zero.mpr i.1.ne'))
    have h₁ : (r:ℂ)^2 * deriv (deriv u) r = ((ev n:ℂ) - (r:ℂ)^2) * u r := d r i
    have h₂ : (r:ℂ)^2 * deriv (deriv v) r = ((ev n:ℂ) - (r:ℂ)^2) * v r := wave_ode n R r i
    linear_combination v r * h₁ - u r * h₂
  intro z hz
  convert! isOpen_ball.is_const_of_deriv_eq_zero c w.differentiableOn dz hz h₀ using 1
  simp [wr,u,v,timesR]

end SingleWave.Zonal

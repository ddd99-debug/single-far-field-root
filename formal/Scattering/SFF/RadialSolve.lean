import SFF.RadialWronskian
noncomputable section
open Set Filter Topology Metric
namespace SingleWave.Zonal
open Seed

lemma proportional {R : ℝ} {u v : ℂ → ℂ} {z : ℂ} (hz : z ∈ ball (0:ℂ) R)
    (a : AnalyticOnNhd ℂ u (ball 0 R)) (b : AnalyticOnNhd ℂ v (ball 0 R))
    (w : EqOn (wr u v) 0 (ball 0 R)) (nz : v z ≠ 0) :
    EqOn u (fun y => u z / v z * v y) (ball (0:ℂ) R) := by
  obtain ⟨r,p,q⟩ := Metric.mem_nhds_iff.mp (inter_mem
    (isOpen_ball.mem_nhds hz) ((b z hz).continuousAt.eventually_ne nz))
  have d (y) (hy : y ∈ ball z r) : HasDerivAt (u/v) 0 y := by
    obtain ⟨h,ne⟩ := q hy
    convert! (((a y h).differentiableAt.hasDerivAt).div
      (b y h).differentiableAt.hasDerivAt ne) using 1
    change 0 = wr u v y / _
    rw [w h,Pi.zero_apply,zero_div]
  apply a.eqOn_of_preconnected_of_eventuallyEq (analyticOnNhd_const.mul b)
    (convex_ball _ _).isPreconnected hz
  filter_upwards [isOpen_ball.mem_nhds (mem_ball_self p : z ∈ ball z r)] with y hy
  have e := isOpen_ball.is_const_of_deriv_eq_zero (convex_ball _ r).isPreconnected
    (f := u/v) (fun y h => (d y h).differentiableAt.differentiableWithinAt)
    (fun y h => (d y h).deriv) hy (mem_ball_self p)
  exact (eq_div_iff (show v y ≠ 0 from (q hy).2)).mp (Eq.symm e) |>.symm

def node (L : ℝ) : ℂ := Complex.I * (4*L:ℝ)
lemma at_node (L : ℝ) (n : ℕ) : wave n (node L) = divisorAt L n * (L:ℂ)^n := by
  rw [wave,divisorAt,node,mul_pow Complex.I _ 2,Complex.I_sq,neg_one_mul]
  push_cast
  ring

lemma node_in {L : ℝ} (p : 0 < L) : node L ∈ ball (0:ℂ) (6*L) := by
  rw [mem_ball,dist_zero_right,node,norm_mul,Complex.norm_I,Complex.norm_real,
    Real.norm_eq_abs,abs_of_pos (by positivity)]
  linarith

theorem recover_radial {L : ℝ} (p : 0 < L) {n : ℕ} {f : ℂ → ℂ} {v : ℂ}
    (h : AnalyticOnNhd ℂ f (ball 0 (6*L))) (d : ODE n f (6*L))
    (value : f (node L) = v * divisorAt L n) :
    EqOn f (fun y => v * (wave n y / (L:ℂ)^n)) (ball 0 (6*L)) := by
  have lp := Complex.ofReal_ne_zero.mpr p.ne'
  have nz : node L ≠ 0 := by simp [node,lp]
  have w := wr_zero (by positivity) h d
  have b : AnalyticOnNhd ℂ (wave n) (ball 0 (6*L)) := fun z _ => (wave_diff n).analyticAt z
  have z : timesR (wave n) (node L) ≠ 0 := by
    rw [timesR,at_node]
    exact mul_ne_zero nz (mul_ne_zero (divisor_live L n) (pow_ne_zero _ lp))
  have e := proportional (node_in p) (analyticOnNhd_id.mul h) (analyticOnNhd_id.mul b) w z
  apply h.eqOn_of_preconnected_of_eventuallyEq
    (analyticOnNhd_const.mul (b.div analyticOnNhd_const (fun _ _ => pow_ne_zero _ lp)))
    (convex_ball _ _).isPreconnected (node_in p)
  filter_upwards [isOpen_ball.mem_nhds (node_in p),eventually_ne_nhds nz] with y hy ne
  have g : y * f y = node L * f (node L) / (node L * wave n (node L)) * (y * wave n y) :=
    e hy
  rw [value,at_node] at g
  have dn := divisor_live L n
  field_simp at g ⊢
  exact g

end SingleWave.Zonal

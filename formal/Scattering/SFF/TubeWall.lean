import SFF.TubeChart
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray

open InnerProductSpace

lemma regular {R h : ℝ} (q : 0 < h) (p : h < R) (d : Direction) (z : ℝ) (x : Space)
    (hx : poly d R h z x = 0) : fderiv ℝ (poly d R h z) x ≠ 0 := by
  intro a
  have b := (chart q p d z x).1
  have e (y : Space) := poly_derivative d R h z x y
  simp only [a,zero_apply] at e
  have t := e d.val
  rw [real_inner_self_eq_norm_sq,d.property,real_inner_comm d.val x] at t
  have axis_eq : inner ℝ d.val x = z := by
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show capP d R h z x * (inner ℝ d.val x - z) = 0 by
      linear_combination -t/4)).resolve_left b.ne'
  have s := e x
  rw [real_inner_self_eq_norm_sq,axis_eq] at s
  rw [poly,axis_eq] at hx
  have nz : ‖x‖^2-z^2 ≠ 0 := by intro w; rw [w] at hx;nlinarith
  have l : capP d R h z x = 2*R^2 := by
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show (capP d R h z x-2*R^2)*(‖x‖^2-z^2) = 0 by
      linear_combination -s/4)).resolve_right nz
  rw [l] at hx
  have r := q.trans p
  have j : R^2 = ‖x‖^2-z^2 := by
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show R^2*(R^2-(‖x‖^2-z^2)) = 0 by
      linear_combination hx/4)).resolve_left (sq_pos_of_pos r).ne'
  rw [capP,axis_eq] at l
  nlinarith

theorem tube_wall {R h : ℝ} (q : 0 < h) (p : h < R) (d : Direction) (z : ℝ) :
    Wall (tube d R h z) := by
  have c : Continuous (poly d R h z) := continuous_iff_continuousAt.mpr
    (fun x => (poly_analytic d R h z x).continuousAt)
  have eq : tube d R h z = {x | poly d R h z x < 0} :=
    Set.ext (fun x => (chart q p d z x).2)
  intro x hx
  rw [eq] at hx
  have a : poly d R h z x = 0 := frontier_lt_subset_eq c continuous_const hx
  exact ⟨_,poly_analytic d R h z x,a,regular q p d z x a,
    Eventually.of_forall (fun y => (chart q p d z y).2)⟩

end SingleWave.RingArray

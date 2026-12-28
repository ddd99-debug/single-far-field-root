import SFF.FiniteRings
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray

open InnerProductSpace

def capP (d : Direction) (R h z : ℝ) (x : Space) :=
  ‖x‖^2 - (2*z)*inner ℝ d.val x + (z^2+R^2-h^2)

def poly (d : Direction) (R h z : ℝ) (x : Space) :=
  capP d R h z x ^ 2 - 4*R^2*(‖x‖^2 - (inner ℝ d.val x)^2)

def rad (d : Direction) (x : Space) := ‖x - (inner ℝ d.val x) • d.val‖

lemma rad_sq (d : Direction) (x : Space) :
    rad d x ^ 2 = ‖x‖^2 - (inner ℝ d.val x)^2 := by
  rw [rad,norm_sub_sq_real,real_inner_smul_right,real_inner_comm x d.val,norm_smul,
    d.property,Real.norm_eq_abs,mul_one,sq_abs]
  ring

lemma capP_identity (d : Direction) (R h z : ℝ) (x : Space) :
    capP d R h z x = rad d x ^2 + (inner ℝ d.val x-z)^2 + (R^2-h^2) := by
  rw [capP,rad_sq]
  ring

lemma chart {R h : ℝ} (q : 0 < h) (p : h < R) (d : Direction) (z : ℝ) (x : Space) :
    0 < capP d R h z x ∧ (x ∈ tube d R h z ↔ poly d R h z x < 0) := by
  have b : 0 < capP d R h z x := by
    rw [capP_identity]
    nlinarith [sq_nonneg (rad d x),sq_nonneg (inner ℝ d.val x-z)]
  refine ⟨b,?_⟩
  have r : 0 ≤ rad d x := norm_nonneg _
  have t : poly d R h z x = ((rad d x-R)^2+(inner ℝ d.val x-z)^2-h^2)*
      (capP d R h z x + 2*R*rad d x) := by
    rw [poly,←rad_sq,capP_identity];ring
  change (rad d x-R)^2 + (inner ℝ d.val x-z)^2 < h^2 ↔ _
  rw [t,←sub_neg]
  have m : 0 < capP d R h z x + 2*R*rad d x := by have := q.trans p; positivity
  constructor
  · exact fun l => mul_neg_of_neg_of_pos l m
  · exact fun l => lt_of_not_ge (fun u => l.not_ge (mul_nonneg u m.le))

theorem poly_analytic (d : Direction) (R h z : ℝ) (x : Space) :
    AnalyticAt ℝ (poly d R h z) x := by
  have a : AnalyticAt ℝ (fun y : Space => ‖y‖^2) x := by
    have j : AnalyticAt ℝ (fun y : Space => inner ℝ y y) x :=
      (ContinuousLinearMap.analyticAt_bilinear (innerSL ℝ (E := Space)) (x,x)).comp (f := fun y : Space => (y,y))
        (analyticAt_id.prod analyticAt_id)
    simpa only [real_inner_self_eq_norm_sq] using j
  have b : AnalyticAt ℝ (fun y => inner ℝ d.val y) x := (innerSL ℝ d.val).analyticAt x
  have c : AnalyticAt ℝ (capP d R h z) x :=
    (a.sub ((analyticAt_const (v := 2*z)).mul b)).add analyticAt_const
  exact (c.pow 2).sub ((analyticAt_const (v := 4*R^2)).mul (a.sub (b.pow 2)))

theorem poly_derivative (d : Direction) (R h z : ℝ) (x y : Space) :
    fderiv ℝ (poly d R h z) x y =
    2*capP d R h z x*(2*inner ℝ x y-2*z*inner ℝ d.val y) -
      4*R^2*(2*inner ℝ x y-2*inner ℝ d.val x*inner ℝ d.val y) := by
  have a := (hasStrictFDerivAt_norm_sq x).hasFDerivAt
  have b := (innerSL ℝ d.val).hasFDerivAt (x := x)
  have c := ((a.sub (b.const_mul (2*z))).add_const (z^2+R^2-h^2)).pow 2
  have l := c.sub ((a.sub (b.pow 2)).const_mul (4*R^2))
  rw [show fderiv ℝ (poly d R h z) x = _ from l.fderiv]
  simp [capP,two_smul]
  ring

end SingleWave.RingArray

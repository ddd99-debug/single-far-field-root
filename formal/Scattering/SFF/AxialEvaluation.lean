import SFF.AxialChart
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

def nearby (x : ℝ) (s : ℂ) : TestSpace N where
  toFun p := exp (s * ↑(dist (x • axis.val) (D.surface p))) / ↑(dist (x • axis.val) (D.surface p))
  continuous_toFun := by
    have c := surface_c D
    fun_prop (disch:=intro p;exact ofReal_ne_zero.mpr (dist_ne_zero.mpr (away_axis D x p)))

def chart (s : ℂ) (t : ℝ) : TestSpace N where
  toFun p := farKernel s (t,coord D p)
  continuous_toFun := continuous_iff_continuousAt.mpr fun p =>
    ((far_reg D s t p).continuousAt).comp (f:=fun q => ((t:ℂ),coord D q))
      (continuous_const.prodMk (coord_c D)).continuousAt

lemma chart_value (s : ℂ) (t : ℝ) (p : Param N) :
    chart D s t p = exp (s*delay (D.surface p) (t,axis.val)) /
      ↑‖offset (D.surface p) (t,axis.val)‖ := by
  have q := norm_pos_iff.mpr (shift_ne D t p)
  change farKernel s _ = _
  rw [farKernel,far_real,root_real q,delay]
  unfold coord
  push_cast
  rfl

lemma factorization (s : ℂ) {x : ℝ} (h : 0 < x) :
    nearby D x s = (exp (s*x)/(x:ℂ)) • chart D s x⁻¹ := by
  apply ContinuousMap.ext
  intro p
  rw [ContinuousMap.smul_apply,smul_eq_mul,chart_value]
  change exp (s * ↑(dist (x • axis.val) (D.surface p))) / ↑(dist (x • axis.val) (D.surface p)) = _
  have t : dist (x • axis.val) (D.surface p) = R (D.surface p) (x • axis.val) := dist_eq_norm ..
  rw [t,delay_ray _ h axis,ofReal_add,mul_add,exp_add]
  have e := (delay_ray (D.surface p) h axis).symm.trans (distance_ray _ h axis.val)
  rw [← ofReal_add,e,ofReal_mul]
  ring

def nearSquare (p : ℂ × Coordinates) := p.1^2 - 2*p.1*p.2.1 + p.2.2
def nearKernel (s : ℂ) (p : ℂ × Coordinates) :=
  exp (s*rt (nearSquare p)) / rt (nearSquare p)
lemma near_real (x : ℝ) (p : Param N) :
    nearSquare (x,coord D p) = ↑(dist (x • axis.val) (D.surface p)^2 : ℝ) := by
  rw [dist_eq_norm,norm_sub_sq_real,norm_smul,Real.norm_eq_abs,axis.property,mul_one,sq_abs,
    real_inner_smul_left]
  unfold nearSquare coord
  push_cast
  ring

lemma near_reg (s : ℂ) (t : ℝ) : regular (nearKernel s) (coord D) t := by
  intro p
  let j : ℂ × Coordinates := (t,coord D p)
  have a₁ : AnalyticAt ℂ (fun x : ℂ × Coordinates => x.1) j :=
    (ContinuousLinearMap.fst ℂ ℂ Coordinates).analyticAt j
  have a₂ : AnalyticAt ℂ (fun x : ℂ × Coordinates => x.2.1) j :=
    ((ContinuousLinearMap.fst ℂ ℂ ℂ).comp (ContinuousLinearMap.snd ℂ ℂ Coordinates)).analyticAt j
  have a₃ : AnalyticAt ℂ (fun x : ℂ × Coordinates => x.2.2) j :=
    ((ContinuousLinearMap.snd ℂ ℂ ℂ).comp (ContinuousLinearMap.snd ℂ ℂ Coordinates)).analyticAt j
  have b : AnalyticAt ℂ nearSquare j :=
    ((a₁.pow 2).sub (((analyticAt_const (v:=(2:ℂ))).mul a₁).mul a₂)).add a₃
  have pp := dist_pos.mpr (away_axis D t p)
  have k := analytic_rt b pp (near_real D t p)
  have y : rt (nearSquare j) = ↑(dist (t • axis.val) (D.surface p)) :=
    (congrArg rt (near_real D t p)).trans (root_real pp)
  exact (((analyticAt_const (v:=s)).mul k).cexp.div k (y.trans_ne (ofReal_ne_zero.mpr pp.ne'))).contDiffAt

end Duality
end Toroidal
end SingleWave.Physics

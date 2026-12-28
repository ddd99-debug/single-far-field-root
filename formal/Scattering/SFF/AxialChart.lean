import SFF.AnalyticPairing
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
namespace Duality
open Metric ArrayData Singular
variable {N : ℕ} (D : ArrayData N)

def rt (z : ℂ) := exp (log z / 2)
lemma root_real {r : ℝ} (h : 0 < r) : rt (↑(r^2:ℝ)) = r := by
  rw [rt,← ofReal_log (by positivity : 0 ≤ r ^2),Real.log_pow]
  push_cast
  rw [show (2:ℂ)*↑(Real.log r)/2 = ↑(Real.log r) by ring,← ofReal_exp,Real.exp_log h]

def farSquare (p : ℂ × Coordinates) := 1+p.1*(-2*p.2.1+p.1*p.2.2)
def farKernel (s : ℂ) (p : ℂ × Coordinates) :=
  exp (s*((-2*p.2.1+p.1*p.2.2)/(rt (farSquare p)+1))) / rt (farSquare p)

lemma shift_ne (t : ℝ) (p : Param N) : offset (D.surface p) (t,axis.val) ≠ 0 := by
  intro h
  have e : axis.val = t • D.surface p := sub_eq_zero.mp h
  by_cases z : t = 0
  · rw [z,zero_smul] at e
    simpa [axis.property] using congrArg Norm.norm e
  exact away_axis D t⁻¹ p (by rw [e,inv_smul_smul₀ z])

lemma far_real (t : ℝ) (p : Param N) :
    farSquare (t,coord D p) = ↑(‖offset (D.surface p) (t,axis.val)‖^2:ℝ) := by
  simp only [farSquare,coord,offset,norm_sub_sq_real,axis.property,norm_smul,
    Real.norm_eq_abs,real_inner_smul_right]
  rw [mul_pow,sq_abs]
  push_cast
  ring

lemma analytic_rt {q : ℂ × Coordinates → ℂ} {p : ℂ × Coordinates} (a : AnalyticAt ℂ q p)
    {r : ℝ} (h : 0 < r) (e : q p = ↑(r^2:ℝ)) : AnalyticAt ℂ (fun x => rt (q x)) p := by
  have k : q p ∈ slitPlane := by rw [e,ofReal_mem_slitPlane];exact sq_pos_of_pos h
  exact ((a.clog k).div (analyticAt_const (v:=(2:ℂ))) (by norm_num)).cexp

lemma far_reg (s : ℂ) (t : ℝ) : regular (farKernel s) (coord D) t := by
  intro p
  let j : ℂ × Coordinates := (t,coord D p)
  have a₁ : AnalyticAt ℂ (fun x : ℂ × Coordinates => x.1) j :=
    (ContinuousLinearMap.fst ℂ ℂ Coordinates).analyticAt j
  have a₂ : AnalyticAt ℂ (fun x : ℂ × Coordinates => x.2.1) j :=
    ((ContinuousLinearMap.fst ℂ ℂ ℂ).comp (ContinuousLinearMap.snd ℂ ℂ Coordinates)).analyticAt j
  have a₃ : AnalyticAt ℂ (fun x : ℂ × Coordinates => x.2.2) j :=
    ((ContinuousLinearMap.snd ℂ ℂ ℂ).comp (ContinuousLinearMap.snd ℂ ℂ Coordinates)).analyticAt j
  have a : AnalyticAt ℂ (fun x : ℂ × Coordinates => -2*x.2.1+x.1*x.2.2) j :=
    ((analyticAt_const (v:=(-2:ℂ))).mul a₂).add (a₁.mul a₃)
  have b : AnalyticAt ℂ farSquare j := (analyticAt_const (v:=(1:ℂ))).add (a₁.mul a)
  have pp := norm_pos_iff.mpr (shift_ne D t p)
  have k := analytic_rt b pp (far_real D t p)
  have y : rt (farSquare j) = ↑‖offset (D.surface p) (t,axis.val)‖ :=
    (congrArg rt (far_real D t p)).trans (root_real pp)
  have e : rt (farSquare j)+1 ≠ 0 := by rw [y,← ofReal_one,← ofReal_add];exact ofReal_ne_zero.mpr (by positivity)
  have g := a.div (k.add (analyticAt_const (v:=(1:ℂ)))) e
  exact (((analyticAt_const (v:=s)).mul g).cexp.div k (y.trans_ne (ofReal_ne_zero.mpr pp.ne'))).contDiffAt

end Duality
end Toroidal
end SingleWave.Physics

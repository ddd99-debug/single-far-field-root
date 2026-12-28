import SFF.Divergence
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

variable {u v : Wave} {x : Space}

lemma slope_mul (hu : DifferentiableAt ℝ u x) (hv : DifferentiableAt ℝ v x) (e : Space) :
    slope (u*v) e x = slope u e x * v x + u x * slope v e x := by
  unfold Energy.slope
  rw [fderiv_mul hu hv,add_apply,smul_apply,smul_apply,smul_eq_mul,smul_eq_mul]
  ring

lemma slope_diff (hu : ContDiffAt ℝ 2 u x) (e : Space) :
    DifferentiableAt ℝ (slope u e) x :=
  ((hu.fderiv_right (m := 1) (by norm_num)).clm_apply
    (contDiffAt_const (c := e))).differentiableAt one_ne_zero

lemma second_mul (hu : ContDiffAt ℝ 2 u x) (hv : ContDiffAt ℝ 2 v x) (e : Space) :
    d2 (u*v) e x = d2 u e x * v x + u x * d2 v e x + 2 * (slope u e x * slope v e x) := by
  have he : slope (u*v) e =ᶠ[𝓝 x] (slope u e*v + u*slope v e) := by
    filter_upwards [hu.eventually (by simp),hv.eventually (by simp)] with z a b
    exact slope_mul (a.differentiableAt (by norm_num)) (b.differentiableAt (by norm_num)) e
  have a := hu.differentiableAt (by norm_num)
  have b := hv.differentiableAt (by norm_num)
  rw [←slope_slope (w := u*v) (hu.mul hv)]
  change fderiv ℝ (slope (u*v) e) x e = _
  rw [he.fderiv_eq,fderiv_add ((slope_diff hu e).mul b) (a.mul (slope_diff hv e)),add_apply]
  change slope (slope u e * v) e x + slope (u * slope v e) e x = _
  rw [slope_mul (slope_diff hu _) b,slope_mul a (slope_diff hv _),slope_slope hu,slope_slope hv]
  ring

lemma lap (u : Wave) (x : Space) : Δ u x = ∑ i, d2 u (frame i) x := by
  rw [laplacian_eq_iteratedFDeriv_orthonormalBasis _ frame]
  simp only [iteratedFDeriv_two_apply, Matrix.cons_val_zero, Matrix.cons_val_one,d2]

def dot (u v : Wave) (x : Space) := ∑ i, slope u (frame i) x * slope v (frame i) x

lemma lap_mul (hu : ContDiffAt ℝ 2 u x) (hv : ContDiffAt ℝ 2 v x) :
    Δ (u*v) x = Δ u x * v x + u x * Δ v x + 2 * dot u v x := by
  rw [lap,lap,lap,dot]
  simp_rw [second_mul hu hv,Finset.sum_add_distrib,← Finset.sum_mul,← Finset.mul_sum]

lemma dot_symm (u v : Wave) (x : Space) : dot u v x = dot v u x := by
  unfold dot
  exact Finset.sum_congr rfl (fun _ _ => mul_comm ..)

lemma dot_mul (hu : DifferentiableAt ℝ u x) (hv : DifferentiableAt ℝ v x) (w : Wave) :
    dot (u*v) w x = dot u w x * v x + u x * dot v w x := by
  simp only [dot,Finset.sum_mul,Finset.mul_sum,←Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [slope_mul hu hv]
  ring

lemma contracted (u v : Space) :
    (∑ i, (inner ℝ u (frame i):ℂ)*(inner ℝ v (frame i):ℂ)) = (inner ℝ u v:ℂ) := by
  rw [← frame.sum_inner_mul_inner u v,ofReal_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [ofReal_mul,real_inner_comm (frame i) v]

end SingleWave.Physics

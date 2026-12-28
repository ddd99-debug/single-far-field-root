import SFF.ProductRule
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

def axial (y d : Space) : Wave := fun x => (inner ℝ d (x-y):ℂ)
def R (y x : Space) := ‖x-y‖
def radial (y : Space) : Wave := fun x => (R y x:ℂ)

lemma axial_c (y d x : Space) : ContDiffAt ℝ 2 (axial y d) x := by
  exact ofRealCLM.contDiff.contDiffAt.comp x
    (contDiffAt_const.inner ℝ (contDiffAt_id.sub contDiffAt_const))
lemma axial_d (y d x e : Space) : slope (axial y d) e x = (inner ℝ d e:ℂ) := by
  let A := ofRealCLM.comp (innerSL ℝ d)
  have q := (A.hasFDerivAt (x := x-y)).comp x
    ((hasFDerivAt_id x).sub_const y)
  change fderiv ℝ (A ∘ (fun x => id x - y)) x e = _
  rw [q.fderiv]
  rfl

lemma axial_lap (y d x : Space) : Δ (axial y d) x = 0 := by
  rw [lap]
  apply Finset.sum_eq_zero
  intro i _
  rw [←slope_slope (axial_c y d x),show slope (axial y d) (frame i) =
    fun _ => (inner ℝ d (frame i):ℂ) from funext (fun x => axial_d y d x _)]
  simp [Energy.slope]

variable {x y : Space}

lemma distance_c (hx : x ≠ y) : ContDiffAt ℝ 2 (R y) x :=
  (contDiffAt_id.sub contDiffAt_const).norm ℝ (sub_ne_zero.mpr hx)
lemma radial_c (hx : x ≠ y) : ContDiffAt ℝ 2 (radial y) x :=
  ofRealCLM.contDiff.contDiffAt.comp x (distance_c hx)

lemma rn (hx : x ≠ y) : 0 < R y x := norm_pos_iff.mpr (sub_ne_zero.mpr hx)
lemma rn' (hx : x ≠ y) : radial y x ≠ 0 := ofReal_ne_zero.mpr (rn hx).ne'

lemma distance_d (hx : x ≠ y) (e : Space) :
    fderiv ℝ (R y) x e = inner ℝ (x-y) e / R y x := by
  have a := (distance_c hx).differentiableAt (by norm_num)
  have b := ((hasFDerivAt_id x).sub_const y).norm_sq
  have c := a.hasFDerivAt.mul a.hasFDerivAt
  have d : (R y*R y) = fun z => ‖id z-y‖^2 := by funext; simp [R,sq]
  have k := DFunLike.congr_fun (c.unique (d.symm ▸ b)) e
  simp only [add_apply,smul_apply,smul_eq_mul,ContinuousLinearMap.comp_apply,
    innerSL_apply_apply,ContinuousLinearMap.id_apply,id_eq,two_smul] at k
  rw [eq_div_iff (rn hx).ne']
  linarith

lemma radial_d (hx : x ≠ y) (e : Space) :
    slope (radial y) e x = (inner ℝ (x-y) e:ℂ) / radial y x := by
  have h := (ofRealCLM.hasFDerivAt (x := R y x)).comp x
    ((distance_c hx).differentiableAt (by norm_num)).hasFDerivAt
  change fderiv ℝ (ofRealCLM ∘ R y) x e = _
  rw [h.fderiv,ContinuousLinearMap.comp_apply,distance_d hx,radial]
  exact ofReal_div ..

lemma radial_square (x y : Space) : radial y x ^ 2 = (inner ℝ (x-y) (x-y):ℂ) := by
  rw [real_inner_self_eq_norm_sq,ofReal_pow]
  rfl

lemma unit_radial (hx : x ≠ y) : dot (radial y) (radial y) x = 1 := by
  simp only [dot,radial_d hx,div_mul_div_comm,← Finset.sum_div]
  rw [contracted,← radial_square,sq,div_self (mul_ne_zero (rn' hx) (rn' hx))]

lemma axial_pair (d e y x : Space) :
    dot (axial y d) (axial y e) x = (inner ℝ d e:ℂ) := by
  simp only [dot, axial_d,contracted]

lemma mixed (hx : x ≠ y) (d : Space) :
    dot (axial y d) (radial y) x = axial y d x / radial y x := by
  simp only [dot,axial_d,radial_d hx,←mul_div_assoc,← Finset.sum_div,contracted,axial]

end SingleWave.Physics

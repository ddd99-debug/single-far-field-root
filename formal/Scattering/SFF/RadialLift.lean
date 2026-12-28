import SFF.DistanceJet
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

variable {x y : Space}

lemma distance_lap (hx : x ≠ y) : Δ (radial y) x = 2 / radial y x := by
  have c := radial_c hx
  have e (v : Space) : d2 (radial y*radial y) v x = 2*(inner ℝ v v:ℂ) := by
    have h : Energy.slope (radial y*radial y) v =ᶠ[𝓝 x]
        (2:ℂ) • axial y v := by
      filter_upwards [eventually_ne_nhds hx] with z hz
      have d := (radial_c hz).differentiableAt (by norm_num)
      rw [slope_mul d d,radial_d hz,Pi.smul_apply,smul_eq_mul,axial,real_inner_comm v]
      have nz := rn' hz
      field_simp
      ring
    rw [←slope_slope (w := radial y*radial y) (c.mul c)]
    change fderiv ℝ (Energy.slope (radial y*radial y) v) x v = _
    rw [h.fderiv_eq,fderiv_const_smul ((axial_c y v x).differentiableAt
      (by norm_num)),smul_apply,smul_eq_mul]
    exact congrArg _ (axial_d y v x v)
  have z := lap (radial y*radial y) x
  rw [lap_mul c c,unit_radial hx] at z
  simp only [e,real_inner_self_eq_norm_sq,frame.orthonormal.1,one_pow,ofReal_one,
    mul_one,Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul] at z
  rw [eq_div_iff (rn' hx)]
  push_cast at z
  linear_combination z / 2

def lift (y : Space) (f : ℝ → ℂ) : Wave := f ∘ R y

lemma lift_slope (hx : x ≠ y) {f : ℝ → ℂ} {d : ℂ}
    (h : HasDerivAt f d (R y x)) (v : Space) :
    slope (lift y f) v x = d * slope (radial y) v x := by
  have e := h.hasFDerivAt.comp x
    ((distance_c hx).differentiableAt (by norm_num)).hasFDerivAt
  rw [radial_d hx, Energy.slope, lift,e.fderiv,ContinuousLinearMap.comp_apply,distance_d hx]
  simp [radial,real_smul,mul_comm]

structure Scalar (f g j : ℝ → ℂ) : Prop where
  smooth : ∀ r, 0 < r → ContDiffAt ℝ 2 f r
  first : ∀ r, 0 < r → HasDerivAt f (g r) r
  second : ∀ r, 0 < r → HasDerivAt g (j r) r

namespace Scalar
variable {f g j : ℝ → ℂ} (a : Scalar f g j)
include a

lemma regular (hx : x ≠ y) : ContDiffAt ℝ 2 (lift y f) x :=
  (a.smooth _ (rn hx)).comp x (distance_c hx)

lemma twice (hx : x ≠ y) (v : Space) :
    d2 (lift y f) v x = j (R y x)* (slope (radial y) v x)^2 +
      g (R y x)*d2 (radial y) v x := by
  have he : slope (lift y f) v =ᶠ[𝓝 x] lift y g * slope (radial y) v := by
    filter_upwards [eventually_ne_nhds hx] with z hz
    exact lift_slope hz (a.first _ (rn hz)) _
  have dg : DifferentiableAt ℝ (lift y g) x :=
    (a.second _ (rn hx)).differentiableAt.comp x
      ((distance_c hx).differentiableAt (by norm_num))
  rw [←slope_slope (a.regular hx)]
  change fderiv ℝ (slope (lift y f) v) x v = _
  rw [he.fderiv_eq]
  change slope (lift y g * slope (radial y) v) v x = _
  rw [slope_mul dg (slope_diff (radial_c hx) _),lift_slope hx (a.second _ (rn hx)),
    slope_slope (radial_c hx),sq,mul_assoc]
  rfl

theorem laplacian (hx : x ≠ y) :
    Δ (lift y f) x = j (R y x) + g (R y x)*(2 / radial y x) := by
  rw [lap]
  simp only [a.twice hx,sq,Finset.sum_add_distrib,← Finset.mul_sum]
  change j (R y x) * dot (radial y) (radial y) x + g (R y x) * _ = _
  rw [unit_radial hx,mul_one,←lap,distance_lap hx]

lemma gradient (hx : x ≠ y) (u : Wave) :
    dot u (lift y f) x = g (R y x) * dot u (radial y) x := by
  rw [dot,dot,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [lift_slope hx (a.first _ (rn hx))]
  ring

end Scalar
end SingleWave.Physics

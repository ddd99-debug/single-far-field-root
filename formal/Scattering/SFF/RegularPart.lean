import SFF.Remainder
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open MeasureTheory
namespace Toroidal
open Metric ArrayData
open Singular
namespace Jump

def residual (M h z : ℝ) (g : Pair → ℂ) (u : State) (q : Pair) : ℂ :=
  errorK (sep M h z u.1 u.2 q) (proj M h z u.1 u.2 q) u.1 * g q

def actual (M h z : ℝ) (σ : Pair → ℂ) (u : State) (q : Pair) :=
  (area M h q:ℂ) * combined (point M h z q) (normal q) (point M (h+u.1) z u.2) * σ q

def factor (M h : ℝ) (σ : Pair → ℂ) (q : Pair) := (area M h q:ℂ)/fourPi * σ q

lemma factor_c (M h : ℝ) {σ : Pair → ℂ} (c : Continuous σ) :
    Continuous (factor M h σ) := ((continuous_ofReal.comp (area_c M h)).div_const _).mul c

@[fun_prop] lemma point_all : Continuous (fun p : (ℝ × ℝ × ℝ) × Pair =>
    point p.1.1 p.1.2.1 p.1.2.2 p.2) := by unfold point rho;fun_prop

lemma plus_c (M h z : ℝ) : Continuous (fun u : State => point M (h+u.1) z u.2) :=
  point_all.comp ((continuous_const.prodMk
    ((continuous_const.add continuous_fst).prodMk continuous_const)).prodMk continuous_snd)

lemma residual_at (M h z : ℝ) {g : Pair → ℂ} (c : Continuous g) {u : State} {q : Pair}
    (k : 0 < sep M h z u.1 u.2 q) :
    ContinuousAt (Function.uncurry (residual M h z g)) (u,q) := by
  have s : Continuous (fun a : State × Pair => sep M h z a.1.1 a.1.2 a.2) :=
    (((plus_c M h z).comp continuous_fst).sub ((point_c _ _ _).comp continuous_snd)).norm
  have t : Continuous (fun a : State × Pair => proj M h z a.1.1 a.1.2 a.2) :=
    (normal_c.comp continuous_snd).inner
      (((plus_c M h z).comp continuous_fst).sub ((point_c _ _ _).comp continuous_snd))
  have n : (sep M h z u.1 u.2 q:ℂ) ≠ 0 := ofReal_ne_zero.mpr k.ne'
  have m : sep M h z u.1 u.2 q ≠ 0 := k.ne'
  have r := (continuous_ofReal.comp s).continuousAt (x:=(u,q))
  have v := (continuous_ofReal.comp t).continuousAt (x:=(u,q))
  have e := (continuous_const (y:=I)).continuousAt.mul r
  have a := e.cexp
  have w := (continuous_const (y:=I)).continuousAt.mul a
  have d := ((v.mul a).sub ((w.mul v).mul r)).div (r.pow 3) (pow_ne_zero 3 n)
  have j := ((continuous_fst.comp (continuous_fst (Y:=Pair))).continuousAt
      (x:=(u,q))).div (s.continuousAt.pow 3) (pow_ne_zero 3 m)
  exact ((d.sub (w.div r n)).sub (continuous_ofReal.continuousAt.comp j)).mul
    (c.comp continuous_snd).continuousAt

variable {M h : ℝ} (hp : 0 < h) (mr : h < M)
include hp mr

lemma residual_bound (z : ℝ) {g : Pair → ℂ} (c : Continuous g) :
    ∃ C : ℝ, ∀ u : State, 0 < u.1 → u.1 < reach M h/2 → ∀ q : Pair,
      q ≠ 0 → ‖residual M h z g u (u.2+q)‖ ≤ C * major 0 q := by
  obtain ⟨B,b⟩ := isCompact_univ.exists_bound_of_continuousOn c.continuousOn
  have m := reach_pos hp mr
  let d := (2*reach M h)⁻¹
  have dp : 0 < d := by unfold d;positivity
  refine ⟨(d+3)*d*B,fun u a j q hq => ?_⟩
  obtain ⟨r,k⟩ := lower_pair hp mr a.le j z u.2 (u.2+q)
  have dpq : dist u.2 (u.2+q) = dist q 0 := by simp
  rw [dpq] at k
  have n : |proj M h z u.1 u.2 (u.2+q)| ≤ sep M h z u.1 u.2 (u.2+q) := by
    unfold proj sep R
    simpa only [norm_normal,one_mul] using
      abs_real_inner_le_norm (normal (u.2+q))
        (point M (h+u.1) z u.2 - point M h z (u.2+q))
  have e := error_bound (a.trans_le r) n ((le_inv_mul_iff₀ (by positivity : 0 < 2*reach M h)).mpr
    (normal_remainder hp mr a.le j z u.2 (u.2+q)))
  have s := one_div_le_one_div_of_le (mul_pos (mul_pos zero_lt_two m) (dist_pos.mpr hq)) k
  simp only [one_div] at s
  rw [mul_inv] at s
  have ns := (norm_nonneg _).trans (b q (mem_univ _))
  rw [residual,norm_mul,major,mul_right_comm _ B,mul_assoc (d+3)]
  exact mul_le_mul (e.trans (mul_le_mul_of_nonneg_left s (by positivity))) (b _ (mem_univ _))
    (norm_nonneg _) (by positivity)

end Jump
end Toroidal
end SingleWave.Physics

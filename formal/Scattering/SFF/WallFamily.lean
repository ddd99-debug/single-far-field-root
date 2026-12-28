import SFF.FamilyContinuity
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy
open Metric Seed
namespace Central
namespace Deform

variable {X : Type} [TopologicalSpace X] {L s : ℝ}
  {U : X → ℝ} {V : X → Modes} {T : X → Direction}
  (hl : 30 ≤ L) (hs : s = a ∨ s = b)
  (cu : Continuous U) (cv : Continuous V) (ct : Continuous T)
  (hu : ∀ x, U x ∈ parameter) (hv : ∀ x, Small (V x))
include hl hs cu cv ct hu hv

lemma step_c (n : ℕ) : Continuous (fun x => step L (U x) s (V x) (T x) n) := by
  induction n with
  | zero => simpa only [step,Function.iterate_zero_apply] using
      (continuous_const (y:=(0:ℝ)) (X:=X))
  | succ n ih =>
    let r := fun x => step L (U x) s (V x) (T x) n
    have e := eval_c hl ct cv (continuous_const.add ih)
      (fun x => shifted hs (step_zone hl (hu x) hs (hv x) (T x) n))
    have k : Continuous (fun x => amp L (V x) (T x) (↑(s+r x))) := by
      simp_rw [ray_agrees]
      exact (continuous_const.mul (continuous_ofReal.comp (continuous_const.add ih))).mul e
    have p := (continuous_re.comp k).sub (((continuous_const (y:=(10:ℝ))).mul cu).mul (continuous_im.comp k))
    have d := (ih.sub (Real.continuous_sin.comp ih)).add p
    simp only [step,Function.iterate_succ_apply',update,← ofReal_add]
    exact d

theorem correction_c : Continuous (fun x => correction L (U x) s (V x) (T x)) := by
  have w : TendstoUniformly (fun n x => step L (U x) s (V x) (T x) n)
      (fun x => correction L (U x) s (V x) (T x)) atTop := by
    have e := (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2)
      (by norm_num)).mul_const (1/4:ℝ)
    rw [zero_mul] at e
    refine Metric.tendstoUniformly_iff.mpr fun ε he => ?_
    filter_upwards [e.eventually (gt_mem_nhds he)] with n hn
    intro x
    rw [dist_comm,Real.dist_eq]
    exact (geometric hl (hu x) hs (hv x) (T x) n).trans_lt hn
  exact w.continuous (Eventually.of_forall (step_c hl hs cu cv ct hu hv)).frequently

theorem height_c : Continuous (fun x => height L (U x) s (V x) (T x)) :=
  continuous_const.add (correction_c hl hs cu cv ct hu hv)

theorem rest_c : Continuous (fun x => rest L (U x) s (V x) (T x)) := by
  let r x := height L (U x) s (V x) (T x)
  have cr : Continuous r := height_c hl hs cu cv ct hu hv
  have h (x) : r x ∈ Ioo 0 8 := height_mem hl (hu x) hs (hv x) (T x)
  have e := eval_c hl ct cv cr h
  have f : Continuous (fun x => μ (T x)) := continuous_const.inner
    (continuous_subtype_val.comp ct)
  have z : Continuous (fun x => Seed.radial j₃ y₃ (r x)) := by
    have n (x) : r x ^ 4 ≠ 0 := pow_ne_zero _ (h x).1.ne'
    unfold Seed.radial j₃ y₃ A B
    fun_prop (disch:=exact n _)
  exact (((continuous_const.mul (f.pow 3)).sub (continuous_const.mul f)).div_const _).mul z |>.add
    (continuous_const.mul (continuous_im.comp e))

end Deform
end Central
end SingleWave.Physics

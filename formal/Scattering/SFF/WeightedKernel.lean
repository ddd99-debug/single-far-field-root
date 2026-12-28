import SFF.IntegralEquation
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

open Superposition

abbrev Source := Space × Space × ℂ
def K (p : Space × Source) : ℂ := p.2.2.2 * combined p.2.1 p.2.2.1 p.1
def KFar (p : ChartSpace × Source) : ℂ := p.2.2.2 * combinedChart p.2.1 p.2.2.1 p.1
def diff (p : Space × Source) : Space := p.1 - p.2.1
def diffFar (p : ChartSpace × Source) : Space := offset p.2.1 p.1

lemma kernel_joint {p : Space × Source} (h : p.1 ≠ p.2.1) :
    ContDiffAt ℝ 2 K p := by
  have g : ContDiffAt ℝ 2 diff p := by unfold diff;fun_prop
  have hh := g.norm ℝ (sub_ne_zero.mpr h)
  have k := (polar 0).smooth _ (rn h)
  have j := (polar 1).smooth _ (rn h)
  have a : ContDiffAt ℝ 2 (fun p : Space × Source => axial p.2.1 p.2.2.1 p.1) p :=
    ofRealCLM.contDiff.contDiffAt.comp p
      ((contDiffAt_fst.comp p (contDiffAt_snd.comp p contDiffAt_snd)).inner ℝ g)
  exact (contDiffAt_snd.comp p (contDiffAt_snd.comp p contDiffAt_snd)).mul
    ((contDiffAt_const.mul (a.mul (j.comp p hh))).add
      (contDiffAt_const.mul (contDiffAt_const.mul (k.comp p hh))))

lemma kernel_joint_far {p : ChartSpace × Source} (h : diffFar p ≠ 0) :
    ContDiffAt ℝ 1 KFar p := by
  have g : ContDiffAt ℝ 1 diffFar p := by unfold diffFar offset;fun_prop
  have m := g.norm ℝ h
  have a : ContDiffAt ℝ 1
      (fun p : ChartSpace × Source => axial 0 p.2.2.1 (diffFar p)) p :=
    ofRealCLM.contDiff.contDiffAt.comp p
      ((contDiffAt_fst.comp p (contDiffAt_snd.comp p contDiffAt_snd)).inner ℝ
        (g.sub contDiffAt_const))
  have d : ContDiffAt ℝ 1 (fun p : ChartSpace × Source => delay p.2.1 p.1) p := by
    refine ContDiffAt.div (f:=fun p : ChartSpace × Source =>
      -2*inner ℝ p.1.2 p.2.1+p.1.1*‖p.2.1‖^2) (g:=fun p => ‖diffFar p‖+1)
      ?_ (m.add contDiffAt_const) (by positivity)
    simp only [← real_inner_self_eq_norm_sq]
    have z : ContDiffAt ℝ 1 (fun p : ChartSpace × Source => p.2.1) p :=
      contDiffAt_fst.comp p contDiffAt_snd
    exact (contDiffAt_const.mul ((contDiffAt_snd.comp p contDiffAt_fst).inner ℝ z)).add
      ((contDiffAt_fst.comp p contDiffAt_fst).mul (z.inner ℝ z))
  have q := (ofRealCLM.contDiff.contDiffAt.comp p m).inv
    (ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr h))
  have t := (contDiffAt_const (c:=I)).mul (ofRealCLM.contDiff.contDiffAt.comp p d)
  have w : ContDiffAt ℝ 1 (fun p : ChartSpace × Source => ↑p.1.1 * (↑‖diffFar p‖:ℂ)⁻¹) p :=
    (ofRealCLM.contDiff.contDiffAt.comp p (contDiffAt_fst.comp p contDiffAt_fst)).mul q
  exact (contDiffAt_snd.comp p (contDiffAt_snd.comp p contDiffAt_snd)).mul
    ((contDiffAt_const.mul (((t.cexp.mul a).mul
      ((blade_smooth 1).contDiffAt.comp p w)).mul (q.pow (1+1)))).add
     (contDiffAt_const.mul (((t.cexp.mul contDiffAt_const).mul
      ((blade_smooth 0).contDiffAt.comp p w)).mul (q.pow (0+1)))))

lemma weighted_pde {s : Source} {x : Space} (hx : x ≠ s.1) :
    Helmholtz 1 (slice K s) x := by
  have h := kernel_pde hx s.2.1
  change Helmholtz 1 (s.2.2 • combined s.1 s.2.1) x
  simpa using pde_lin h h s.2.2 0

end SingleWave.Physics

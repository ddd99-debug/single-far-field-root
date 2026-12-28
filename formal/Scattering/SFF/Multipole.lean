import SFF.SolidZonal
import SFF.Orders
noncomputable section
open Set Filter Topology InnerProductSpace Laplacian Complex
namespace SingleWave.Physics
open Energy

open Seed

def ric (n : ℕ) (r : ℝ) : ℂ := F 1 0 n r + I * F 0 1 n r
def radialMode (n : ℕ) (r : ℝ) := ric n r / (r:ℂ)^(n+1)
def modeD (n : ℕ) (r : ℝ) := -ric (n+1) r / (r:ℂ)^(n+1)
def modeE (n : ℕ) (r : ℝ) := -radialMode n r - 2*((n:ℂ)+1)/(r:ℂ)*modeD n r

lemma F_c (a b : ℝ) {r : ℝ} (p : 0 < r) (n : ℕ) : ContDiffAt ℝ 2 (F a b n) r := by
  induction n using Nat.twoStepInduction with
  | zero => change ContDiffAt ℝ 2 (fun t => a*Real.sin t - b*Real.cos t) r;fun_prop
  | one =>
    have := p.ne'
    change ContDiffAt ℝ 2 (fun t => (a*Real.sin t-b*Real.cos t)/t -
      (a*Real.cos t+b*Real.sin t)) r
    fun_prop
  | more n j k =>
    exact ((contDiffAt_const.div contDiffAt_id p.ne').mul k).sub j

lemma ric_c {r : ℝ} (p : 0 < r) (n : ℕ) : ContDiffAt ℝ 2 (ric n) r :=
  (ofRealCLM.contDiff.contDiffAt.comp r (F_c 1 0 p n)).add
    (contDiffAt_const.mul (ofRealCLM.contDiff.contDiffAt.comp r (F_c 0 1 p n)))

lemma ric_d {r : ℝ} (p : 0 < r) (n : ℕ) :
    HasDerivAt (ric n) (((n:ℂ)+1)/(r:ℂ)*ric n r - ric (n+1) r) r ∧
    HasDerivAt (ric (n+1)) (ric n r - ((n:ℂ)+1)/(r:ℂ)*ric (n+1) r) r := by
  obtain ⟨j,l⟩ := deriv_pair 1 0 n r p
  obtain ⟨y,m⟩ := deriv_pair 0 1 n r p
  constructor
  · convert! j.ofReal_comp.add (y.ofReal_comp.const_mul I) using 1
    simp only [ric,D]
    push_cast
    ring
  · convert! l.ofReal_comp.add (m.ofReal_comp.const_mul I) using 1
    simp only [ric]
    push_cast
    ring

theorem polar (n : ℕ) : Scalar (radialMode n) (modeD n) (modeE n) := by
  refine ⟨fun r p => ?_, fun r p => ?_,fun r p => ?_⟩
  · have c : ContDiffAt ℝ 2 (fun y : ℝ => (y:ℂ)^(n+1)) r :=
      ofRealCLM.contDiff.contDiffAt.pow (n+1)
    have h := ric_c p n
    have t : (r:ℂ)^(n+1) ≠ 0 := pow_ne_zero _ (ofReal_ne_zero.mpr p.ne')
    unfold radialMode
    simp only [div_eq_mul_inv]
    exact h.mul (c.inv t)
  · have t := ofReal_ne_zero.mpr p.ne'
    convert! (ric_d p n).1.div (((hasDerivAt_id' r).ofReal_comp).pow (n+1))
      (pow_ne_zero _ t) using 1
    simp only [Pi.pow_apply]
    simp only [modeD,ofReal_one,Nat.add_sub_cancel,Nat.cast_succ,pow_succ]
    field_simp
    ring
  · have t := ofReal_ne_zero.mpr p.ne'
    convert! (ric_d p n).2.neg.div (((hasDerivAt_id' r).ofReal_comp).pow (n+1))
      (pow_ne_zero _ t) using 1
    simp only [Pi.pow_apply,Pi.neg_apply]
    simp only [modeD,modeE,radialMode,ofReal_one,Nat.add_sub_cancel,Nat.cast_succ,pow_succ]
    field_simp
    ring

def multipole (y : Space) (n : ℕ) (u : Wave) : Wave := u * lift y (radialMode n)

theorem multipole_pde {y x : Space} {u : Wave} {n : ℕ} (s : Solid y n u) (hx : x ≠ y) :
    Helmholtz 1 (multipole y n u) x := by
  have a := s.smooth x
  have b := (polar n).regular hx
  refine ⟨a.mul b,?_⟩
  rw [multipole,lap_mul a b,s.harmonic,_root_.one_pow,one_smul,Pi.mul_apply,
    (polar n).gradient hx,s.euler _ hx,(polar n).laplacian hx]
  change _ + u x * radialMode n (R y x) = 0
  simp only [modeE,radial]
  have := ofReal_ne_zero.mpr (rn hx).ne'
  field_simp
  ring

end SingleWave.Physics

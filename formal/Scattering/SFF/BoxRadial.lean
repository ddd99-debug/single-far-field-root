import SFF.Divide
open Set
namespace SingleWave.Box

open Seed

def rr (x t u : B) : ℕ → B
  | 0 => t
  | 1 => u
  | n+2 => rr x t u (n+1) - (x*x * rr x t u n) /
      ((2*lit n+1)*(2*lit n+3))

def i (x : B) := rr x co (co+x*si)
def j (x : B) := rr x si (si-x*co)
def rq := ra / rb
def partD (n : ℕ) := (j ra n * j ra n) + (i ra n * i ra n)
def rRe (n : ℕ) := (j ra n * j rb n + i ra n * i rb n) / partD n * power rq (n+1)
def rIm (n : ℕ) := (i ra n * j rb n - j ra n * i rb n) / partD n * power rq (n+1)
def al := -recip (ra*rb)
def bc (x : B) := 15-6*(x*x)
def be := -recip (rb*rb*(power rq 4*(bc rb/bc ra)))

lemma hq : Has rq q := ha.div hb
lemma hal : Has al alpha := (ha.mul hb).inv.neg
lemma hbe : Has be beta := by
  rw [beta,E,A,A,sq,sq]
  exact ((hb.mul hb).mul ((hq.power 4).mul
    ((n15.sub (n6.mul (hb.mul hb))).div (n15.sub (n6.mul (ha.mul ha)))))).inv.neg

lemma general_rr {x t u : B} {r : ℝ} {f : ℕ → ℝ} (hr : Has x r)
    (e : Has t (f 0)) (g : Has u (f 1))
    (d : ∀ n, f (n+2) = f (n+1) - r^2 * f n / den n) (n : ℕ) :
    Has (rr x t u n) (f n) := by
  induction n using Nat.twoStepInduction with
  | zero => exact e
  | one => exact g
  | more n p s =>
    rw [d,sq]
    have a := n2.mul (has_lit n)
    exact s.sub (((hr.mul hr).mul p).div ((a.add n1).mul (a.add n3)))

lemma jr_step {x : ℝ} (hx : 0 < x) (n : ℕ) :
    jr x (n+2) = jr x (n+1) - x^2*jr x n/den n := by
  have := df_pos n
  simp only [jr,J,F,df,den,Nat.cast_succ]
  rw [show (2:ℝ)*((n:ℝ)+1)+1=2*n+3 by ring]
  field_simp
  ring

lemma base {x : B} {r : ℝ} (h : Has x r) (p : 0 < r)
    (s : Real.sin r = Real.sin a) (c : Real.cos r = Real.cos a) (n : ℕ) :
    Has (i x n) (ir r n) ∧ Has (j x n) (jr r n) := by
  refine ⟨general_rr h ?_ ?_ (ir_step p) n,general_rr h ?_ ?_ (jr_step p) n⟩
  · rw [ir_zero,c];exact hc
  · rw [ir_one p,c,s];exact hc.add (h.mul hs)
  · simpa [jr,J,F,df,s] using hs
  · rw [jr_one p,s,c];exact hs.sub (h.mul hc)

lemma imag_ratio (n : ℕ) :
    (ratio n).im = (ir a n * jr b n - jr a n * ir b n) / (jr a n ^2+ir a n ^2)*q^(n+1) := by
  have ap := a_pos
  have bp := b_pos
  have h := df_pos n
  have aa : sphY n a = -(ir a n * df n / a^(n+1)) := by rw [←ir_field ap,neg_neg]
  have bb : sphY n b = -(ir b n * df n / b^(n+1)) := by rw [←ir_field bp,neg_neg]
  simp only [ratio,hankel,H,Complex.div_im,Complex.normSq_apply,Complex.add_re,
    Complex.add_im,Complex.mul_im,Complex.mul_re,Complex.I_re,Complex.I_im,Complex.ofReal_re,
    Complex.ofReal_im,zero_mul,one_mul,mul_zero,sub_zero,add_zero,zero_add]
  rw [aa,bb,jr_field ap,jr_field bp,q,div_pow]
  simp only [neg_mul_neg]
  rw [show (jr a n * df n / a^(n+1))*(jr a n * df n / a^(n+1)) +
      (ir a n * df n / a^(n+1))*(ir a n * df n / a^(n+1)) =
      (jr a n ^ 2 + ir a n ^ 2) * (df n / a^(n+1))^2 by ring]
  simp only [div_eq_mul_inv,mul_inv_rev]
  field_simp
  ring

theorem ratio_box (n : ℕ) : Has (rRe n) (ratio n).re ∧ Has (rIm n) (ratio n).im := by
  obtain ⟨ai,aj⟩ := base ha a_pos rfl rfl n
  obtain ⟨bi,bj⟩ := base hb b_pos (by simp [b]) (by simp [b]) n
  rw [real_ratio,coreReal,imag_ratio,sq,sq]
  have w := (aj.mul aj).add (ai.mul ai)
  exact ⟨(((aj.mul bj).add (ai.mul bi)).div w).mul (hq.power _),
    (((ai.mul bj).sub (aj.mul bi)).div w).mul (hq.power _)⟩

end SingleWave.Box

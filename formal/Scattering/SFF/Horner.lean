import SFF.MatrixFamily
open Set
namespace SingleWave.Box

open Seed

def stepJ (x : B) (n m : ℕ) := x*x / ((2*lit m+2)*(2*lit n+2*lit m+3))
def horn (x : B) (n : ℕ) : ℕ → ℕ → B
  | _, 0 => ⟨-2*S,2*S,true⟩
  | m, t+1 => 1 - stepJ x n m * horn x n (m+1) t

def pref (x : B) : ℕ → B
  | 0 => 1
  | n+1 => pref x n * x / (2*lit n+3)

def js (x : B) (n : ℕ) := pref x n * horn x n 0 25

noncomputable section
def quotJ (r : ℝ) (n m : ℕ) := r*r / ((2*m+2)*(2*n+2*m+3):ℝ)
lemma stepJ_ok {x : B} {r} (h : Has x r) (n m : ℕ) : Has (stepJ x n m) (quotJ r n m) :=
  (h.mul h).div (((n2.mul (has_lit m)).add n2).mul
    (((n2.mul (has_lit n)).add (n2.mul (has_lit m))).add n3))

lemma jt_next (r : ℝ) (n m : ℕ) : jt n r (m+1) = jt n r m * -quotJ r n m := by
  rw [jt,jt,quotJ,coeff_shift,coeff_succ,pow_succ,show 2*(m+1)+n+1=2*m+n+1+2 by omega,
    pow_add r (2*m+n+1)]
  field_simp

lemma jt_tail_bound {r : ℝ} (hr : 0 < r) (h7 : r ≤ 7) (n m : ℕ) (hm : 25 ≤ m) :
    |∑' j, jt n r (j+m)| ≤ |jt n r m| * 2 := by
  have small (j : ℕ) : |quotJ r n (j+m)| ≤ 1/2 := by
    rw [quotJ,abs_of_nonneg (by positivity),div_le_div_iff₀ (by positivity) (by norm_num)]
    have lm : (25:ℝ) ≤ m := by exact_mod_cast hm
    have b : (52:ℝ)*53 ≤ (2*↑(j+m)+2)*(2*n+2*↑(j+m)+3) := by
      push_cast; gcongr <;> linarith
    nlinarith
  have h (j : ℕ) : ‖jt n r (j+m)‖ ≤ |jt n r m| *(1/2:ℝ)^j := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [Nat.succ_add,jt_next,norm_mul,Real.norm_eq_abs (-_),abs_neg,pow_succ,←mul_assoc]
      exact mul_le_mul ih (small j) (abs_nonneg _) (by positivity)
  have g := (hasSum_geometric_of_lt_one (r := (1/2:ℝ)) (by norm_num) (by norm_num)).mul_left
    |jt n r m|
  have le := g.summable.of_nonneg_of_le (fun j => norm_nonneg (jt n r (j+m))) h
  have b := (norm_tsum_le_tsum_norm le).trans (le.tsum_le_tsum h g.summable)
  rw [g.tsum_eq,Real.norm_eq_abs] at b
  norm_num at b
  exact b

lemma horn_ok {x : B} {r} (h : Has x r) (p : 0 < r) (l : r ≤ 7) (n m t : ℕ)
    (hm : 25 ≤ m+t) :
    ∃ y, Has (horn x n m t) y ∧ ∑' j, jt n r (j+m) = jt n r m*y := by
  induction t generalizing m with
  | zero =>
    have a : jt n r m ≠ 0 := by unfold jt;exact mul_ne_zero (mul_ne_zero
      (pow_ne_zero _ (by norm_num)) (pow_ne_zero _ p.ne')) (coeff_pos n m).ne'
    refine ⟨(∑' j, jt n r (j+m))/jt n r m,?_,(mul_div_cancel₀ _ a).symm⟩
    intro _
    have w : |(∑' j, jt n r (j+m))/jt n r m| ≤ 2 := by
      rw [abs_div,div_le_iff₀ (abs_pos.mpr a),mul_comm]
      exact jt_tail_bound p l n m hm
    norm_num [horn,val,S]
    exact abs_le.mp w
  | succ t ih =>
    obtain ⟨y,h₁,e⟩ := ih (m+1) (by omega)
    refine ⟨_,n1.sub ((stepJ_ok h n m).mul h₁),?_⟩
    have g := (summable_nat_add_iff m).mpr (jt_sum n p).summable
    rw [g.tsum_eq_zero_add]
    simp only [zero_add,Nat.add_assoc,Nat.add_comm 1 m] at *
    rw [e,jt_next]
    ring

lemma pref_ok {x : B} {r} (h : Has x r) (n : ℕ) : Has (pref x n) (r^n/oddFactor n) := by
  induction n with
  | zero => simpa [oddFactor,pref] using n1
  | succ n ih =>
    rw [pref,pow_succ,oddFactor,show r^n*r/((2*n+3:ℝ)*oddFactor n) =
      (r^n/oddFactor n)*r/(2*n+3:ℝ) by simp only [div_eq_mul_inv,mul_inv_rev];ring]
    exact (ih.mul h).div ((n2.mul (has_lit n)).add n3)

theorem js_ok {x : B} {r} (h : Has x r) (p : 0 < r) (l : r ≤ 7) (n) :
    Has (js x n) (sphJ n r) := by
  obtain ⟨y,hy,e⟩ := horn_ok h p l n 0 25 le_rfl
  simp only [add_zero,(jt_sum n p).tsum_eq] at e
  have c : coeff n 0 = (oddFactor n)⁻¹ := by
    rw [←one_div,eq_div_iff (oddFactor_pos _).ne',mul_comm,coeff_zero]
  rw [sphJ,e,jt,c]
  simp only [mul_zero,zero_add,pow_zero,one_mul,pow_succ]
  rw [show r^n*r*(oddFactor n)⁻¹*y/r = r^n/oddFactor n*y by field_simp]
  exact (pref_ok h n).mul hy

end
end SingleWave.Box

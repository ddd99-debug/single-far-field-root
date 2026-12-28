import SFF.DiskCoefficient
import Mathlib.Analysis.Calculus.SmoothSeries
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Disk

def powTerm (n m : ℕ) (s : ℝ) := s^m / (↑(m !)*↑((n+m)!))
def series (n : ℕ) (s : ℝ) := ∑' m, powTerm n m s
def cylinder (n : ℕ) (r : ℝ) := (r/2)^n * series n (-((r/2)^2))

lemma powTerm_bound (n m : ℕ) {s : ℝ} (hs : s ∈ Ioo (-(1/2):ℝ) (1/2)) :
    ‖powTerm n m s‖ ≤ (1/2:ℝ)^m := by
  rw [powTerm,Real.norm_eq_abs,abs_div,abs_pow,abs_of_nonneg (by positivity : (0:ℝ) ≤ ↑(m !)*↑((n+m)!))]
  have k : (1:ℝ) ≤ ↑(m !) * ↑((n+m)!) := by
    exact one_le_mul_of_one_le_of_one_le (by exact_mod_cast Nat.factorial_pos m)
      (by exact_mod_cast Nat.factorial_pos (n+m))
  exact (div_le_self (by positivity) k).trans (pow_le_pow_left₀ (abs_nonneg s)
    (abs_le.mpr ⟨hs.1.le,hs.2.le⟩) _)

lemma powTerm_diff (n m : ℕ) (s : ℝ) :
    HasDerivAt (powTerm n (m+1)) (powTerm (n+1) m s) s := by
  convert! (((hasDerivAt_id' s).pow (m+1)).div_const
    ((↑((m+1)!):ℝ)*↑((n+(m+1))!))) using 1
  rw [powTerm,Nat.factorial_succ,show n+(m+1) = n+1+m by omega]
  simp only [Nat.add_sub_cancel,Nat.cast_mul,Nat.cast_succ,mul_one]
  field_simp

lemma series_at {s : ℝ} (hs : s ∈ Ioo (-(1/2):ℝ) (1/2)) (n : ℕ) :
    HasDerivAt (series n) (series (n+1) s) s := by
  have h := summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  have q (y) (hy : y ∈ Ioo (-(1/2):ℝ) (1/2)) : Summable (fun m => powTerm n m y) :=
    h.of_norm_bounded (fun m => powTerm_bound n m hy)
  have e := hasDerivAt_tsum_of_isPreconnected (g := fun m => powTerm n (m+1))
    (g' := fun m => powTerm (n+1) m) h isOpen_Ioo isPreconnected_Ioo
    (fun m y _ => powTerm_diff n m y) (fun m _ hy => powTerm_bound _ m hy)
    hs ((summable_nat_add_iff 1).mpr (q s hs)) hs
  apply (e.const_add (powTerm n 0 s)).congr_of_eventuallyEq
  filter_upwards [isOpen_Ioo.mem_nhds hs] with y hy
  rw [series,(q y hy).tsum_eq_zero_add]
  simp only [powTerm,pow_zero]

lemma at_h (n : ℕ) : cylinder n h = J n := by
  rw [cylinder,h,mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0)]
  rfl

lemma cylinder_deriv (n : ℕ) :
    HasDerivAt (cylinder n) ((n:ℝ)/h * J n - J (n+1)) h := by
  have a := (hasDerivAt_id' h).div_const 2
  have b := (a.pow 2).neg
  have c := series_at (s := -((h/2)^2)) (by norm_num [h,x]) n
  have t := (a.pow n).mul (c.comp h b)
  convert! t using 1
  rw [←at_h,←at_h,cylinder,cylinder]
  simp only [Function.comp_apply,Pi.pow_apply,Pi.neg_apply,show (2:ℕ)-1 = 1 by rfl,pow_one]
  have hp := radius.1
  cases n with
  | zero => simp;ring
  | succ n =>
    simp only [Nat.add_sub_cancel,Nat.cast_succ,pow_succ]
    field_simp
    ring

end SingleWave.Disk

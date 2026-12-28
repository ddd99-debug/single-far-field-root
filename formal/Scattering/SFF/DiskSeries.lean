import SFF.FourPhases
import Mathlib.NumberTheory.Harmonic.EulerMascheroni
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Disk

/-- Half the scaled disk radius for the normalized frequency. -/
def x : ℝ := 1/1024
def h : ℝ := 2*x
lemma pos : 0 < x := by norm_num [x]
lemma small : x^2 ≤ 1/1024 := by norm_num [x]
lemma radius : 0 < h ∧ h = 1/512 := by norm_num [h,x]

def psi (m : ℕ) : ℝ :=
  (∑ i ∈ Finset.range m, 1/((i:ℝ)+1)) - eulerMascheroniConstant

def term (n m : ℕ) : ℝ := (-x^2)^m / (↑(m !)*↑((n+m)!))
def logarithmic (n m : ℕ) := (psi m + psi (n+m)) * term n m
def principal (n : ℕ) := ∑ m ∈ Finset.range n,
  (↑((n-m-1)!) : ℝ) / ↑(m !) * (x^2)^m

/-- The regular series and the integer-order second-kind series at h. -/
def J (n : ℕ) := x^n * ∑' m, term n m
def Y (n : ℕ) :=
  (-principal n / x^n + 2*log x*J n - x^n * ∑' m, logarithmic n m) / π

lemma psi_bound (n : ℕ) : |psi n| ≤ (n:ℝ)+1 := by
  let s := ∑ i ∈ Finset.range n, 1/((i:ℝ)+1)
  have a : 0 ≤ s := by unfold s;positivity
  have b : s ≤ n := by
    calc
      _ ≤ ∑ _i ∈ Finset.range n, (1:ℝ) :=
        Finset.sum_le_sum (fun i _ => (div_le_one (by positivity : (0:ℝ) < i+1)).mpr
          (by simp))
      _ = _ := by simp
  change |s-eulerMascheroniConstant| ≤ _
  rw [abs_le]
  constructor <;> linarith [one_half_lt_eulerMascheroniConstant,
    eulerMascheroniConstant_lt_two_thirds,show (0:ℝ) ≤ n by positivity]

lemma term_bound (n m : ℕ) : ‖term n m‖ ≤ (x^2)^m / ↑(n !) := by
  rw [term,Real.norm_eq_abs,abs_div,abs_pow,abs_neg,abs_of_nonneg (sq_nonneg _),
    abs_of_nonneg (by positivity)]
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  exact le_trans (show (↑(n !):ℝ) ≤ ↑((n+m)!) by
    exact_mod_cast Nat.factorial_le (Nat.le_add_right n m))
    (le_mul_of_one_le_left (by positivity) (by exact_mod_cast Nat.factorial_pos m))

lemma regular_major (n : ℕ) : Summable (term n) ∧
    |∑' m, term n m| ≤ 2 ∧ (1/2:ℝ)/↑(n !) ≤ ∑' m, term n m := by
  have e := hasSum_geometric_of_lt_one (sq_nonneg x) (by norm_num [x] : x^2 < 1)
  have f := e.div_const (↑(n !):ℝ)
  have s : Summable (term n) := f.summable.of_norm_bounded (term_bound n)
  have u := s.norm.tsum_le_tsum (term_bound n) f.summable
  rw [f.tsum_eq] at u
  have t : (1-x^2)⁻¹ ≤ 3/2 := by norm_num [x]
  have a : (1:ℝ) ≤ ↑(n !) := by exact_mod_cast Nat.factorial_pos n
  refine ⟨s,?_,?_⟩
  · apply le_trans (b := ∑' m, ‖term n m‖)
    · exact norm_tsum_le_tsum_norm (f := term n) s.norm
    exact u.trans ((div_le_iff₀ (by positivity)).mpr (by linarith only [a,t]))
  have sr : Summable (fun m : ℕ => term n (m+1)) := (summable_nat_add_iff 1).mpr s
  have r := norm_tsum_le_tsum_norm sr.norm
  rw [s.norm.tsum_eq_zero_add] at u
  rw [s.tsum_eq_zero_add]
  have j : term n 0 = 1/(↑(n !):ℝ) := by simp [term]
  rw [j,norm_of_nonneg (by positivity)] at u
  rw [j]
  have k := div_le_div_of_nonneg_right t (by positivity : (0:ℝ) ≤ ↑(n !))
  rw [show (3/2:ℝ) / ↑(n !) = 3/2*(1/↑(n !):ℝ) by ring] at k
  rw [Real.norm_eq_abs] at r
  rw [show (1/2:ℝ) / ↑(n !) = 1/2*(1/↑(n !):ℝ) by ring]
  linarith only [(abs_le.mp r).1,u,k]

end SingleWave.Disk

import SFF.TailRatio
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def correction (x y : ℝ) := (1+x*y) / (1+x^2)
def angleError (x y : ℝ) := (y-x) / (1+x^2)

lemma quotient (x y p t : ℝ) (hp : p ≠ 0) (ht : t ≠ 0) :
    let z : ℂ := ((y:ℂ)+Complex.I*t) / ((x:ℂ)+Complex.I*p)
    z.re = (-t / -p)*correction (x / -p) (y / -t) ∧
    z.im = (-t / -p)*angleError (x / -p) (y / -t) := by
  have d : 0 < x*x+p*p := by nlinarith [sq_pos_of_ne_zero hp]
  have e : 0 < 1+(x / -p)^2 := by positivity
  simp only [Complex.div_re,Complex.div_im,Complex.normSq_apply,Complex.add_re,
    Complex.add_im,Complex.mul_im,Complex.mul_re,Complex.I_re,Complex.I_im,Complex.ofReal_re,
    Complex.ofReal_im,zero_mul,one_mul,mul_zero,sub_zero,add_zero,zero_add]
  unfold correction angleError
  constructor <;> field_simp <;> ring

lemma transfer_eq {n : ℕ} (hn : 32 ≤ n) :
    (ratio n).re = principal n * correction (smallRatio a n) (smallRatio b n) ∧
    (ratio n).im = principal n * angleError (smallRatio a n) (smallRatio b n) := by
  rw [principal_eq hn]
  have ha := inner_region.irregular_pos hn
  have hb := outer_region.irregular_pos hn
  exact quotient _ _ _ _ (by linarith) (by linarith)

lemma perturb {x y : ℝ} (a₀ : |x| ≤ tiny) (b₀ : |y| ≤ tiny) :
    0.9999 ≤ correction x y ∧ correction x y ≤ 1.0001 ∧
      |angleError x y| ≤ 1/10^19*correction x y := by
  have xy := (abs_mul x y).le.trans (mul_le_mul a₀ b₀ (abs_nonneg _) ((abs_nonneg _).trans a₀))
  have xx := (abs_mul x x).le.trans (mul_le_mul a₀ a₀ (abs_nonneg _) ((abs_nonneg _).trans a₀))
  have yx := (abs_sub _ _).trans (add_le_add b₀ a₀)
  have d : 0 < 1+x^2 := by positivity
  unfold tiny at *
  rw [abs_le] at xy xx
  unfold correction angleError
  rw [le_div_iff₀ d,div_le_iff₀ d,abs_div,abs_of_pos d,←mul_div_assoc,div_le_div_iff_of_pos_right d]
  refine ⟨?_,?_,?_⟩ <;> linarith [sq_nonneg x,xy.1,xy.2,xx.2]

lemma compare_real {n : ℕ} (hn : 32 ≤ n) :
    0.9999 * principal n ≤ (ratio n).re ∧ (ratio n).re ≤ 1.0001 * principal n ∧
      |(ratio n).im| ≤ (1/10^19)*(ratio n).re := by
  obtain ⟨p,s,e⟩ := perturb (inner_region.tiny_ratio hn) (outer_region.tiny_ratio hn)
  have j := principal_pos hn
  obtain ⟨r,i⟩ := transfer_eq hn
  rw [r,i,abs_mul,abs_of_pos j,mul_comm (0.9999:ℝ),mul_comm (1.0001:ℝ),
    mul_left_comm (1/10^19:ℝ)]
  exact ⟨mul_le_mul_of_nonneg_left p j.le,mul_le_mul_of_nonneg_left s j.le,
    mul_le_mul_of_nonneg_left e j.le⟩

lemma positive_real {n : ℕ} (hn : 32 ≤ n) : 0 < (ratio n).re :=
  lt_of_lt_of_le (mul_pos (by norm_num) (principal_pos hn)) (compare_real hn).1

lemma transfer_size {n : ℕ} (hn : 32 ≤ n) :
    0.2*q^(n+1) ≤ (ratio n).re ∧ ‖ratio n‖ ≤ 6*q^(n+1) := by
  obtain ⟨p,s,e⟩ := compare_real hn
  obtain ⟨l,u⟩ := principal_bound hn
  have j := principal_pos hn
  constructor
  · linarith
  · have tr := Complex.norm_le_abs_re_add_abs_im (ratio n)
    rw [abs_of_pos (positive_real hn)] at tr
    linarith

end SingleWave.Seed

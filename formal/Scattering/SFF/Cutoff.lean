import SFF.Forward
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

/-- Squared weight. R = exp(2σ). -/
def sqWeight (R : ℝ) (n : ℕ) := R^n / Real.sqrt ((n:ℝ)+1)
def Hilbert (R : ℝ) (v : Seq) := Summable (fun n => sqWeight R n * v n^2)

def regularize (W : Seq) (A : ℝ) (n : ℕ) := min (W n) (A*(9/10)^n)
structure Mild (W : Seq) : Prop where
  nn : ∀ i, 0 ≤ W i
  ratio : ∀ i, ∀ j < 10, W i ≤ 4*W (i+j)

lemma weight_mild {R : ℝ} (p : 1 ≤ R) : Mild (sqWeight R) := by
  have pr := zero_lt_one.trans_le p
  refine ⟨fun i => by unfold sqWeight;positivity,?_⟩
  intro i j hj
  have c : √((↑(i+j):ℝ)+1) ≤ 4*√((i:ℝ)+1) := by
    rw [Real.sqrt_le_iff,mul_pow,Real.sq_sqrt (by positivity)]
    push_cast
    exact ⟨by positivity,by linarith [show (j:ℝ)<10 by exact_mod_cast hj]⟩
  have d : R^i ≤ R^(i+j) := pow_le_pow_right₀ p (by omega)
  rw [sqWeight,sqWeight,←mul_div_assoc,div_le_div_iff₀ (by positivity) (by positivity)]
  exact (mul_le_mul d c (by positivity) (by positivity)).trans_eq (by ring)

variable {W : Seq} {A : ℝ}

lemma Mild.reg (h : Mild W) (p : 0 ≤ A) : Mild (regularize W A) := by
  refine ⟨fun i => le_min (h.nn _) (by positivity),?_⟩
  intro i j hj
  rw [regularize,regularize,mul_min_of_nonneg _ _ (by norm_num)]
  apply le_min (min_le_of_left_le (h.ratio i j hj))
  apply min_le_of_right_le
  have c : (1:ℝ) ≤ 4*(9/10)^j := by
    have d := pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 9/10) (by norm_num)
      (le_of_lt hj)
    linarith
  rw [pow_add]
  linarith only [mul_le_mul_of_nonneg_left c (by positivity : (0:ℝ) ≤ A*(9/10)^i)]

lemma retain (W : Seq) (N : ℕ) : ∃ A : ℝ, 0 ≤ A ∧
    ∀ i ∈ Finset.range N, regularize W A i = W i := by
  obtain ⟨c,h⟩ := ((Finset.range N).finite_toSet.image (fun i => W i / (9/10)^i)).bddAbove
  refine ⟨max c 0,le_max_right ..,fun i hi => min_eq_left ?_⟩
  exact (div_le_iff₀ (by positivity)).mp ((h (mem_image_of_mem _ hi)).trans (le_max_left ..))

lemma reg_sum (h : Mild W) (p : 0 ≤ A) {m : ℝ} {v : Seq} (b : ∀ i, |v i| ≤ m) :
    Summable (fun i => regularize W A i * v i ^ 2) := by
  have s := ((summable_geometric_of_lt_one (r := (9/10:ℝ)) (by norm_num)
    (by norm_num)).mul_left A).mul_right (m^2)
  apply s.of_nonneg_of_le (fun i => mul_nonneg ((h.reg p).nn i) (sq_nonneg _))
  intro i
  exact mul_le_mul (min_le_right ..) (by simpa using pow_le_pow_left₀ (abs_nonneg _) (b i) 2)
    (sq_nonneg _) (by positivity)

lemma peak_energy (h : Mild W) (v : Seq) (n : ℕ) :
    W n * peak v n^2 ≤ 4*∑ j ∈ Finset.range 10, W (n+j)*v (n+j)^2 := by
  obtain ⟨j,hj,e⟩ := peak_eq v n
  rw [e,sq_abs]
  apply (mul_le_mul_of_nonneg_right (h.ratio n j hj) (sq_nonneg _)).trans
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  exact Finset.single_le_sum (f := fun i => W (n+i)*v (n+i)^2)
    (fun i _ => mul_nonneg (h.nn _) (sq_nonneg _)) (Finset.mem_range.mpr hj)

end SingleWave.Seed

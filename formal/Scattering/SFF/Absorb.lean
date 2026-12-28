import SFF.Cutoff
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

open Finset
open scoped BigOperators
variable {W v f : Seq} {R m : ℝ}

lemma peak_partial (h : Mild W) (s : Summable (fun n => W n * v n ^ 2)) (N : ℕ) :
    ∑ n ∈ Finset.range N, W n * peak v n ^ 2 ≤ 40*(∑' n, W n * v n^2) := by
  have t (j : ℕ) : ∑ n ∈ Finset.range N, W (n+j)*v (n+j)^2 ≤ ∑' n, W n * v n^2 := by
    have e := s.sum_le_tsum ((Finset.range N).image (fun n => n+j))
      (fun i _ => mul_nonneg (h.nn i) (sq_nonneg _))
    rw [sum_image (fun a _ b _ e => Nat.add_right_cancel e)] at e
    exact e
  apply (sum_le_sum (s := Finset.range N) (fun i _ => peak_energy h v i)).trans
  rw [←mul_sum,sum_comm]
  have p := sum_le_sum (s := Finset.range 10) (fun j _ => t j)
  simp only [sum_const,card_range,nsmul_eq_mul,Nat.cast_ofNat] at p
  linarith only [p]

lemma peak_sum (h : Mild W) (s : Summable (fun n => W n * v n ^ 2)) :
    Summable (fun n => W n * peak v n^2) :=
  summable_of_sum_range_le (fun i => mul_nonneg (h.nn i) (sq_nonneg _)) (peak_partial h s)

/-- Uniform bound before removing the auxiliary decaying cutoff. -/
theorem absorbed (h : Mild W) (hf : ∀ n, 0 ≤ f n) (s : Summable (fun i => W i*f i))
    (b : ∀ i, |v i| ≤ m) (le : ∀ i, v i^2 ≤ f i + 0.01*peak v i^2)
    {A : ℝ} (p : 0 ≤ A) :
    ∑' i, regularize W A i * v i^2 ≤ 2*(∑' i, W i*f i) := by
  let Z := regularize W A
  have t := reg_sum h p b
  let x := ∑' i, Z i * v i^2
  let y := ∑' i, W i * f i
  have g : 0 ≤ y := tsum_nonneg (fun i => mul_nonneg (h.nn i) (hf i))
  have key : x ≤ y + 0.01*(40*x) := by
    apply t.tsum_le_of_sum_range_le
    intro N
    have loc (i : ℕ) : Z i * v i^2 ≤ W i*f i + 0.01*(Z i * peak v i^2) := by
      have r : Z i ≤ W i := min_le_left ..
      linarith only [mul_le_mul_of_nonneg_left (le i) ((h.reg p).nn i),
        mul_le_mul_of_nonneg_right r (hf i)]
    apply (sum_le_sum (s := Finset.range N) (fun i _ => loc i)).trans
    rw [sum_add_distrib,←mul_sum]
    exact add_le_add (s.sum_le_tsum _ (fun i _ => mul_nonneg (h.nn _) (hf _)))
      (mul_le_mul_of_nonneg_left (peak_partial (h.reg p) t N) (by norm_num))
  change x ≤ 2*y
  linarith

theorem remove_cutoff (h : Mild W) (hf : ∀ n, 0 ≤ f n) (s : Summable (fun i => W i*f i))
    (b : ∀ i, |v i| ≤ m) (le : ∀ i, v i^2 ≤ f i + 0.01*peak v i^2) :
    Summable (fun i => W i * v i^2) ∧ ∑' i, W i*v i^2 ≤ 2*(∑' i, W i*f i) := by
  have e (N : ℕ) : ∑ i ∈ Finset.range N, W i * v i^2 ≤ 2*(∑' i, W i*f i) := by
    obtain ⟨A,p,a⟩ := retain W N
    have eq := sum_congr (s₁ := Finset.range N) rfl (fun i hi => congrArg (· * v i^2) (a i hi))
    rw [←eq]
    exact ((reg_sum h p b).sum_le_tsum _ (fun _ _ =>
      mul_nonneg ((h.reg p).nn _) (sq_nonneg _))).trans (absorbed h hf s b le p)
  have t := summable_of_sum_range_le (f := fun i => W i*v i^2)
    (fun i => mul_nonneg (h.nn i) (sq_nonneg _)) e
  exact ⟨t,t.tsum_le_of_sum_range_le e⟩

end SingleWave.Seed

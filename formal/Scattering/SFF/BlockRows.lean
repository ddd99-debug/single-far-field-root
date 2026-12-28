import SFF.OffDiagonal
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

abbrev Window := Fin 41 → ℝ

def pad (z : Window) : Seq := fun i => if h : i < 41 then z ⟨i,h⟩ else 0
def first (v : Rows) : Window := fun i => readRow v i.val

lemma read_bound (v : Rows) (i) : |readRow v i| ≤ ‖v‖ := by
  rw [←Real.norm_eq_abs,readRow]
  split
  · exact (norm_le_pi_norm v.1 _).trans (norm_fst_le v)
  · exact (lp.norm_apply_le_norm (by simp) v.2 _).trans (norm_snd_le v)

lemma first_norm (v : Rows) : ‖first v‖ ≤ ‖v‖ := by
  rw [pi_norm_le_iff_of_nonneg (norm_nonneg _)]
  intro i
  exact read_bound v i

lemma M_agree {w v : Seq} (n : ℕ) (h : ∀ i, i ≤ n+3 → w i = v i) : M w n = M v n := by
  unfold M
  rw [h _ (by omega : n-3 ≤ n+3),h _ (by omega : n-1 ≤ n+3),
    h _ (by omega : n+1 ≤ n+3),h _ le_rfl]

lemma wall_agree (u : ℝ) {w v : Seq} (n : ℕ) (h : ∀ i, i ≤ n+6 → w i = v i) :
    wallRow u w n = wallRow u v n := by
  have j (i) (hi : i ≤ n+3) : M w i = M v i :=
    M_agree _ (fun k hk => h k (by omega))
  have l : M (Er w) n = M (Er v) n :=
    M_agree _ (fun i hi => by rw [Er,Er,h i (by omega)])
  have r : M (Ei w) n = M (Ei v) n :=
    M_agree _ (fun i hi => by rw [Ei,Ei,h i (by omega)])
  have d : M (Ei (M w)) n = M (Ei (M v)) n :=
    M_agree _ (fun i hi => by rw [Ei,Ei,j i hi])
  rw [wallRow,wallRow,d,l,r]
  simp only [Ei,Er,j n (by omega),h n (by omega)]

def upper (u : ℝ) (z : Window) : Head :=
  fun i => wallRow u (pad z) (i.val+3) / divisor u i.val

lemma upper_eq (u : ℝ) (v : Rows) (i : Fin 32) :
    upper u (first v) i = wallRow u (readRow v) (i.val+3) / divisor u i.val := by
  unfold upper
  congr 1
  apply wall_agree
  intro j hj
  simp [pad,first,show j < 41 by omega]

lemma pad_mix (r s : ℝ) (z w : Window) :
    pad (r • z + s • w) = mix r s (pad z) (pad w) := by
  funext i
  simp [pad,mix]
  split <;>simp

lemma upper_mix (u r s : ℝ) (z w : Window) :
    upper u (r • z + s • w) = r • upper u z + s • upper u w := by
  funext i
  simp only [upper,pad_mix,wall_mix,mix,Pi.add_apply,Pi.smul_apply,smul_eq_mul]
  ring

def topLinear (u : ℝ) : Window →ₗ[ℝ] Head where
  toFun := upper u
  map_add' v w := by simpa using upper_mix u 1 1 v w
  map_smul' r v := by simpa using upper_mix u r 0 v v

def topBlock (u : ℝ) : Window →L[ℝ] Head :=
  ⟨topLinear u,(topLinear u).continuous_of_finiteDimensional⟩

def row (u : ℝ) (v : Rows) (n : ℕ) := wallRow u (readRow v) (n+3) / divisor u n

lemma row_mix (u x y : ℝ) (v w : Rows) (i : ℕ) :
    row u (x • v + y • w) i = x*row u v i + y*row u w i := by
  rw [row,read_mix,wall_mix]
  unfold mix row
  ring

lemma row_large {u : ℝ} (hu : |u| ≤ 1/10) (v : Rows) (i : ℕ) (hi : 32 ≤ i) :
    |row u v i| ≤ 1.04 * ‖v‖ := by
  have t : |row u v i-readRow v i| ≤ 0.04*‖v‖ := shifted_bound hi hu (read_bound v)
  linarith [read_bound v i,abs_sub_abs_le_abs_sub (row u v i) (readRow v i)]

end SingleWave.Seed

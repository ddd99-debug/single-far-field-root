import SFF.Matrix
import SFF.Inputs

/-! Bind the two forcing columns of the full system to the two-by-two
    compatibility matrix and the endpoint intervals. -/
noncomputable section
open Complex Set
namespace SingleWave.Seed

def mix (x y : ℝ) (v w : Seq) : Seq := fun i => x*v i + y*w i

lemma M_mix (x y : ℝ) (v w : Seq) :
    M (mix x y v w) = mix x y (M v) (M w) := by
  funext i
  simp only [M,mix]
  split_ifs <;> ring

lemma Er_mix (x y : ℝ) (v w : Seq) :
    Er (mix x y v w) = mix x y (Er v) (Er w) := by
  funext i; unfold Er mix; ring

lemma Ei_mix (x y : ℝ) (v w : Seq) :
    Ei (mix x y v w) = mix x y (Ei v) (Ei w) := by
  funext i; unfold Ei mix; ring

lemma wall_mix (u x y : ℝ) (v w : Seq) :
    wallRow u (mix x y v w) = mix x y (wallRow u v) (wallRow u w) := by
  funext i
  simp only [wallRow,M_mix,Er_mix,Ei_mix]
  unfold mix wallRow
  ring

lemma read_mix (x y : ℝ) (v w : Rows) :
    readRow (x • v + y • w) = mix x y (readRow v) (readRow w) := by
  funext i
  unfold readRow mix
  by_cases hi : i < 32 <;> simp [hi]
  rfl

def rhs (u : ℝ) (z : ℂ) := forcingRow u (fun i => z*mismatchLoad i)

lemma phase_rhs (u χ : ℝ) :
    rhs u (phase (-χ)) = mix (Real.cos χ) (Real.sin χ) (rhs u 1) (rhs u (-I)) := by
  have e : phase (-χ) = Complex.exp (((-χ:ℝ):ℂ)*I) := by unfold phase; rw [mul_comm]
  have h₁ : (phase (-χ)).re = Real.cos χ := by rw [e,exp_ofReal_mul_I_re, Real.cos_neg]
  have h₂ : (phase (-χ)).im = -Real.sin χ := by rw [e,exp_ofReal_mul_I_im, Real.sin_neg]
  have r : (fun i => (phase (-χ) * mismatchLoad i).re) =
      mix (Real.cos χ) (Real.sin χ) (fun i => (1 * mismatchLoad i).re)
        (fun i => (-I * mismatchLoad i).re) := by
    funext i; simp [mix,mul_re,h₁,h₂]
  have s : (fun i => (phase (-χ) * mismatchLoad i).im) =
      mix (Real.cos χ) (Real.sin χ) (fun i => (1 * mismatchLoad i).im)
        (fun i => (-I * mismatchLoad i).im) := by
    funext i; simp [mix,mul_im,h₁,h₂]
  funext i
  unfold rhs forcingRow
  rw [r,s,M_mix,M_mix]
  unfold mix
  simp only [mul_im,one_mul,h₁,h₂,neg_re,neg_im,I_re,I_im]
  ring

structure Columns (u : ℝ) extends Shifted u where
  f : Rows
  g : Rows
  cos_load : ∀ n, readRow f n = rhs u 1 (n+3) / divisor u n
  sin_load : ∀ n, readRow g n = rhs u (-I) (n+3) / divisor u n

namespace Columns

variable {u : ℝ} (S : Columns u)
def matrix : Mat :=
  ⟨S.residual S.f (rhs u 1) 1, S.residual S.g (rhs u (-I)) 1,
   S.residual S.f (rhs u 1) 2, S.residual S.g (rhs u (-I)) 2⟩

def load (χ : ℝ) := Real.cos χ • S.f + Real.sin χ • S.g

lemma load_read (χ : ℝ) (n : ℕ) :
    readRow (S.load χ) n = rhs u (phase (-χ)) (n+3) / divisor u n := by
  rw [phase_rhs,load,read_mix]
  unfold mix
  rw [S.cos_load,S.sin_load]
  ring

lemma residual_mix (χ : ℝ) (i : ℕ) :
    S.residual (S.load χ) (rhs u (phase (-χ))) i =
      S.residual S.f (rhs u 1) i * Real.cos χ + S.residual S.g (rhs u (-I)) i * Real.sin χ := by
  unfold Shifted.residual Shifted.solve load
  rw [map_add,map_smul,map_smul,read_mix,wall_mix,phase_rhs]
  unfold mix
  ring

theorem all_rows (χ : ℝ) :
    (∃ v : Rows, ∀ i, wallRow u (readRow v) i = rhs u (phase (-χ)) i) ↔ S.matrix.loop χ = 0 := by
  rw [S.compatible_iff (S.load χ) (rhs u (phase (-χ))) (forcing_zero _ _) (S.load_read χ),S.residual_mix,
    S.residual_mix,Complex.ext_iff]
  rfl

theorem exists_phase :
    (∃ χ, ∃ v : Rows, ∀ i, wallRow u (readRow v) i = rhs u (phase (-χ)) i) ↔ S.matrix.det = 0 := by
  rw [← Mat.zero_iff]
  exact exists_congr (fun χ => S.all_rows χ)

end Columns

/-- This result still requires the stated enclosures for the full rows, the
    displayed coefficient intervals for their solutions and continuity. -/
theorem compatible_rows (S : ∀ u, u ∈ parameter → Columns u)
    (C : ℝ → Mat) (link : ∀ u h, C u = (S u h).matrix)
    (cont : ContinuousOn (fun u => (C u).det) parameter)
    (l : leftBox (C (2/25))) (r : rightBox (C (9/100))) :
    ∃ u ∈ Ioo (2/25:ℝ) (9/100), ∃ χ, ∃ v : Rows, ∀ i,
      wallRow u (readRow v) i = rhs u (phase (-χ)) i := by
  obtain ⟨u,hu,χ,hχ⟩ := compatible cont
    (lt_trans (by norm_num : (0:ℝ) < 53365) (left_det l).1)
    (lt_trans (right_det r).2 (by norm_num : (-41181:ℝ) < 0))
  have hc := Ioo_subset_Icc_self hu
  rw [link u hc] at hχ
  exact ⟨u,hu,χ,((S u hc).all_rows χ).mpr hχ⟩

end SingleWave.Seed

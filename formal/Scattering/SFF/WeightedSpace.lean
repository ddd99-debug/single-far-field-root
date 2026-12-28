import SFF.Preserve
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

abbrev CoeffSpace := lp (fun _ : ℕ => ℝ) 2
def decode (R : ℝ) (w : CoeffSpace) : Seq := fun i => w i / √(sqWeight R i)
def scaledSeq (R : ℝ) (v : Seq) : Seq := fun i => √(sqWeight R i) * v i
variable {R u : ℝ} {v : Seq}

lemma wt_positive (p : 1 < R) (n) : 0 < sqWeight R n :=
  lt_of_lt_of_le (lt_min zero_lt_one (sub_pos.mpr p)) (weight_lower p n)

lemma seq_mem (v : Seq) : Memℓp v 2 ↔ Summable (fun i => v i^2) := by
  rw [memℓp_gen_iff (by norm_num : 0 < (2:ENNReal).toReal)]
  simp [Real.norm_eq_abs]

lemma scaled_energy (p : 1 < R) :
    Memℓp (scaledSeq R v) 2 ↔ Hilbert R v := by
  rw [seq_mem,Hilbert]
  simp only [scaledSeq,mul_pow,Real.sq_sqrt (wt_positive p _).le]

def encode (p : 1 < R) (h : Hilbert R v) : CoeffSpace := ⟨_,(scaled_energy p).mpr h⟩

lemma decode_encode (p : 1 < R) (h : Hilbert R v) : decode R (encode p h) = v := by
  funext n
  exact mul_div_cancel_left₀ (v n) (Real.sqrt_pos.mpr (wt_positive p n)).ne'

lemma decode_energy (p : 1 < R) (w : CoeffSpace) : Hilbert R (decode R w) := by
  have h : scaledSeq R (decode R w) = w.val := by
    funext i
    exact mul_div_cancel₀ (w i) (Real.sqrt_pos.mpr (wt_positive p i)).ne'
  rw [←scaled_energy p,h]
  exact w.property

lemma decode_inj (p : 1 < R) : Function.Injective (decode R) := by
  intro v w he
  apply lp.ext
  funext i
  exact (div_left_inj' (Real.sqrt_pos.mpr (wt_positive p i)).ne').mp (congrFun he i)

lemma decode_mix (R a b : ℝ) (v w : CoeffSpace) :
    decode R (a • v + b • w) = mix a b (decode R v) (decode R w) := by
  funext i
  simp only [decode,lp.coeFn_add,lp.coeFn_smul,Pi.add_apply,Pi.smul_apply,smul_eq_mul,mix]
  ring

lemma decode_ct (R : ℝ) : Continuous (decode R) :=
  continuous_pi fun n => (lp.evalCLM ℝ (fun _ : ℕ => ℝ) 2 n).continuous.div_const _

theorem shifted_bijective (p : 1 < R) (h : u ∈ parameter) (g : Hilbert R v) :
    ∃! w, Hilbert R w ∧ shiftedRow u w = v := by
  obtain ⟨K,k⟩ := g.bdd p
  let y := pack v K (fun i _ => k i)
  let T := actual (small_u h)
  let x := Ring.inverse T y
  have b : T x = y := DFunLike.congr_fun (Ring.mul_inverse_cancel T (actual_inverse h).1) y
  have m (v : Rows) : shiftedRow u (readRow v) = readRow (T v) :=
    funext fun i => (actual_read (small_u h) v i).symm
  have e : shiftedRow u (readRow x) = v := by
    rw [m,b]
    exact funext (pack_read _ _ _)
  refine ⟨readRow x,⟨weighted_inverse h p.le (read_bound x) (by rwa [e]),e⟩,?_⟩
  rintro z ⟨hz,hz'⟩
  obtain ⟨L,l⟩ := hz.bdd p
  let w := pack z L (fun i _ => l i)
  have t : readRow w = z := funext (pack_read _ _ _)
  have d : T w = T x := readRow_injective (by rw [←m,←m,e,t,hz'])
  have a : w = x := by
    calc
      _ = Ring.inverse T (T w) := (DFunLike.congr_fun (Ring.inverse_mul_cancel T (actual_inverse h).1) w).symm
      _ = x := by rw [d,b]
  rw [←a, t]

end SingleWave.Seed

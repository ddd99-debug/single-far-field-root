import SFF.RealControls
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def Factorial (v : Seq) := ∃ C : ℝ, 0 ≤ C ∧ ∀ n, |v n| ≤ C*(70:ℝ)^n/↑(n !)

theorem decay_velocity {u : ℝ} (h : u ∈ parameter)
    {z : ℂ} (hz : ‖z‖ = 1) (v : Rows)
    (e : ∀ n, shiftedRow u (readRow v) n = loadRow u z n) :
    Factorial (readRow v) := by
  have b := read_bound v
  have bp := norm_nonneg v
  let C := 40000 + 4000*‖v‖
  have cp : 0 ≤ C := by unfold C;positivity
  have t (n : ℕ) (hn : 35 ≤ n) : |readRow v n| ≤ C*wt 70 n := by
    let s : Set ℝ := (fun j => |readRow v j|) '' Ici n
    have he : |readRow v n| ∈ s := mem_image_of_mem _ (mem_Ici.mpr le_rfl)
    have hb : BddAbove s := ⟨‖v‖,by rintro _ ⟨i,_,rfl⟩; exact b i⟩
    have high (j) (hj : n ≤ j) : peak (readRow v) j ≤ sSup s := by
      obtain ⟨k,_,t⟩ := peak_eq (readRow v) j
      rw [t]
      exact le_csSup hb (mem_image_of_mem _ (mem_Ici.mpr (show n ≤ j+k by omega)))
    have q : sSup s ≤ (20000+2000*‖v‖)*wt 70 n + 0.04*sSup s := by
      apply csSup_le ⟨_,he⟩
      rintro _ ⟨j,hj,rfl⟩
      have h' := mem_Ici.mp hj
      have hl := forcing_tail (show 32 ≤ j by omega) hz (small_u h)
      have f := forward (small_u h) (show 35 ≤ j by omega) b
      rw [e j] at f
      have g := wt_decrease (r := 70) (by norm_num) (n := n)
        (by linarith [show 35 ≤ (n:ℝ) by exact_mod_cast hn]) j h'
      linarith only [hl,f,high j h',g,mul_le_mul_of_nonneg_right g bp,
        abs_sub_abs_le_abs_sub (readRow v j) (loadRow u z j),
        abs_sub_comm (readRow v j) (loadRow u z j)]
    apply (le_csSup hb he).trans
    unfold C
    have wp := wt_pos (by norm_num : (0:ℝ)<70) n
    linarith [mul_nonneg wp.le bp]
  refine ⟨C,cp,fun n => ?_⟩
  rw [mul_div_assoc]
  apply le_trans _ (mul_le_mul_of_nonneg_left
    (div_le_div_of_nonneg_left (show 0 ≤ (70:ℝ)^n by positivity)
      (by positivity) (df_fac n)) cp)
  by_cases hn : 35 ≤ n
  · exact t n hn
  have a : df n ≤ 70^n := by
    clear t
    induction n with
    | zero => simp [df]
    | succ i ih =>
      rw [df,pow_succ']
      have y : (i:ℝ) ≤ 34 := by exact_mod_cast (show i≤34 by omega)
      exact mul_le_mul (by linarith) (ih (by omega)) (df_pos i).le (by norm_num)
  exact (b n).trans ((show ‖v‖ ≤ C by unfold C;linarith).trans
    (le_mul_of_one_le_right cp ((one_le_div (df_pos n)).mpr a)))

def angularField (v : Seq) (z : ℂ) := ∑' n, (v n:ℂ)*solid n z 1

lemma Factorial.bound {v : Seq} (h : Factorial v) (z : ℂ) :
    ∃ g : ℕ → ℝ, Summable g ∧ ∀ n, ∀ w ∈ Metric.ball z 1, ‖(v n:ℂ)*solid n w 1‖ ≤ g n := by
  obtain ⟨C,hc,h⟩ := h
  let M := ‖z‖+1
  have hp : 1 ≤ M := by unfold M;linarith [norm_nonneg z]
  refine ⟨_,(Real.summable_pow_div_factorial (70*(3*M))).mul_left C,?_⟩
  intro n w hw
  have hw' : ‖w‖ ≤ M := by
    rw [Metric.mem_ball,dist_eq_norm] at hw
    unfold M
    linarith [norm_sub_norm_le w z]
  have b := solid_bound hw' (show ‖(1:ℂ)‖ ≤ M^2 by simp;linarith [le_abs_self M]) n
  rw [norm_mul,Complex.norm_real,Real.norm_eq_abs]
  apply (mul_le_mul (h n) b (norm_nonneg _) (by positivity)).trans
  rw [mul_pow (70:ℝ)]
  exact le_of_eq (by ring)

theorem Factorial.entire {v : Seq} (h : Factorial v) :
    Differentiable ℂ (angularField v) := by
  intro z
  obtain ⟨g,sg,b⟩ := h.bound z
  have t : DifferentiableOn ℂ (angularField v) (Metric.ball z 1) :=
    Complex.differentiableOn_tsum_of_summable_norm
      (F := fun n w => (v n:ℂ)*solid n w 1) sg
      (fun n => (differentiableOn_const _).mul (solid_diff differentiableOn_id
        (differentiableOn_const _) n)) Metric.isOpen_ball b
  exact t.differentiableAt (Metric.isOpen_ball.mem_nhds (by simp))

lemma angular_real (v : Seq) (x : ℝ) :
    angularField v x = ((∑' i, v i*leg i x : ℝ):ℂ) := by
  have s (i : ℕ) : solid i x 1 = (leg i x:ℂ) := by simpa using solid_ray i 1 x
  simp [angularField,s,Complex.ofReal_tsum]

end SingleWave.Seed

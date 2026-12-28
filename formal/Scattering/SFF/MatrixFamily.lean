import SFF.PolyFamily
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

def answer (z : ℂ) (hz : ‖z‖ = 1) (u : ℝ) :=
  Ring.inverse (fullOp u) (fullLoad z hz u)

def response (z : ℂ) (hz : ‖z‖ = 1) (i : ℕ) (u : ℝ) :=
  wallRow u (readRow (answer z hz u)) i - rhs u z i

def family (u : ℝ) : Mat :=
  ⟨response 1 (by simp) 1 u,response (-Complex.I) (by simp) 1 u,
   response 1 (by simp) 2 u,response (-Complex.I) (by simp) 2 u⟩

theorem matrix_eq {u : ℝ} (hu : u ∈ parameter) : family u = (checkedColumns u hu).matrix := by
  simp only [family,response,answer,fullOp_eq _ (small_u hu),fullLoad_eq _ _ (small_u hu)]
  rfl

theorem answer_cont {z : ℂ} (hz : ‖z‖ = 1) : ContinuousOn (answer z hz) parameter :=
  inverse_cont.clm_apply (vector_cont hz)

lemma read_diff (v w : Rows) (i : ℕ) :
    readRow (v-w) i = readRow v i - readRow w i := by
  simpa [mix,sub_eq_add_neg] using congrFun (read_mix 1 (-1) v w) i

lemma read_cont (i : ℕ) : Continuous (fun v => readRow v i) := by
  apply (show LipschitzWith 1 (fun v => readRow v i) from ?_).continuous
  apply LipschitzWith.of_dist_le_mul
  intro v w
  simpa [Real.dist_eq,dist_eq_norm,read_diff] using read_bound (v-w) i

lemma M_cont {v : ℝ → Seq} (h : ∀ i, ContinuousOn (fun u => v u i) parameter) (r : ℕ) :
    ContinuousOn (fun u => M (v u) r) parameter := by
  unfold M
  split_ifs <;> fun_prop

lemma wall_cont {v : ℝ → Seq} (h : ∀ i, ContinuousOn (fun u => v u i) parameter) (i : ℕ) :
    ContinuousOn (fun u => wallRow u (v u) i) parameter := by
  have er := M_cont (v := fun u => Er (v u)) (fun n => continuousOn_const.mul (h n)) i
  have ei := M_cont (v := fun u => Ei (v u)) (fun n => continuousOn_const.mul (h n)) i
  have eim := M_cont (v := fun u => Ei (M (v u))) (fun n => continuousOn_const.mul (M_cont h n)) i
  have m := M_cont h i
  have vi := h i
  unfold wallRow
  unfold Ei Er at *
  fun_prop

lemma response_cont {z : ℂ} (hz : ‖z‖ = 1) (i : ℕ) :
    ContinuousOn (response z hz i) parameter := by
  apply (wall_cont (v := fun u => readRow (answer z hz u))
    (fun n => (read_cont n).comp_continuousOn (answer_cont hz)) i).sub
  unfold rhs forcingRow
  fun_prop

theorem det_cont : ContinuousOn (fun u => (family u).det) parameter :=
  ((response_cont _ _).mul (response_cont _ _)).sub ((response_cont _ _).mul (response_cont _ _))

theorem phase_of_signs (l : 0 < (family (2/25)).det) (r : (family (9/100)).det < 0) :
    ∃ u ∈ Ioo (2/25:ℝ) (9/100), ∃ χ, ∃ v : Rows,
      ∀ i, wallRow u (readRow v) i = rhs u (phase (-χ)) i := by
  obtain ⟨u,h,χ,e⟩ := compatible (C := family) det_cont l r
  have hu : u ∈ parameter := Ioo_subset_Icc_self h
  rw [matrix_eq hu] at e
  exact ⟨u,h,χ,((checkedColumns u hu).all_rows χ).mpr e⟩

end SingleWave.Seed

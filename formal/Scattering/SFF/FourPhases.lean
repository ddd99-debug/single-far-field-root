import SFF.LinearWalls
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray

def rot (x : ℝ) := Complex.exp ((x:ℂ)*Complex.I)
def theta (D : ℝ) (z : ℂ) (i : Fin 4) :=
  let a := arccos (z.re / D)
  let b := arccos (z.im / D)
  if i = 0 then a else if i = 1 then -a else if i = 2 then π/2+b else π/2-b

lemma theta_ct (D : ℝ) (i : Fin 4) : Continuous (fun z => theta D z i) := by
  unfold theta
  dsimp only
  split_ifs <;> fun_prop

lemma theta_le (D : ℝ) (z : ℂ) (i : Fin 4) : |theta D z i| ≤ 2*π := by
  unfold theta
  dsimp only
  rw [abs_le]
  split_ifs <;>constructor <;> linarith [pi_pos,arccos_nonneg (z.re/D),arccos_nonneg (z.im/D),
    arccos_le_pi (z.re/D),arccos_le_pi (z.im/D)]

lemma rot_add (x y : ℝ) : rot (x+y) = rot x * rot y := by
  simp [rot,add_mul,Complex.exp_add]

lemma pair (x : ℝ) : rot x + rot (-x) = 2*(cos x:ℂ) := by
  rw [Complex.ofReal_cos,Complex.two_cos]
  simp [rot]

lemma four (D : ℝ) (z : ℂ) : ∑ i, rot (theta D z i) =
    2*(cos (arccos (z.re/D)):ℂ) + Complex.I*(2*(cos (arccos (z.im/D)):ℂ)) := by
  rw [Fin.sum_univ_four]
  change rot (arccos (z.re/D)) + rot (-arccos (z.re/D)) + rot (π/2+arccos (z.im/D)) +
    rot (π/2-arccos (z.im/D)) = _
  rw [pair,sub_eq_add_neg,rot_add,rot_add,add_assoc,←mul_add,pair]
  rw [show rot (π/2) = Complex.I by simp [rot]]

lemma four_sum {D : ℝ} (p : 0 < D) {z : ℂ} (h : ‖z‖ ≤ D) :
    (D:ℂ) * ∑ i, rot (theta D z i) = 2*z := by
  have t {x : ℝ} (s : |x| ≤ D) : cos (arccos (x/D)) = x/D := by
    have f : |x/D| ≤ 1 := by rw [abs_div,abs_of_pos p,div_le_one p]; exact s
    exact cos_arccos (abs_le.mp f).1 (abs_le.mp f).2
  rw [four,t ((Complex.abs_re_le_norm _).trans h),t ((Complex.abs_im_le_norm _).trans h)]
  apply Complex.ext <;>simp [Complex.mul_re,Complex.mul_im] <;>field_simp

/-- The number of phases stays fixed as the desired coefficient varies.
    No argument of the variable z is used. -/
theorem choose_phases {m : ℝ} (p : 0 < m) (B : ℝ) :
    ∃ N : ℕ, 0 < N ∧ ∃ φ : Fin N → ℂ → ℝ,
      (∀ i, Continuous (φ i)) ∧ (∀ i z, |φ i z| ≤ 2*π) ∧
      ∀ z : ℂ, ‖z‖ ≤ B → ∑ i, (m:ℂ)*rot (φ i z) = z := by
  obtain ⟨n,h⟩ := exists_nat_gt (max B 0/(2*m))
  have a := (div_lt_iff₀ (by positivity : (0:ℝ)<2*m)).mp h
  have t : 0 < (n:ℝ) := pos_of_mul_pos_left ((le_max_right ..).trans_lt a) (by positivity)
  let D := (n:ℝ)*(2*m)
  let e := (Fintype.equivFin (Fin n × Fin 4)).symm
  refine ⟨_,by simp;exact_mod_cast t,fun i z => theta D z (e i).2,
    fun i => theta_ct _ _,fun i z => theta_le _ z _,?_⟩
  intro z hz
  change ∑ i, (m:ℂ)*rot (theta D z (e i).2) = z
  rw [e.sum_comp (fun i => (m:ℂ)*rot (theta D z i.2)),Fintype.sum_prod_type]
  simp only [←Finset.mul_sum,Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  have d : 0 < D := by unfold D;positivity
  have w := four_sum d (hz.trans ((le_max_left ..).trans a.le))
  unfold D at *
  push_cast at w
  linear_combination w / 2

end SingleWave.RingArray

import SFF.FourPhases
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray

def radius (ω : ℝ) (c : ℂ) (n i : ℕ) (t : ℝ) :=
  ((n*(i+1):ℕ)*(2*π) + (t-c.arg)) / ω

lemma match_phase {ω : ℝ} (hp : 0 < ω) (c : ℂ) (n i : ℕ) (t : ℝ) :
    rot (ω * radius ω c n i t)*c = (‖c‖:ℂ) * rot t := by
  have eq : ω*radius ω c n i t + c.arg = ((n*(i+1):ℕ):ℝ)*(2*π) + t := by
    rw [radius,mul_div_cancel₀ _ hp.ne']
    ring
  have r : rot (((n*(i+1):ℕ):ℝ)*(2*π)) = 1 := by
    rw [rot,Complex.ofReal_mul,Complex.ofReal_natCast,mul_assoc]
    simpa only [Complex.ofReal_mul,Complex.ofReal_ofNat] using
      Complex.exp_nat_mul_two_pi_mul_I (n*(i+1))
  calc
    _ = (‖c‖:ℂ) * (rot (ω*radius ω c n i t) * rot c.arg) := by
      rw [mul_left_comm,show (‖c‖:ℂ) * rot c.arg = c from Complex.norm_mul_exp_arg_mul_I c]
    _ = _ := by rw [←rot_add,eq,rot_add,r,one_mul]

lemma deviation (c : ℂ) {t : ℝ} (h : |t| ≤ 2*π) : |t-c.arg| ≤ 3*π := by
  linarith [Complex.abs_arg_le_pi c,abs_sub t c.arg]

/-- Given any minimum distance, the same integer step works over the
    whole coefficient disk. Angular phases are exact before taking limits. -/
theorem phases_to_radii {ω : ℝ} (hp : 0 < ω) {c : ℂ} (hc : c ≠ 0) (B : ℝ)
    (D : ℝ) :
    ∃ N : ℕ, 0 < N ∧ ∃ r : Fin N → ℂ → ℝ,
      (∀ i, Continuous (r i)) ∧ (∀ i z, D < r i z) ∧
      (∀ i j, i < j → ∀ z w, D+r i z < r j w) ∧
      ∀ z : ℂ, ‖z‖ ≤ B → ∑ i, rot (ω*r i z)*c = z := by
  obtain ⟨N,hN,φ,ct,b,f⟩ := choose_phases (norm_pos_iff.mpr hc) B
  obtain ⟨n,hn⟩ := exists_nat_gt ((D*ω + 6*π)/(2*π))
  have a := (div_lt_iff₀ (by positivity : (0:ℝ)<2*π)).mp hn
  refine ⟨N,hN,fun i z => radius ω c n i.val (φ i z),?_,?_,?_,?_⟩
  · intro i
    have e := ct i
    unfold radius
    fun_prop
  · intro i z
    dsimp only [radius]
    rw [lt_div_iff₀ hp]
    have d := (abs_le.mp (deviation c (b i z))).1
    have k : (n:ℝ) ≤ ↑(n*(i.val+1)) := by exact_mod_cast Nat.le_mul_of_pos_right n (by omega)
    linarith [mul_le_mul_of_nonneg_right k (by positivity : (0:ℝ) ≤ 2*π),pi_pos]
  · intro i j hij z w
    dsimp only [radius]
    rw [←lt_sub_iff_add_lt,←sub_div,lt_div_iff₀ hp]
    have l : (↑(n*(i.val+1)):ℝ)+n ≤ ↑(n*(j.val+1)) := by
      exact_mod_cast (show n*(i.val+1)+n ≤ n*(j.val+1) by
        rw [←Nat.mul_succ]
        exact Nat.mul_le_mul_left _ (Nat.succ_le_succ hij))
    linarith only [a,(abs_le.mp (deviation c (b i z))).2,(abs_le.mp (deviation c (b j w))).1,
      mul_le_mul_of_nonneg_right l (by positivity : (0:ℝ) ≤ 2*π)]
  · intro z h
    simp_rw [match_phase hp]
    exact f z h

end SingleWave.RingArray

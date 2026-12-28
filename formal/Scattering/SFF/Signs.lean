import SFF.EndpointData
import SFF.TrialProof
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

open Box

lemma hleft : (2/25:ℝ) ∈ parameter := by constructor <;> norm_num
lemma hright : (9/100:ℝ) ∈ parameter := by constructor <;> norm_num

theorem bounds_left :
    let m := family (2/25)
    (240 ≤ m.a ∧ m.a ≤ 241) ∧ (-873 ≤ m.c ∧ m.c ≤ -871) ∧
    (262 ≤ m.b ∧ m.b ≤ 263) ∧ (-730 ≤ m.d ∧ m.d ≤ -729) := by
  have g : Has lower (2/25) := by intro _;norm_num [lower,endPts,val,S]
  have l := entry_intervals g hleft lc_tested
  have r := entry_intervals g hleft ls_tested
  norm_num at l r
  exact ⟨l.1,l.2,r⟩

theorem bounds_right :
    let m := family (9/100)
    (202 ≤ m.a ∧ m.a ≤ 203) ∧ (-407 ≤ m.c ∧ m.c ≤ -406) ∧
    (317 ≤ m.b ∧ m.b ≤ 318) ∧ (-843 ≤ m.d ∧ m.d ≤ -842) := by
  have g : Has upperU (9/100) := by intro _;norm_num [upperU,endPts,val,S]
  have l := entry_intervals g hright rcx_tested
  have r := entry_intervals g hright rsx_tested
  norm_num at l r
  exact ⟨l.1,l.2,r⟩

theorem sign_left : 52000 < (family (2/25)).det := by
  obtain ⟨⟨a₁,a₂⟩,⟨c₁,c₂⟩,⟨b₁,b₂⟩,⟨d₁,d₂⟩⟩ := bounds_left
  rw [Mat.det]
  nlinarith [mul_nonneg (sub_nonneg.mpr a₂) (neg_nonneg.mpr (show (family (2/25)).d ≤ 0 by linarith)),
    mul_nonneg (sub_nonneg.mpr b₁) (neg_nonneg.mpr (show (family (2/25)).c ≤ 0 by linarith))]

theorem sign_right : (family (9/100)).det < -40000 := by
  obtain ⟨⟨a₁,a₂⟩,⟨c₁,c₂⟩,⟨b₁,b₂⟩,⟨d₁,d₂⟩⟩ := bounds_right
  rw [Mat.det]
  nlinarith [mul_nonneg (sub_nonneg.mpr a₁) (neg_nonneg.mpr (show (family (9/100)).d ≤ 0 by linarith)),
    mul_nonneg (sub_nonneg.mpr b₂) (neg_nonneg.mpr (show (family (9/100)).c ≤ 0 by linarith))]

/-- A bounded solution of every real wall equation, for a point in the
    open repair interval and a phase on the unit circle. -/
theorem compatible_full : ∃ u ∈ Ioo (2/25:ℝ) (9/100), ∃ χ, ∃ v : Rows,
    ∀ i, wallRow u (readRow v) i = rhs u (phase (-χ)) i :=
  phase_of_signs (lt_trans (by norm_num) sign_left) (lt_trans sign_right (by norm_num))

end SingleWave.Seed

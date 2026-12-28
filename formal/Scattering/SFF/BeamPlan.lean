import SFF.DiskCoefficient
noncomputable section
open Set Filter Topology Real
namespace SingleWave.RingArray

def turn (ω s : ℝ) := ⌊s*ω/(2*π)⌋₊

lemma turn_error {ω s : ℝ} (p : 0 < ω) (hp : 0 ≤ s) (c : ℂ)
    {t : ℝ} (b : |t| ≤ 2*π) :
    |radius ω c (turn ω s) 0 t - s| ≤ 5*π/ω := by
  have a := Nat.floor_le (by positivity : (0:ℝ) ≤ s*ω/(2*π))
  have e := Nat.lt_floor_add_one (s*ω/(2*π))
  have m := (le_div_iff₀ (by positivity : (0:ℝ)<2*π)).mp a
  have n := (div_lt_iff₀ (by positivity : (0:ℝ)<2*π)).mp e
  have q := abs_le.mp (deviation c b)
  simp only [radius,turn,zero_add,mul_one]
  rw [abs_le,←neg_div]
  constructor
  · rw [le_sub_iff_add_le,div_add' _ _ _ p.ne',div_le_div_iff_of_pos_right p]
    linarith
  · rw [sub_le_iff_le_add,div_add' _ _ _ p.ne',div_le_div_iff_of_pos_right p]
    linarith [pi_pos]

structure Plan {J : Type} (β : J → ℝ) (B : ℝ) where
  angle : ∀ j, β j ∈ Ioo 0 π
  N : J → ℕ
  nonempty : ∀ j, 0 < N j
  φ : ∀ j, Fin (N j) → ℂ → ℝ
  cont : ∀ j i, Continuous (φ j i)
  size : ∀ j i z, |φ j i z| ≤ 2*π
  sum : ∀ j z, ‖z‖ ≤ B →
    ∑ i, (‖Disk.coefficient (β j)‖:ℂ) * rot (φ j i z) = z

theorem make_plan {J : Type} {β : J → ℝ} (a : ∀ j, β j ∈ Ioo 0 π) (B : ℝ) :
    Nonempty (Plan β B) := by
  choose N h φ c b e using fun j => choose_phases
    (norm_pos_iff.mpr (Disk.nonzero (a j))) B
  exact ⟨⟨a,N,h,φ,c,b,e⟩⟩

namespace Plan
variable {J : Type} {β : J → ℝ} {B : ℝ} (P : Plan β B)

abbrev Index := Σ j, Fin (P.N j)

include P in
lemma freq (j : J) : 0 < 1 - cos (β j) := by
  have k := Real.cos_lt_cos_of_nonneg_of_le_pi le_rfl (P.angle j).2.le (P.angle j).1
  rwa [Real.cos_zero,←sub_pos] at k

variable [Fintype J]
def code (i : P.Index) : ℕ := (Fintype.equivFin P.Index i).val
def κ (i : P.Index) : ℝ := (P.code i : ℝ) + 1

def r (R : ℝ) (i : P.Index) (z : J → ℂ) : ℝ :=
  let ω := 1 - cos (β i.1)
  radius ω (Disk.coefficient (β i.1)) (turn ω (P.κ i * R)) 0 (P.φ i.1 i.2 (z i.1))

lemma continuous (R : ℝ) (i : P.Index) : Continuous (P.r R i) := by
  have c := (P.cont i.1 i.2).comp (continuous_apply i.1 : Continuous (fun z : J → ℂ => z i.1))
  unfold r radius
  dsimp only
  exact (continuous_const.add (c.sub continuous_const)).div_const _

lemma exact_phase (R : ℝ) (j : J) (z : J → ℂ) (b : ‖z j‖ ≤ B) :
    ∑ i : Fin (P.N j), rot ((1-cos (β j))*P.r R ⟨j,i⟩ z)*Disk.coefficient (β j) = z j := by
  simp only [r,match_phase (P.freq j)]
  exact P.sum _ _ b

lemma offsets : ∃ M : ℝ, ∀ R : ℝ, 0 ≤ R → ∀ i z, |P.r R i z - P.κ i*R| ≤ M := by
  obtain ⟨M,e⟩ := (Set.finite_range (fun j => 5*π/(1-cos (β j)))).bddAbove
  refine ⟨M,fun R hr i z => ?_⟩
  have p : 0 ≤ P.κ i * R := by unfold κ;positivity
  exact (turn_error (P.freq _) p _ (P.size _ _ _)).trans (e (mem_range_self i.1))

end Plan
end SingleWave.RingArray

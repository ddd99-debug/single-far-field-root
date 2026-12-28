import SFF.Signs
import SFF.Iteration
noncomputable section
open Set Filter Topology Metric
namespace SingleWave

/-- The two systems are constructed from the infinite operator and forcing
    columns. Only the orientation is used in the degree argument. -/
def verifiedSystems : Systems where
  left := Seed.checkedColumns _ Seed.hleft
  right := Seed.checkedColumns _ Seed.hright
  left_valid := by
    rw [←Seed.matrix_eq Seed.hleft]
    exact lt_trans (by norm_num) Seed.sign_left
  right_valid := by
    rw [←Seed.matrix_eq Seed.hright]
    exact lt_trans Seed.sign_right (by norm_num)

/-- The construction at a single finite device scale suffices. -/
theorem from_selected {τ δ L : ℝ} {c : Controls} (b : Selected verifiedSystems c τ δ)
    (hL : 0 < L) (D : Device L b.ρ (c b.t)) : MainStatement :=
  from_construction (b.assemble hL D)

/-- This is an implication with two analytic inputs. It fixes the actual
    endpoint matrices without a hypothesis on decimal enclosures. -/
theorem from_iterates {τ δ A K H L : ℝ}
    (w : Newton.Iterates verifiedSystems τ δ A K H) (hL : 0 < L)
    (device : ∀ t ∈ Ioo (0:ℝ) τ, ∀ ρ ∈ Ioc (0:ℝ) δ, Nonempty (Device L ρ (w.control t))) :
    MainStatement :=
  w.conclusion hL device
end SingleWave

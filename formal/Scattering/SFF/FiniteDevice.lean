import SFF.BeamGeometry
import SFF.DiskArray
noncomputable section
open Set
namespace SingleWave
open Scattering Disk

/-- The density space is selected after the small parameters. In particular
    neither the count of tori nor any norm on their product space has to be
    uniform as the requested error tends to zero. -/
theorem from_finite {τ δ A K H L : ℝ}
    (w : Newton.Iterates verifiedSystems τ δ A K H) (hL : 0 < L)
    (physical : ∀ s : Selected verifiedSystems w.control τ δ,
      ∃ N : ℕ, ∃ P : Op (Fin N → Meridian),
        Nonempty (Realization P L s.ρ (w.control s.t))) :
    MainStatement := by
  obtain ⟨s⟩ := w.expansion.select w.dp w.continuous
  obtain ⟨N,P,⟨r⟩⟩ := physical s
  exact from_selected s hL (r.device.toDevice hL)

end SingleWave

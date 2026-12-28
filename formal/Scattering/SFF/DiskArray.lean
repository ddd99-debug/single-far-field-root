import SFF.Realization
import SFF.DiskFredholm
noncomputable section
open Set
namespace SingleWave.Disk
open Scattering

variable {N : ℕ} {P T : Op (Fin N → Meridian)} {D : Fin N → Op Meridian}

structure Diagonal (P : Op (Fin N → Meridian)) (D : Fin N → Op Meridian) : Prop where
  rows : ∀ f i, P f i = D i (f i)
  symbol : ∀ i, Symbol (D i)

namespace Diagonal
variable (d : Diagonal P D)
include d

theorem invertible : IsUnit P := by
  have u (i) := ContinuousLinearMap.isUnit_iff_bijective.mp (d.symbol i).invertible
  apply ContinuousLinearMap.isUnit_iff_bijective.mpr
  constructor
  · intro f g h
    funext i
    apply (u i).1
    rw [←d.rows,←d.rows,h]
  · intro f
    choose σ e using fun i => (u i).2 (f i)
    exact ⟨σ,funext (fun i => (d.rows _ i).trans (e i))⟩

theorem modes (f : Fin N → Meridian) (i : Fin N) (m : ℤ) :
    fourierCoeff ((Ring.inverse P f) i) m = fourierCoeff (f i) m / mode m := by
  have e : P (Ring.inverse P f) = f :=
    DFunLike.congr_fun (Ring.mul_inverse_cancel _ d.invertible) f
  have p : Ring.inverse P f i = Ring.inverse (D i) (f i) := by
    apply (ContinuousLinearMap.isUnit_iff_bijective.mp (d.symbol i).invertible).1
    rw [←d.rows,e]
    exact (DFunLike.congr_fun (Ring.mul_inverse_cancel _ (d.symbol i).invertible) (f i)).symm
  rw [p,(d.symbol i).inverse_modes]

theorem interacting (q : ‖Ring.inverse P‖*‖T-P‖ ≤ 1/2) :
    IsUnit T ∧ ‖Ring.inverse T‖ ≤ 2*‖Ring.inverse P‖ ∧
    ‖Ring.inverse T - Ring.inverse P‖ ≤ 2*‖Ring.inverse P‖^2*‖T-P‖ ∧
    HasSum (fun n : ℕ => (1-Ring.inverse P*T)^n * Ring.inverse P) (Ring.inverse T) := by
  have a : Perturbation P T := ⟨d.invertible,q⟩
  exact ⟨a.unit,a.full_bound,a.difference,a.all_orders⟩

end Diagonal
end SingleWave.Disk

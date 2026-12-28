import SFF.DiskMultiplier
import SFF.ManyBodyInverse
import Mathlib.Analysis.Normed.Operator.Compact.FredholmAlternative
import Mathlib.Analysis.Fourier.AddCircle
noncomputable section
open Set Filter Topology Real Module
namespace SingleWave.Disk
open Scattering

abbrev Meridian := C(AddCircle (1:ℝ),ℂ)

/-- The two facts needed about the actual boundary integral at the chosen h.
    We parametrize the meridian in turns, so period 1 corresponds to 2π. -/
structure Symbol (D : Op Meridian) : Prop where
  compact : IsCompactOperator ((1/2:ℂ) • (1 : Op Meridian) - D)
  action : ∀ (f : Meridian) (m : ℤ), fourierCoeff (D f) m = mode m * fourierCoeff f m

namespace Symbol
variable {D : Op Meridian} (s : Symbol D)
include s

theorem kernel {f : Meridian} (e : D f = 0) : f = 0 := by
  have zero (m : ℤ) : fourierCoeff f m = 0 := by
    have b := s.action f m
    rw [e] at b
    have j : fourierCoeff (0:Meridian) m = (0:ℂ) := by simp [fourierCoeff]
    rw [j] at b
    exact (mul_eq_zero.mp b.symm).resolve_left (not_zero _)
  have su : Summable (fourierCoeff f) := by
    rw [funext zero]
    exact summable_zero
  have a := hasSum_fourier_series_of_summable su
  have v : ∀ m : ℤ, fourierCoeff f m • (fourier m : Meridian) = (0:Meridian) := by
    intro m
    rw [zero]
    ext x
    simp
  exact a.unique (by simp_rw [v];exact hasSum_zero)

theorem invertible : IsUnit D := by
  let K := (1/2:ℂ) • (1 : Op Meridian) - D
  have k : IsCompactOperator K := s.compact
  rcases k.hasEigenvalue_or_mem_resolventSet (by norm_num : (1/2:ℂ) ≠ 0) with q|q
  · obtain ⟨f,h,n⟩ := q.exists_hasEigenvector
    have ef : K f = (1/2:ℂ) • f := End.mem_eigenspace_iff.mp h
    change (1/2:ℂ) • f - D f = (1/2:ℂ) • f at ef
    exact (n (s.kernel (sub_eq_self.mp ef))).elim
  · rw [spectrum.mem_resolventSet_iff] at q
    change IsUnit ((1/2:ℂ) • (1:Op Meridian) - ((1/2:ℂ) • 1 - D)) at q
    rwa [sub_sub_cancel] at q

theorem inverse_modes (f : Meridian) (m : ℤ) :
    fourierCoeff (Ring.inverse D f) m = fourierCoeff f m / mode m := by
  have e : D (Ring.inverse D f) = f := DFunLike.congr_fun
    (Ring.mul_inverse_cancel _ s.invertible) f
  have u := s.action (Ring.inverse D f) m
  rw [e] at u
  exact (eq_div_iff (not_zero _)).mpr ((mul_comm _ _).trans u.symm)

end Symbol
end SingleWave.Disk

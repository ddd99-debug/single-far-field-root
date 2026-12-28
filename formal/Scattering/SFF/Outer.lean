import SFF.Rapid
noncomputable section
open Set Filter Topology Real
open scoped Nat
namespace SingleWave.Seed

/-- Real and imaginary coefficients of
    F = z f - γ E ((1 + ζ P₃)h), in the Legendre basis. -/
def realF (u : ℝ) (z : ℂ) (v : Seq) :=
  mix 1 (-gamma) (fun i => (z*mismatchLoad i).re)
    (mix 1 1 (Er v) (mix u (-(1/10)) (Er (M v)) (Ei (M v))))
def imagF (u : ℝ) (z : ℂ) (v : Seq) :=
  mix 1 (-gamma) (fun i => (z*mismatchLoad i).im)
    (mix 1 1 (Ei v) (mix u (1/10) (Ei (M v)) (Er (M v))))
def outerVelocity (u : ℝ) (z : ℂ) (v : Seq) :=
  mix (-1/alpha) (10*u/alpha) (realF u z v) (imagF u z v)

variable {u : ℝ} {z : ℂ} {v : Seq}

lemma trace_coeff (u : ℝ) (z : ℂ) (v : Seq) (i) :
    (realF u z v i:ℂ) + Complex.I*imagF u z v i =
      z*mismatchLoad i - gamma * ratio i * ((v i:ℂ) + ζ u * M v i) := by
  apply Complex.ext <;>
    simp [realF,imagF,Er,Ei,mix,ζ,Complex.mul_re,Complex.mul_im,Complex.add_re,Complex.add_im] <;>ring

lemma trace_rapid (u : ℝ) (hz : ‖z‖ = 1) (hv : Rapid v) :
    Rapid (realF u z v) ∧ Rapid (imagF u z v) ∧ Rapid (outerVelocity u z v) := by
  have r : Rapid (realF u z v) := (rapid_force hz).1.mix'
    (hv.er.mix' (hv.band.er.mix' hv.band.ei _ _) _ _) _ _
  have s : Rapid (imagF u z v) := (rapid_force hz).2.mix'
    (hv.ei.mix' (hv.band.ei.mix' hv.band.er _ _) _ _) _ _
  exact ⟨r,s,r.mix' s _ _⟩

lemma projected_zero (h : ∀ i, wallRow u v i = rhs u z i) (i) :
    alpha*imagF u z v i + u*beta*M (imagF u z v) i -
      1/10*beta*M (realF u z v) i = 0 := by
  have e := h i
  have a : gamma ≠ 0 := by linarith [boundsGamma]
  rw [wallRow,rhs,forcingRow,←div_eq_inv_mul,eq_div_iff a] at e
  simp only [imagF,realF,M_mix,mix]
  linear_combination -e

/-- No meromorphic division by B occurs. The real combination
    α h_b = -Re F + 10 u Im F eliminates P₃ algebraically. -/
theorem outer_coefficients (h : ∀ i, wallRow u v i = rhs u z i) (i) :
    realF u z v i = -alpha*outerVelocity u z v i - u*beta*M (outerVelocity u z v) i ∧
    imagF u z v i = -(1/10)*beta*M (outerVelocity u z v) i := by
  have a : alpha ≠ 0 := by linarith [boundsAlpha.2]
  have s : imagF u z v i = -(1/10)*beta*M (outerVelocity u z v) i := by
    rw [outerVelocity,M_mix]
    unfold mix
    field_simp
    linear_combination 10 * projected_zero h i
  refine ⟨?_,s⟩
  have b : alpha*outerVelocity u z v i = -realF u z v i + 10*u*imagF u z v i := by
    rw [outerVelocity,mix]
    field_simp
  linear_combination b + 10*u*s
end SingleWave.Seed
